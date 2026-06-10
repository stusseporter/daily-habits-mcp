"""
Daily Habits MCP — Midnight Streak Calculator
Recalculates current_streak and longest_streak for all users.
"""
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from app.svg import calculate_current_streak, calculate_longest_streak


def calculate_streaks():
    """Recompute streaks for all users. For MVP, no-op since
    streaks are computed on-the-fly via the API. This cron is for
    the future Supabase version.
    """
    today = date.today()
    print(f"[{today}] Streak calculator cron fired.")
    # TODO: When wired to Supabase:
    # - Fetch all users
    # - For each user, fetch their checkins
    # - Calculate current_streak (consecutive days ending today/yesterday)
    # - Calculate longest_streak (max consecutive in history)
    # - UPSERT into streaks table


if __name__ == "__main__":
    calculate_streaks()
