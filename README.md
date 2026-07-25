# SmartCampus EIS

An AI-powered campus energy monitoring dashboard. It watches 90 days of real energy data (classrooms, corridors, library, backup generator), automatically flags waste using machine learning, explains *why* each flag happened, forecasts the next 14 days, and generates an ESG report — all on one live dashboard.

Built on real energy monitoring data from UPES, Dehradun (April–June 2026).

> **New here? Just follow the steps below top to bottom — nothing to guess.**

---

## What you need before you start

Install these once if you don't already have them:

| Tool | Check if you have it | Get it |
|---|---|---|
| **Python 3.12** | open a terminal, run `py -3.12 --version` | [python.org/downloads](https://www.python.org/downloads/) |
| **Node.js 18+** | run `node --version` | [nodejs.org](https://nodejs.org/) |
| **Git** | run `git --version` | [git-scm.com](https://git-scm.com/) |

You do **not** need to install anything else manually — everything else (FastAPI, React, the ML libraries) gets installed automatically in the steps below.

---

## Step 1 — Get the code

Open a terminal (Command Prompt, PowerShell, or Git Bash) and run:

```bash
git clone https://github.com/Bansal7976/smartcampus-eis.git
cd smartcampus-eis
```

---

## Step 2 — Start the backend (the AI/data engine)

```bash
cd backend
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m uvicorn main:app --port 8000
```

Wait until you see this line in the terminal — **don't move to Step 3 before this appears**:

```
INFO:     Application startup complete.
```

The first time you run this, it also seeds 90 days of sample data and trains the ML model, so it may take a little longer than usual.

Leave this terminal window open and running. Check it worked by opening **http://localhost:8000/docs** in a browser — you should see an API docs page.

---

## Step 3 — Start the frontend (the dashboard you actually look at)

Open a **new, second terminal window** (keep the backend one running in the first), then:

```bash
cd smartcampus-eis/frontend
npm install --legacy-peer-deps
npm run dev
```

You'll see something like:

```
➜  Local:   http://localhost:5173/
```

Open **http://localhost:5173** in your browser. That's the app.

---

## You're done — what to click

| Page | What it shows |
|---|---|
| **Dashboard** | Live stats, energy trend chart, 13-week heatmap |
| **Anomalies** | Every waste event the AI has flagged, with severity and cause |
| **Alerts** | A feed you can confirm / dismiss, like a facilities team would |
| **Reports** | ESG scorecard + monthly energy chart |
| **Forecast** | 14-day AI forecast of upcoming energy waste |
| **Simulator** | Feed in a reading yourself and watch the AI detect it live — best page for a demo |
| **AI Chat** | Ask a question in plain English about the energy data |

**For a live demo:** go to **Simulator** → click "Recreate Apr 15 Anomaly" → click "Run Simulation". You'll see the AI flag it, name the cause, and give a recommendation in real time.

---

## Troubleshooting

**Forecast page shows an error about "stan backend" / Prophet.**
This only happens the first time, on a brand-new computer. Prophet's forecasting engine needs a small one-time compile step. In the backend terminal (with `.venv` active), run:
```bash
.venv\Scripts\python -c "import cmdstanpy; cmdstanpy.install_cmdstan()"
```
This needs a C++ compiler already on your machine (e.g. from Visual Studio or MinGW) and can take **15–20 minutes**. Do this well before you need to present, not right before.

**AI Chat says "AI chat is not configured".**
That's expected and not an error — it works fine without any setup. If you want real natural-language answers instead of the fallback message, create a file `backend/.env` with:
```
OPENAI_API_KEY=sk-your-key-here
```
then restart the backend.

**Port already in use / "address already in use" error.**
Something is already running on port 8000 or 5173. Close any old terminal windows running this project and try again.

---

## Tech stack

- **Backend:** FastAPI + SQLAlchemy (async) + SQLite
- **Anomaly detection:** scikit-learn — Isolation Forest (unsupervised)
- **Recommendations:** rule-based decision logic (explainable, not a black box)
- **Forecasting:** Prophet (Meta)
- **AI chat:** LangChain + GPT-4o-mini (optional, has a fallback with no key)
- **Background monitoring:** APScheduler — re-checks for anomalies every 5 minutes automatically
- **Frontend:** React 18 + Vite + Tailwind CSS + Recharts
