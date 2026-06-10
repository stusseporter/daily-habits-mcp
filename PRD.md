# Daily Habits MCP — Product Requirements Document

**Version:** 1.0
**Date:** June 10, 2026
**Owner:** Stephen Butler
**Repo:** https://github.com/stusseporter/daily-habits-mcp
**License:** MIT (open-source from day 1)
**Status:** Pre-MVP

---

## 1. ONE-LINE PITCH

**A free, open-source daily digest that turns GitHub's productivity graph + your behavior into one habit, every day, for 30 days.** No account. No subscription. Just show up, get a habit, do it, log it, repeat.

## 2. THE PROBLEM (validated)

- **3.4M Google searches/month for "how to build a habit"** — proven demand
- **LinkedIn Learning 2025:** 80% of Gen-Z feel they're "not where they should be" by 25 → productivity anxiety
- **Atomic Habits 25M+ copies sold** — habit is the cultural moment
- **Productivity apps:** $4.6B market, growing 8% YoY
- **App Store top 10:** 7 of 10 free apps are habit/productivity/AI
- **Reddit r/getdisciplined:** 1.2M members, top posts = "I did X for 30 days, here's what happened"
- **Tim Ferriss's 30-day challenges** (5 AM club, 30-day no-complaint) — viral format

**Gap:** No product combines the **GitHub productivity graph aesthetic** (visual commitment, social proof) + **daily digest format** (bite-sized, daily ritual) + **no-account friction-free** (no Sign In with Google wall) + **open-source/community monetization** (Notion-style template give).

## 3. THE KILLER FEATURE (differentiation)

### **The 30-Day Streak Graph (GitHub-style)**

**Every user gets a public, shareable, 7×30 grid that fills with green squares for every day they completed a habit.**

**Why this wins:**
- **Visual proof** of discipline (like commit history)
- **Sharable** — screenshot it, post it, get social proof
- **Sunk-cost effect** — once you have 14 green squares, you don't want to break the chain
- **Duolingo's 5M MAU is built on this exact mechanic** — the streak
- **Atomic Habits reference:** "Don't break the chain" is the #1 habit cue

**But — Twist:** unlike Duolingo's paywall-to-streak-rescue, **the streak is 100% free forever, and the data is exportable / open.**

**This is the viral loop:**
1. User signs up (no account, just nickname)
2. Gets 1 habit for the day
3. Logs completion → green square
4. After 3 days → "Share your streak" prompt → tweet-able image
5. After 7 days → "Your habit so far" email digest
6. After 30 days → "Streak complete" + new challenge
7. The tweet + email reach new users → loop

**Every existing habit app has one of these elements. None have all of them + open-source + no-account + GitHub-aesthetic + free.**

## 4. TARGET USER

**Primary:** Solo developers, designers, writers, knowledge workers, 22-40, US/EU
- They already use GitHub (visualization is familiar)
- They know "30-day challenge" culture (Tim Ferriss, Atomic Habits)
- They have productivity app fatigue (tried 5, kept 0)
- They want something *simple enough to actually stick*

**Secondary:** Habit-change seekers, therapy clients, ADHD adults
- The no-account, free, low-pressure design speaks to this

**Tertiary:** Communities (Whop, Discord) — habit challenges for members
- Bulk admin tools, leaderboards

## 5. CORE FEATURES (MVP — ship in 14 days)

| # | Feature | Why |
|---|---------|-----|
| 1 | **No-account signup** (just nickname + email optional) | Zero friction to start |
| 2 | **Daily habit assignment** (1 per day, curated library of 50 habits) | The "right size" — not overwhelming |
| 3 | **30-day streak graph** (GitHub-style) | THE killer feature, viral mechanic |
| 4 | **Daily check-in** (mark done/skipped, 1-tap) | Sticks |
| 5 | **Share streak as image** (auto-generated PNG) | Viral loop |
| 6 | **Weekly email digest** (recap + next week's habits) | Brings users back |
| 7 | **Habit library** (50 habits across 5 categories) | Content depth |
| 8 | **Open-source repo** (this GitHub repo) | Trust, community contributions |

## 6. SECONDARY FEATURES (post-MVP)

- 90-day and 365-day challenges
- Custom habit creation
- Friend streaks (compare with friends, opt-in)
- Whop/Discord integration (for community challenges)
- Calendar export
- Habit reminders (email or webhook)
- Premium tier for advanced analytics ($4.99/mo, optional)

## 7. MONETIZATION (open-source, free, with revenue)

**Tier 1 — Free forever (this is the product):**
- Daily habit assignment
- Streak graph
- Email digest
- All core features

**Tier 2 — Whop community (this is the business):**
- "Build Your Own 30-Day Challenge" — group program $29/mo
- 1:1 coaching call: $99 one-time
- "Habit Stack Toolkit" (PDF + templates): $19

**Tier 3 — Sponsorship (post-traction, 10K+ users):**
- Newsletter sponsor
- Affiliate links (books, tools)
- "Featured Habit" sponsorship ($200-500/mo per slot)

**Tier 4 — SaaS (optional, never blocking free):**
- Custom habit creation: $4.99/mo
- Advanced analytics: $4.99/mo
- Team/family streaks: $9.99/mo

**Total estimated revenue at 1K users + Whop community:**
- Whop: 100 members × $29/mo = **$2,900/mo**
- Sponsorship: $500/mo (1-2 sponsors)
- Premium: 20 users × $4.99 = $100/mo
- **Total: $3,500/mo at 1K free users**

## 8. SUCCESS METRICS

| Metric | Target (Day 30) | Target (Day 90) | Target (Day 180) |
|--------|----------------|-----------------|------------------|
| **Total signups** | 500 | 5,000 | 25,000 |
| **7-day retention** | 40% | 50% | 60% |
| **30-day completion rate** | 10% | 15% | 20% |
| **Streak shared on social** | 50 (10%) | 500 (10%) | 2,500 (10%) |
| **Whop community members** | 10 | 50 | 200 |
| **Whop MRR** | $290 | $1,450 | $5,800 |

## 9. TECH STACK

**Frontend:** Static HTML + Tailwind + minimal JS (no React, no build step)
- One file: `index.html`
- Serverless-friendly
- Loads in <500ms

**Backend:** FastAPI (Python) on Hostinger VPS or Railway
- Lightweight, fast
- Same stack as the other Hood Harvard projects

**Database:** Supabase (Postgres)
- Free tier covers 50K users
- Real-time for streak updates
- Already in Steve's stack

**Email:** Resend (free tier = 3K/mo, then $20/mo for 50K)
- Daily digest, weekly recap, welcome

**Background jobs:** Cron on VPS (already in stack)
- Daily habit assignment at 6 AM ET
- Email digest at 7 AM ET
- Streak check at midnight ET

**Charts:** SVG generation server-side (no JS library)
- GitHub-style 7×30 grid = 1 SVG element
- 10 lines of Python

**Hosting:** Hostinger VPS (existing) or Railway ($5/mo)
- Already paid for

## 10. THE 14-DAY BUILD PLAN

| Day | Deliverable |
|-----|------------|
| **1** | PRD + design doc + repo init ✅ **You are here** |
| **2-3** | Database schema (Supabase) + 50-habit library content |
| **4-5** | FastAPI backend: signup, habit assignment, check-in, streak calculation |
| **6-7** | Frontend: index.html with habit of the day + check-in button |
| **8-9** | Streak graph SVG generator + share-as-PNG |
| **10-11** | Daily cron + Resend email digest |
| **12** | Landing page + SEO + OG image |
| **13-14** | Whop community + YouTube launch video + ProductHunt prep |

## 11. RISKS + MITIGATION

| Risk | Mitigation |
|------|-----------|
| **Low retention** (people sign up, don't come back) | Email digest brings them back; streak mechanic creates sunk cost |
| **Habit library too small** | Start with 50, grow to 200 over 60 days based on what people actually use |
| **Tech complexity** | Static frontend + FastAPI + Supabase = 1-2 engineers can ship |
| **No marketing budget** | Build in public on Twitter, YouTube, Hood Harvard, Reddit (r/getdisciplined) |
| **Open-source risk** (people fork, no revenue) | The community is the moat. The product is the funnel. The Whop is the business. |

## 12. WHY THIS WINS (the differentiator summary)

| App | Free? | No-account? | GitHub-aesthetic? | 30-day? | Open-source? |
|-----|-------|------------|-------------------|---------|--------------|
| **Daily Habits MCP** | ✅ | ✅ | ✅ | ✅ | ✅ |
| Duolingo | ❌ | ✅ | ❌ | ❌ | ❌ |
| Habitica | ✅ | ✅ | ❌ | ❌ | ❌ |
| Streaks (iOS) | ❌ | ✅ | ❌ | ❌ | ❌ |
| Productive | ❌ | ✅ | ❌ | ❌ | ❌ |
| Notion templates | ✅ | ❌ | ❌ | ❌ | ❌ |

**No one has all six. This will.**

---

**END OF PRD — v1.0, June 10, 2026**
