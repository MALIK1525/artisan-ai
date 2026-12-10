# 🎨 ARTISAN AI

> [!NOTE]
> An **evidence-grounded** historical art studio. Learn documented techniques, inspect sourced material records, and watch a labelled brush-motion simulation. This is a teaching simulation — **not** a claim to recreate a historical artist.

## 🚀 Live application

**https://artisan-ai-malikshanbasha06-7663.vercel.app**

> [!TIP]
> The hosted version runs the Python API and the web studio together. Choose an artist, review the documented stages, then run the brush simulation.

## ✨ What is included

| Area | Status | Details |
|---|---|---|
| Historical artist studio | ✅ Complete | Three artists with museum sources and technique stages |
| Material reference | ✅ Complete | Pigments, composition and handling notes |
| Brush-motion simulator | ✅ Complete | Deterministic animated strokes, labelled `AI_ESTIMATE` |
| Evidence register | ✅ Complete | Every claim carries one of five evidence classes |
| SQLite schema + helpers | ✅ Complete | Sources, artists, techniques, evidence with CHECK constraints |
| Automated tests | ✅ Complete | Database constraints, API routes, desktop shell test |
| Desktop shell (PySide6) | 🟡 Optional | Original Phase 1 shell retained for local desktop use |

## 🧱 Architecture

- `api/index.py` — FastAPI application and REST endpoints
- `web/` — responsive studio UI (HTML / CSS / vanilla JS)
- `database/` — SQLite schema and safe initialisation helpers
- `documentation/` — vision, architecture, roadmap and evidence policy
- `tests/` — pytest suite for API and database

## ▶️ Run locally

```powershell
cd C:\Users\malik\Downloads\ARTISAN_AI
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload --port 8000
# open http://127.0.0.1:8000
```

Run tests: `python -m pytest -q`

## 📜 Evidence policy

Every historical claim links to a source and carries a class: documented fact, scientific finding, expert interpretation, AI estimate, or experimental observation. Only AI estimates may be unsourced — enforced in the database. Original artwork references and AI reconstructions are stored separately.

---

Built by [MALIK1525](https://github.com/MALIK1525).
