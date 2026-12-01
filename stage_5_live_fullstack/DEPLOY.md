# 🚀 Deploy Your Sanctuary to the Live Web (Free)

You built it. Now the whole internet can play it.

## What You Need

- A free [GitHub](https://github.com) account
- A free [Render.com](https://render.com) account (sign up with GitHub)

## Step 1 — Push Your Code to GitHub

1. Create a new GitHub repository named `creature-sanctuary-quest` (public is fine for this quest).
2. From your project folder, run:

```bash
git init
git add .
git commit -m "Complete Creature Sanctuary Quest"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/creature-sanctuary-quest.git
git push -u origin main
```

(Replace `YOUR_USERNAME` with your real GitHub username.)

## Step 2 — Connect Render

1. Go to [https://render.com](https://render.com) and sign in with GitHub.
2. Click **New +** → **Blueprint**.
3. Pick your `creature-sanctuary-quest` repository.
4. Render reads the root `render.yaml` blueprint and sets up the web service for you.
5. Click **Apply**.

## Step 3 — Wait for the Green Light

- Build logs will show `pip install` and then your Flask app starting.
- When status is **Live**, click the `.onrender.com` URL.
- You should see **⚡ Live Creature Sanctuary** with Nova the Phoenix!

## Step 4 — Share Your Trophy Link

Send your live URL to a friend or family member:

> "I built this full-stack Python game from scratch — hatch a creature!"

## 🛠️ Deploy *Your* Code (Not Just the Solution)

After you finish the Stage 5 TODOs, edit `render.yaml`:

```yaml
startCommand: python stage_5_live_fullstack/starter.py
```

Commit, push, and Render will redeploy automatically.

## 🐛 Common Fix-Ups

| Problem | Fix |
| ------- | --- |
| Site sleeps after idle (free tier) | First visit can take ~30 seconds to wake up — that's normal |
| App crashes on boot | Check Render logs; confirm `requirements.txt` is at the repo root |
| Want a custom secret | In Render → Environment → set `SECRET_KEY` yourself |

## 🏆 You Did It

Terminal pet → classes → website → database → live API → **internet**.

Welcome to the rank of **Full-Stack Python Developer**.
