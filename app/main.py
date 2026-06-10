"""
Daily Habits MCP — FastAPI Backend

Endpoints:
  POST /api/signup              - Create user, return user_id + first habit
  GET  /api/habit/today         - Get today's habit for user
  POST /api/checkin             - Mark today's habit done
  GET  /api/streak              - Get current streak data
  GET  /api/share.png           - Generate shareable PNG of streak
  GET  /                       - Landing page
  GET  /u/{nickname}           - Public streak view
  GET  /api/health             - Health check

This is the MVP scaffold. All data lives in-memory (for now).
For production, wire to Supabase Postgres (see supabase/schema.sql).
"""
from datetime import date, datetime, timedelta
from typing import Optional
from pathlib import Path
import hashlib
import json

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# Local imports
import sys
sys.path.insert(0, str(Path(__file__).parent))
from svg import render_streak_svg, calculate_current_streak, calculate_longest_streak
from data.habits_lib import HABITS

app = FastAPI(
    title="Daily Habits MCP",
    description="Free, open-source daily habit tracker with GitHub-style streak graph",
    version="0.1.0",
)

# Serve static frontend
STATIC_DIR = Path(__file__).parent.parent / "static"
if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the frontend."""
    index = STATIC_DIR / "index.html"
    if index.exists():
        return HTMLResponse(content=index.read_text())
    return HTMLResponse(content="<h1>Daily Habits MCP</h1><p>Frontend not yet built. See /docs for API.</p>")

# ---- In-memory storage (replace with Supabase in production) ----
USERS: dict = {}  # user_id -> {nickname, email, joined_at, timezone}
CHECKINS: dict = {}  # user_id -> set of completed dates
DAILY_ASSIGNMENT: dict = {}  # user_id -> {date: habit_id}


# ---- Pydantic models ----
class SignupRequest(BaseModel):
    nickname: str
    email: Optional[str] = None
    timezone: str = "America/New_York"


class SignupResponse(BaseModel):
    user_id: str
    nickname: str
    first_habit: dict
    message: str


class CheckinRequest(BaseModel):
    user_id: str


class CheckinResponse(BaseModel):
    success: bool
    completed_at: str
    current_streak: int
    total_checkins: int
    message: str


class StreakResponse(BaseModel):
    user_id: str
    nickname: str
    current_streak: int
    longest_streak: int
    total_checkins: int
    last_checkin_date: Optional[str]
    streak_svg: str  # SVG string, embedded


# ---- Habit assignment logic ----
def pick_habit_for_user(user_id: str, today: date) -> dict:
    """Pick today's habit for user. Round-robin by category to avoid repeats."""
    # First time: pick a beginner habit
    if user_id not in DAILY_ASSIGNMENT or not DAILY_ASSIGNMENT[user_id]:
        # Pick a difficulty-1 morning habit to start
        easy_morning = [h for h in HABITS if h["difficulty"] == 1 and h["category"] == "morning"]
        return easy_morning[today.toordinal() % len(easy_morning)]

    # Otherwise: avoid the most recent habit, rotate through categories
    recent_habits = [DAILY_ASSIGNMENT[user_id][d] for d in sorted(DAILY_ASSIGNMENT[user_id].keys())[-7:]]
    recent_categories = [HABITS[h-1]["category"] for h in recent_habits if h <= len(HABITS)]

    # Pick a habit from a category not used in the last 3 days
    used_recently = set()
    for d in sorted(DAILY_ASSIGNMENT[user_id].keys())[-3:]:
        used_recently.add(DAILY_ASSIGNMENT[user_id][d])

    available = [h for h in HABITS if h["id"] not in used_recently]
    if not available:
        available = HABITS

    # Round-robin by today.weekday() so days are predictable
    return available[today.toordinal() % len(available)]


# ---- API endpoints ----
@app.get("/api/health")
async def health():
    return {"status": "ok", "habits_loaded": len(HABITS), "users": len(USERS)}


@app.post("/api/signup", response_model=SignupResponse)
async def signup(req: SignupRequest):
    """Create a new user. No account — just nickname."""
    # Generate user_id from nickname + timestamp
    user_id = hashlib.sha256(
        f"{req.nickname}:{datetime.utcnow().isoformat()}".encode()
    ).hexdigest()[:16]

    USERS[user_id] = {
        "nickname": req.nickname,
        "email": req.email,
        "joined_at": datetime.utcnow().isoformat(),
        "timezone": req.timezone,
    }
    CHECKINS[user_id] = set()
    DAILY_ASSIGNMENT[user_id] = {}

    today = date.today()
    habit = pick_habit_for_user(user_id, today)
    DAILY_ASSIGNMENT[user_id][today] = habit["id"]

    return SignupResponse(
        user_id=user_id,
        nickname=req.nickname,
        first_habit=habit,
        message=f"Welcome {req.nickname}! Today's habit: {habit['title']}",
    )


@app.get("/api/habit/today")
async def get_today_habit(user_id: str):
    """Get today's habit for a user."""
    if user_id not in USERS:
        raise HTTPException(404, "User not found")

    today = date.today()
    if today not in DAILY_ASSIGNMENT[user_id]:
        habit = pick_habit_for_user(user_id, today)
        DAILY_ASSIGNMENT[user_id][today] = habit["id"]
    else:
        habit = HABITS[DAILY_ASSIGNMENT[user_id][today] - 1]

    is_completed = today in CHECKINS[user_id]

    return {
        "user_id": user_id,
        "habit": habit,
        "is_completed": is_completed,
        "date": today.isoformat(),
    }


@app.post("/api/checkin", response_model=CheckinResponse)
async def checkin(req: CheckinRequest):
    """Mark today's habit as done."""
    if req.user_id not in USERS:
        raise HTTPException(404, "User not found")

    today = date.today()
    if today not in CHECKINS[req.user_id]:
        CHECKINS[req.user_id].add(today)

    completed_at = datetime.utcnow().isoformat()
    current = calculate_current_streak(CHECKINS[req.user_id], today)

    return CheckinResponse(
        success=True,
        completed_at=completed_at,
        current_streak=current,
        total_checkins=len(CHECKINS[req.user_id]),
        message=f"🔥 {current}-day streak! Come back tomorrow.",
    )


@app.get("/api/streak", response_model=StreakResponse)
async def get_streak(user_id: str):
    """Get streak data + embedded SVG for the user."""
    if user_id not in USERS:
        raise HTTPException(404, "User not found")

    today = date.today()
    completed = CHECKINS[user_id]
    current = calculate_current_streak(completed, today)
    longest = calculate_longest_streak(completed)
    last = max(completed).isoformat() if completed else None
    svg = render_streak_svg(completed, today)

    return StreakResponse(
        user_id=user_id,
        nickname=USERS[user_id]["nickname"],
        current_streak=current,
        longest_streak=longest,
        total_checkins=len(completed),
        last_checkin_date=last,
        streak_svg=svg,
    )


@app.get("/api/share.png")
async def share_png(user_id: str):
    """Generate shareable PNG of streak graph."""
    if user_id not in USERS:
        raise HTTPException(404, "User not found")

    # For MVP: return SVG, in production render with PIL
    today = date.today()
    completed = CHECKINS[user_id]
    svg = render_streak_svg(completed, today)
    current = calculate_current_streak(completed, today)

    # Wrap SVG in a basic HTML page for the share preview
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>🔥 {current}-day streak — {USERS[user_id]['nickname']}</title>
        <meta property="og:title" content="🔥 {current}-day streak on Daily Habits">
        <meta property="og:description" content="I committed to one habit for {current} days. Try it: dailyhabits.com">
    </head>
    <body style="background:#0d1117;color:#fff;font-family:system-ui;padding:40px;text-align:center">
        <h1 style="color:#39d353;font-size:48px">🔥 {current}-day streak</h1>
        <p style="color:#8b949e">{USERS[user_id]['nickname']} on Daily Habits</p>
        {svg}
        <p style="margin-top:40px"><a href="https://dailyhabits.com" style="color:#39d353">Start your own →</a></p>
    </body>
    </html>
    """
    return HTMLResponse(content=html)


@app.get("/u/{nickname}", response_class=HTMLResponse)
async def public_streak(nickname: str):
    """Public profile page (no auth, just a shared view)."""
    # Find user by nickname (simple lookup)
    matching = [uid for uid, u in USERS.items() if u["nickname"] == nickname]
    if not matching:
        return HTMLResponse(
            f"<html><body style='background:#0d1117;color:#fff;font-family:system-ui;padding:40px;text-align:center'>"
            f"<h1>User not found</h1>"
            f"<p><a href='/' style='color:#39d353'>Back to Daily Habits</a></p>"
            f"</body></html>"
        )

    user_id = matching[0]
    today = date.today()
    completed = CHECKINS[user_id]
    current = calculate_current_streak(completed, today)
    longest = calculate_longest_streak(completed)
    svg = render_streak_svg(completed, today)

    return HTMLResponse(f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{nickname}'s streak — Daily Habits</title>
        <meta property="og:title" content="🔥 {nickname} has a {current}-day streak on Daily Habits">
        <meta property="og:description" content="One habit, every day. Free, open-source habit tracker.">
    </head>
    <body style="background:#0d1117;color:#fff;font-family:system-ui;padding:40px;text-align:center">
        <h1>{nickname}</h1>
        <h2 style="color:#39d353;font-size:64px">🔥 {current} day streak</h2>
        <p style="color:#8b949e">Longest: {longest} · Total: {len(completed)}</p>
        <div style="display:inline-block;background:#161b22;padding:20px;border-radius:8px;margin:20px">
            {svg}
        </div>
        <p style="margin-top:40px"><a href='/' style='color:#39d353'>Start your own →</a></p>
    </body>
    </html>
    """)


# ---- Run directly ----
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001, log_level="info")
