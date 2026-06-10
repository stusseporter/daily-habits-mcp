"""
Daily Habits MCP — Daily 7 AM ET Email Digest
Sends "Today's habit" email to all users with email addresses.
Requires Resend API key in env: RESEND_API_KEY
"""
import os
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from data.habits_lib import HABITS


def send_digest():
    """Send today's habit email to all active users with email."""
    today = date.today()
    print(f"[{today}] Daily digest cron fired.")

    # Pick today's habit (round-robin by day of year)
    habit = HABITS[today.tordinal() % len(HABITS)]

    subject = f"Today's habit: {habit['title']} {habit['icon']}"
    body = f"""
    <h1>Good morning.</h1>
    <p>Today's habit: <strong>{habit['title']}</strong></p>
    <p>Category: {habit['category']} · Duration: {habit['duration_minutes']} min · Difficulty: {habit['difficulty']}/3</p>
    <p>Don't break the chain. <a href="https://dailyhabits.com">Check in →</a></p>
    """

    print(f"Would send: {subject}")
    print(f"Body: {body[:200]}")

    # TODO: When wired to Resend:
    # - Fetch all users with email + is_active=true
    # - For each user, send via Resend
    # - Track open rates (Resend provides this)


if __name__ == "__main__":
    send_digest()
