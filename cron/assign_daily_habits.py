"""
Daily Habits MCP — Daily 6 AM ET Habit Assignment Cron
Picks today's habit for each user. Round-robin by category.
"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from data.habits_lib import HABITS


def assign_today():
    """Pick today's habit for each user. For MVP, this is a no-op since
    habits are assigned on signup. This cron is for the future Supabase version.
    """
    today = date.today()
    print(f"[{today}] Habit assignment cron fired.")
    print(f"Library: {len(HABITS)} habits across {len(set(h['category'] for h in HABITS))} categories")
    # TODO: When wired to Supabase:
    # - Fetch all active users
    # - For each user, pick today's habit (round-robin by category, avoid last 3 days)
    # - INSERT into daily_assignments table
    # - Mark as not yet completed


if __name__ == "__main__":
    assign_today()
