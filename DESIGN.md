# Daily Habits MCP — Design & Architecture Plan

**Repo:** https://github.com/stusseporter/daily-habits-mcp
**Stack:** FastAPI + Supabase + Resend + Static HTML
**Date:** June 10, 2026

---

## 1. SYSTEM ARCHITECTURE

```
┌─────────────────────────────────────────────────────────┐
│                    USER (Browser)                        │
│  index.html (Tailwind, ~50KB total)                      │
└──────────┬──────────────────────────────────────────────┘
           │ HTTPS
           ▼
┌─────────────────────────────────────────────────────────┐
│              FastAPI Backend (Hostinger VPS)             │
│  ┌─────────────────────────────────────────────────────┐ │
│  │ /api/signup  /api/habit/today  /api/checkin         │ │
│  │ /api/streak  /api/share  /api/digest               │ │
│  └─────────────────────────────────────────────────────┘ │
│  ┌─────────────────────────────────────────────────────┐ │
│  │  Habit Library (50 habits, JSON)                    │ │
│  │  Streak Calculator (date math)                      │ │
│  │  SVG Generator (7×30 grid)                          │ │
│  │  Share Image Renderer (PIL)                         │ │
│  └─────────────────────────────────────────────────────┘ │
└──────┬────────────────────┬─────────────────────────────┘
       │                    │
       ▼                    ▼
┌──────────────┐    ┌──────────────────┐
│  Supabase    │    │  Resend          │
│  (Postgres)  │    │  (Email)         │
│  - users     │    │  - daily digest  │
│  - checkins  │    │  - weekly recap  │
│  - streaks   │    │  - welcome       │
└──────────────┘    └──────────────────┘
       ▲                    ▲
       │                    │
┌──────┴────────────────────┴─────────────────────────────┐
│              Cron (VPS, daily at 6 AM ET)                │
│  - assign daily habit                                   │
│  - send digest emails                                   │
│  - calculate streak at midnight                         │
└─────────────────────────────────────────────────────────┘
```

## 2. DATABASE SCHEMA (Supabase Postgres)

```sql
-- Users (no account, just nickname)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nickname TEXT NOT NULL,
    email TEXT,
    joined_at TIMESTAMP DEFAULT NOW(),
    timezone TEXT DEFAULT 'America/New_York',
    is_active BOOLEAN DEFAULT TRUE
);

-- The 50-habit library
CREATE TABLE habits (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    category TEXT,  -- 'morning', 'health', 'mind', 'work', 'social'
    difficulty INT DEFAULT 1,  -- 1-3
    duration_minutes INT DEFAULT 5,
    icon TEXT  -- emoji
);

-- Daily assignment per user
CREATE TABLE daily_assignments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    habit_id INT REFERENCES habits(id),
    assigned_date DATE NOT NULL,
    completed BOOLEAN DEFAULT FALSE,
    completed_at TIMESTAMP,
    UNIQUE(user_id, assigned_date)
);

-- Streak tracking (computed)
CREATE TABLE streaks (
    user_id UUID PRIMARY KEY REFERENCES users(id),
    current_streak INT DEFAULT 0,
    longest_streak INT DEFAULT 0,
    total_checkins INT DEFAULT 0,
    last_checkin_date DATE
);
```

## 3. API ENDPOINTS

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/api/signup` | Create user, return user_id + first habit |
| GET | `/api/habit/today` | Get today's habit for user |
| POST | `/api/checkin` | Mark habit done (today's) |
| GET | `/api/streak` | Get current streak data |
| GET | `/api/share.png` | Generate shareable PNG of streak graph |
| GET | `/` | Landing page |
| GET | `/u/{nickname}` | Public streak view |

## 4. THE 50 HABITS (MVP library)

### Morning (10)
1. 5-min cold shower
2. Make your bed
3. 10-min morning walk
4. Drink 16oz water before coffee
5. No phone for first 30 min
6. 5-min gratitude journal
7. 10-min stretch
8. Read 5 pages of a book
9. Meditate 5 min
10. Tidy one surface (desk/table)

### Health (10)
11. 30-min workout
12. 10K steps
13. Eat one piece of fruit
14. No sugary drinks
15. 8 hours sleep
16. Take the stairs
17. Cook one meal
18. 5-min foam roll
19. Stand for 1 hour straight
20. Floss

### Mind (10)
21. 20-min deep work session
22. 5-min box breathing
23. Write down 3 priorities
24. Read 1 article fully
25. 10-min journaling
26. Learn 1 new word
27. 15-min language practice
28. 10-min drawing/doodling
29. 5-min meditation
30. Inbox zero (5-min sweep)

### Work (10)
31. No social media till lunch
32. 1 hour no meetings
33. Reply to 5 emails
34. Update 1 task in your tracker
35. Review your calendar tomorrow
36. 1 hour focused on hardest task
37. Reach out to 1 person
38. Take a real lunch break
39. Learn 1 keyboard shortcut
40. End-of-day shutdown ritual

### Social (10)
41. Send 1 thank-you message
42. Call a friend/family
43. Compliment a stranger
44. Share something you made
45. Listen to a podcast episode
46. Write a handwritten note
47. Active listening 10 min
48. Plan a hangout
49. Surprise a loved one
50. End-of-day: 3 things that went well

## 5. THE 7×30 STREAK GRID (SVG)

**Visual:** GitHub-contribution-graph-aesthetic
- 7 rows (Sun-Sat) × 30 columns (days)
- Each cell: 12px × 12px, 2px gap
- Total: 218px × 90px
- **Empty cell:** `#ebedf0` (light gray)
- **Completed:** `#39d353` (GitHub green) — the "done" state
- **Today:** outlined ring
- **Skipped:** `#fbcaca` (light red) — the "missed" state
- **Stats overlay:** "🔥 14 day streak" + total check-ins

**Generated server-side as SVG, ~15 lines of Python:**

```python
def render_streak_svg(checkins: list[date]) -> str:
    """Render a 7×30 grid. checkins = list of completed dates."""
    cells = []
    for col in range(30):  # last 30 days
        for row in range(7):  # 0=Sun
            day = today - timedelta(days=29-col)
            is_completed = day in checkins
            is_today = day == today
            color = "#39d353" if is_completed else "#ebedf0"
            cells.append(f'<rect x="{col*14}" y="{row*14}" width="12" height="12" fill="{color}" rx="2"/>')
    return f'<svg width="442" height="100" xmlns="http://www.w3.org/2000/svg">{"".join(cells)}</svg>'
```

## 6. SHARE-AS-PNG (PIL)

**Output:** 1200×630 (Twitter OG image size)
- Title: "🔥 14-day streak"
- Subtitle: "I committed to one habit for 14 days with Daily Habits"
- Embedded streak graph (SVG → PNG)
- "Try it: dailyhabits.com" + QR code

**Total code:** ~40 lines of PIL

## 7. THE FRONTEND (one file, 50KB)

```
index.html (no React, no build)
├── <head> — Tailwind CDN, OG tags, favicon
├── <body>
│   ├── Hero: "One habit. Every day. 30 days."
│   ├── Today's habit (if logged in)
│   ├── Check-in button (1-tap)
│   ├── Streak graph (embedded SVG)
│   ├── "Share my streak" button → PNG download
│   └── Footer: open-source, Hood Harvard, GitHub link
└── <script> — 50 lines, fetch /api/checkin, update DOM
```

**No JavaScript framework. No build step. Loads in <500ms on 3G.**

## 8. CRON JOBS (VPS)

| Time (ET) | Job | What it does |
|-----------|-----|--------------|
| 6:00 AM | `assign_daily_habits.py` | For each user, pick today's habit from library (round-robin by category) |
| 7:00 AM | `send_daily_emails.py` | Send "Today's habit" email via Resend (if user has email) |
| 7:00 PM | `send_evening_reminder.py` | Send "Don't break the chain" reminder if not checked in |
| 9:00 PM | `send_share_prompt.py` | If streak >=3, send "Share your streak" prompt |
| Monday 7 AM | `send_weekly_digest.py` | Send weekly recap to active users |
| Midnight | `calculate_streaks.py` | For each user, recompute current_streak, longest_streak |

## 9. THE OPEN-SOURCE MONETIZATION (the non-obvious move)

**Daily Habits MCP is open-source MIT.** Anyone can fork, run, modify.

**The revenue model is *not* the code. It's the community:**

1. **Whop community: "Build Your Own 30-Day Challenge"** — $29/mo
2. **GitHub Sponsors** — if the project gets 1K stars, enable sponsors
3. **1:1 coaching** — $99 one-time, 30-min call
4. **Premium analytics tier** — $4.99/mo, optional, never blocks free
5. **Habit challenge packs** — themed 30-day bundles, $19 each

**The math:** Open-source = viral distribution. Community = the actual business. Hood Harvard = the funnel.

## 10. THE LAUNCH PLAY (Week 14-15)

| Channel | Action |
|---------|--------|
| **Hood Harvard YouTube** | "I built a free habit app — here's why" (5-min video, 1K subs see it) |
| **Product Hunt** | Launch Tuesday 12:01 AM PT (Hood Harvard comment + share) |
| **Reddit r/getdisciplined** | "I built a free 30-day habit app, AMA" |
| **Reddit r/SideProject** | "Daily Habits — open-source habit tracker" |
| **Twitter/X** | "Building in public — daily commits to daily-habits-mcp" |
| **Hacker News** | "Show HN: Daily Habits — free, no-account, open-source" |
| **IndieHackers** | "Building a free habit app, here's my open-source launch" |
| **LinkedIn** | Share with developer/founder network |

**Goal Day 30: 500 signups. Day 90: 5,000. Day 180: 25,000.**

## 11. THE FIRST 14 DAYS — DETAILED BUILD SCHEDULE

| Day | Task | Output |
|-----|------|--------|
| 1 | PRD + Design (this doc) ✅ | `/PRD.md` + `/DESIGN.md` |
| 2 | Supabase setup + schema | `supabase/schema.sql` |
| 3 | Habit library content | `data/habits.json` (50 habits) |
| 4 | FastAPI skeleton + signup endpoint | `app/main.py`, `app/auth.py` |
| 5 | Habit assignment + check-in logic | `app/habits.py`, `app/checkin.py` |
| 6 | Streak calculator + GET endpoints | `app/streak.py` |
| 7 | Frontend HTML (hero, today's habit) | `static/index.html` |
| 8 | Streak graph SVG + check-in UI | `app/svg.py`, frontend integration |
| 9 | Share-as-PNG endpoint | `app/share.py` (PIL) |
| 10 | Resend setup + daily email | `app/email.py` |
| 11 | Cron jobs (6 jobs) | `cron/*.py` |
| 12 | Landing page + SEO + OG image | `static/landing.html` |
| 13 | Whop community + community page | `static/community.html` |
| 14 | Launch: YouTube + PH + Reddit | `LAUNCH.md` checklist |

## 12. THE FILE STRUCTURE

```
daily-habits-mcp/
├── README.md
├── PRD.md                        ← You are here
├── DESIGN.md                     ← You are here
├── LICENSE                       ← MIT
├── app/
│   ├── main.py                   ← FastAPI entry
│   ├── habits.py                 ← habit assignment logic
│   ├── checkin.py                ← check-in endpoint
│   ├── streak.py                 ← streak calculator
│   ├── svg.py                    ← SVG generator
│   ├── share.py                  ← PIL PNG renderer
│   └── email.py                  ← Resend integration
├── data/
│   └── habits.json               ← 50 habits
├── supabase/
│   └── schema.sql
├── cron/
│   ├── assign_daily_habits.py
│   ├── send_daily_emails.py
│   ├── send_evening_reminder.py
│   ├── send_share_prompt.py
│   ├── send_weekly_digest.py
│   └── calculate_streaks.py
├── static/
│   ├── index.html                ← The app (one file)
│   ├── landing.html              ← Marketing
│   └── community.html            ← Whop funnel
└── tests/
    └── test_streak.py
```

## 13. WHY THIS WINS — FINAL

**The killer feature is the GitHub-style 7×30 streak graph** — visual, shareable, viral. Combined with **no-account signup**, **free forever**, and **open-source MIT**, no existing app matches all 6 dimensions.

**The business is the Whop community + premium tier** — the code is the funnel, the community is the moat, Hood Harvard is the distribution.

**This is buildable in 14 days. This ships.**

---

**END OF DESIGN — v1.0, June 10, 2026**
