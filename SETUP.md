# How to turn on your LinkedIn automation (no coding)

Everything is already built and already on your main branch.
You only need to do these 3 things **once**.

---

## Step 1 — Get your Anthropic key
1. Open **console.anthropic.com** in a browser.
2. Sign up / log in.
3. Left menu → **API Keys** → **Create Key**.
4. Copy the long text that starts with `sk-ant-...`

(You will also need to add a small amount of credit/billing on that site —
each post costs only a few rupees.)

---

## Step 2 — Paste the key into GitHub (one time)
1. Open your repo on GitHub: **d3cipher/javatesting**
2. Click **Settings** (top menu).
3. Left side → **Secrets and variables** → **Actions**.
4. Green button **New repository secret**.
5. Name: `ANTHROPIC_API_KEY`
6. Secret: paste your `sk-ant-...` key.
7. Click **Add secret**.

---

## Step 3 — Run it
1. Click the **Actions** tab (top menu).
2. Left side → click **Generate LinkedIn Post Kit**.
3. Right side → **Run workflow** button → **Run workflow**.
4. Wait ~3–5 minutes.

Your finished posts appear in the **`posts`** folder, named by date
(example: `posts/2026-06-09.md`).
Open it → copy the version you like → paste into LinkedIn. Done.

---

## After that — it runs by itself
Every **Tuesday, Wednesday, Thursday at 8 AM IST**, a fresh post kit is
created automatically and saved in the `posts` folder. Just open and post.

---

## ⚠️ Ignore the "Create PR" button
You do **not** need to create a pull request. The automation is already on
your main branch. If you see *"No commits found between branches"*, that is
normal — just close it and use the steps above.
