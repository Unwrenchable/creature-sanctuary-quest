(/* One-page Scratch-style adventure */
function $(sel, root = document) { return root.querySelector(sel); }
function $all(sel, root = document) { return [...root.querySelectorAll(sel)]; }

const state = {
  step: window.QUEST.step || "welcome",
  completed: new Set(window.QUEST.completed || []),
  terminal: { ...(window.QUEST.terminal || {}) },
  world: window.QUEST.world || {},
  steps: window.QUEST.steps || [],
  selectedPack: null,
  playClicks: new Set(),
  feedOrder: [],
};

function showToast(el, msg, ok = true) {
  if (!el) return;
  el.className = "toast " + (ok ? "ok" : "bad");
  el.textContent = msg;
}

function renderDots() {
  const host = $("#dots");
  host.innerHTML = "";
  state.steps.forEach((id, i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "dot";
    b.title = id;
    const idx = state.steps.indexOf(state.step);
    if (state.completed.has(id)) b.classList.add("done");
    if (id === state.step) b.classList.add("now");
    const allowed = i <= idx || state.completed.has(id);
    b.disabled = !allowed;
    b.addEventListener("click", () => {
      if (!allowed) return;
      gotoStep(id);
    });
    host.appendChild(b);
  });
}

function showPanel() {
  $all(".panel").forEach((p) => {
    p.classList.toggle("active", p.dataset.step === state.step);
  });
  renderDots();
  updateWorldChip();
  updatePlayLabels();
  unlockTerminalBelts();
  if (state.step === "code_lab" && !$("#codeArea").value.trim()) {
    $("#codeArea").value = window.QUEST.codeTemplate || "";
  }
}

async function gotoStep(id) {
  const res = await fetch("/api/goto/" + id, { method: "POST" });
  const data = await res.json();
  if (data.ok) {
    state.step = data.step;
    showPanel();
  }
}

async function completeStep(id) {
  const res = await fetch("/api/complete/" + id, { method: "POST" });
  const data = await res.json();
  if (data.ok) {
    state.completed = new Set(data.completed || []);
    state.step = data.step;
    showPanel();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
}

function updateWorldChip() {
  const w = state.world;
  $("#worldChip").textContent = "World: " + (w.theme || "…");
}

function updatePlayLabels() {
  const w = state.world || {};
  const stats = w.stats || {};
  const actions = w.actions || {};
  $("#petTitle").textContent = `${w.default_name || "Buddy"} the ${w.default_type || "Spark"}`;
  $("#lblNeed").textContent = (stats.hunger && stats.hunger.label) || "Need";
  $("#lblEnergy").textContent = (stats.energy && stats.energy.label) || "Energy";
  $("#btnFeed").textContent = (actions.feed && actions.feed.label) || "Care";
  $("#btnRest").textContent = (actions.rest && actions.rest.label) || "Rest";
  $("#btnTrain").textContent = (actions.train && actions.train.label) || "Train";
}

/* Playground */
const pet = { hunger: 50, energy: 50, xp: 0 };
function renderPet(msg) {
  $("#barNeed").value = pet.hunger;
  $("#barEnergy").value = pet.energy;
  $("#xpLine").textContent = "⭐ XP: " + pet.xp;
  if (msg) $("#playLog").textContent = msg;
  if (state.playClicks.size >= 3) $("#playNext").disabled = false;
}

/* Feed builder */
function renderFeedStack() {
  const host = $("#feedStack");
  host.innerHTML = "";
  state.feedOrder.forEach((id) => {
    const label =
      id === "hunger" ? "change hunger by −20 (min 0)" :
      id === "xp" ? "change xp by +10" : "delete the pet";
    const cls = id === "hunger" ? "motion" : id === "xp" ? "looks" : "control";
    const div = document.createElement("div");
    div.className = "block " + cls;
    div.textContent = label;
    host.appendChild(div);
  });
  const ok = state.feedOrder.length === 2 && state.feedOrder[0] === "hunger" && state.feedOrder[1] === "xp";
  $("#feedNext").disabled = !ok;
  if (state.feedOrder.includes("wrong")) {
    showToast($("#feedToast"), "That block would break the game — leave it out!", false);
    state.feedOrder = state.feedOrder.filter((x) => x !== "wrong");
    renderFeedStack();
  } else if (ok) {
    showToast($("#feedToast"), "Perfect stack! Same order as Scratch recipes.", true);
  }
}

function unlockTerminalBelts() {
  const order = ["meet_terminal", "python_version", "pip_install", "run_stage1", "run_pytest"];
  let unlocked = 0;
  for (let i = 0; i < order.length; i++) {
    if (state.terminal[order[i]]) unlocked = i + 1;
    else break;
  }
  $all(".belt").forEach((el) => {
    const need = Number(el.dataset.belt);
    el.classList.toggle("locked", need > unlocked);
  });
}

async function claimBelt(id) {
  const res = await fetch("/api/terminal/" + id, { method: "POST" });
  const data = await res.json();
  if (!res.ok) {
    showToast($("#termToast"), data.error || "Finish the earlier belt first", false);
    return;
  }
  state.terminal[id] = true;
  showToast($("#termToast"), "Belt earned!", true);
  unlockTerminalBelts();
  if (id === "run_pytest") {
    state.step = "graduate";
    state.completed.add("terminal");
    state.completed.add("graduate");
    showPanel();
  }
}

function wire() {
  // code template from server
  window.QUEST.codeTemplate = document.getElementById("codeArea").dataset.template || window.QUEST.codeTemplate;

  $all("[data-complete]").forEach((btn) => {
    btn.addEventListener("click", () => completeStep(btn.dataset.complete));
  });
  $all("[data-goto]").forEach((btn) => {
    btn.addEventListener("click", () => gotoStep(btn.dataset.goto));
  });

  // packs
  $all("#packChoices .choice").forEach((btn) => {
    btn.addEventListener("click", () => {
      $all("#packChoices .choice").forEach((b) => b.classList.remove("selected"));
      btn.classList.add("selected");
      state.selectedPack = btn.dataset.pack;
      if (state.selectedPack) {
        $("#themeInput").value = state.selectedPack.replace(/_/g, " ");
      }
    });
  });

  $("#saveWorldBtn").addEventListener("click", async () => {
    const body = {
      theme: $("#themeInput").value.trim() || "My World",
      entity_word: $("#entityInput").value.trim() || "hero",
      pack: state.selectedPack || "",
      types: ["Spark", "Echo", "Pixel"],
    };
    const res = await fetch("/api/world", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    const data = await res.json();
    if (data.ok) {
      state.world = data.world;
      state.completed = new Set(data.completed || []);
      state.step = data.step || "play";
      showToast($("#worldToast"), "World saved! Story locked in.", true);
      showPanel();
      window.scrollTo({ top: 0, behavior: "smooth" });
    }
  });

  $("#btnFeed").addEventListener("click", () => {
    pet.hunger = Math.max(0, pet.hunger - 20);
    pet.xp += 10;
    state.playClicks.add("feed");
    renderPet("Care: need down, XP up");
  });
  $("#btnRest").addEventListener("click", () => {
    pet.energy = Math.min(100, pet.energy + 25);
    pet.hunger = Math.min(100, pet.hunger + 10);
    state.playClicks.add("rest");
    renderPet("Rest: energy up");
  });
  $("#btnTrain").addEventListener("click", () => {
    if (pet.energy >= 20) {
      pet.energy -= 20;
      pet.hunger = Math.min(100, pet.hunger + 15);
      pet.xp += 30;
      state.playClicks.add("train");
      renderPet("Train: big XP!");
    } else {
      renderPet("Too tired — Rest first.");
    }
  });

  $all(".quiz").forEach((btn) => {
    btn.addEventListener("click", () => {
      const ok = btn.dataset.ans === "30";
      showToast($("#varToast"), ok ? "Yes! 50 − 20 = 30." : "Not quite — start at 50, subtract 20.", ok);
      $("#varNext").disabled = !ok;
    });
  });
  $all(".quiz2").forEach((btn) => {
    btn.addEventListener("click", () => {
      const ok = btn.dataset.ans === "energy";
      showToast($("#bagToast"), ok ? "Right — open the energy pocket only." : "That pocket is something else.", ok);
      $("#bagNext").disabled = !ok;
    });
  });
  $all(".quiz3").forEach((btn) => {
    btn.addEventListener("click", () => {
      const ok = btn.dataset.ans === "no";
      showToast($("#ifToast"), ok ? "Correct — the if gate blocks Train." : "10 is less than 20, so Train should stop.", ok);
      $("#ifNext").disabled = !ok;
    });
  });

  $all(".feed-piece").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.feedOrder.push(btn.dataset.id);
      renderFeedStack();
    });
  });
  $("#feedReset").addEventListener("click", () => {
    state.feedOrder = [];
    $("#feedToast").textContent = "";
    renderFeedStack();
  });

  $("#runLab").addEventListener("click", async () => {
    const res = await fetch("/api/code-lab", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code: $("#codeArea").value }),
    });
    const data = await res.json();
    const el = $("#labToast");
    el.className = "toast " + (data.passed ? "ok" : "bad");
    el.innerHTML = (data.log || []).map((l) => `<div>${l}</div>`).join("");
    if (data.passed) {
      state.completed.add("code_lab");
      setTimeout(() => completeStep("code_lab"), 400);
    }
  });

  $all(".belt-btn").forEach((btn) => {
    btn.addEventListener("click", () => claimBelt(btn.dataset.beltId));
  });
  $("#autoPy").addEventListener("click", async () => {
    const res = await fetch("/api/check-python", { method: "POST" });
    const data = await res.json();
    if (data.ok) {
      state.terminal.python_version = true;
      showToast($("#termToast"), "Found " + data.version, true);
      unlockTerminalBelts();
    } else {
      showToast($("#termToast"), data.error || "Could not detect Python", false);
    }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  const area = $("#codeArea");
  if (area && window.QUEST.codeTemplate) area.value = window.QUEST.codeTemplate;
  wire();
  showPanel();
  renderPet();
});
)();
