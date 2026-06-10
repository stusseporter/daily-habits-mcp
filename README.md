# Daily Habits MCP

> **One habit. Every day. 30 days. The GitHub-style streak graph for your life.**

Free, open-source habit tracker. No account required. MIT licensed.

## Why

I tried 5 habit apps and kept 0. Daily Habits fixes that:

- **No account friction** — just a nickname, you're in
- **No paywall on streaks** — they're free forever
- **GitHub-style 7×30 grid** — visual commitment, shareable
- **Open source MIT** — your data is yours, fork it, run your own
- **Hood Harvard community** — Whop, YouTube, build in public

## Quick Start

```bash
git clone https://github.com/stusseporter/daily-habits-mcp
cd daily-habits-mcp
pip install fastapi uvicorn pydantic
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

## API

| Method | Path | Purpose |
|--------|------|---------|
| `POST` | `/api/signup` | Create user (no auth) |
| `GET` | `/api/habit/today?user_id=...` | Get today's habit |
| `POST` | `/api/checkin` | Mark today's habit done |
| `GET` | `/api/streak?user_id=...` | Get streak data + SVG |
| `GET` | `/u/{nickname}` | Public streak view |

Full docs: `http://127.0.0.1:8000/docs` (FastAPI auto-generated).

## Architecture

See [DESIGN.md](./DESIGN.md) for the full architecture plan, including:
- Database schema (Supabase)
- Cron schedule
- Email integration (Resend)
- Share-as-PNG
- Monetization model

## Roadmap

See [PRD.md](./PRD.md) for the 14-day build plan and 6-month revenue targets.

## License

MIT © Stephen Butler
