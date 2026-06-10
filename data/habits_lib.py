"""
Daily Habits MCP — Habit Library
50 habits across 5 categories.
Source: PRD.md
"""
import json
from pathlib import Path

HABITS = [
    # Morning (10)
    {"id": 1, "title": "5-min cold shower", "category": "morning", "difficulty": 2, "duration_minutes": 5, "icon": "🚿"},
    {"id": 2, "title": "Make your bed", "category": "morning", "difficulty": 1, "duration_minutes": 2, "icon": "🛏️"},
    {"id": 3, "title": "10-min morning walk", "category": "morning", "difficulty": 1, "duration_minutes": 10, "icon": "🚶"},
    {"id": 4, "title": "Drink 16oz water before coffee", "category": "morning", "difficulty": 1, "duration_minutes": 2, "icon": "💧"},
    {"id": 5, "title": "No phone for first 30 min", "category": "morning", "difficulty": 3, "duration_minutes": 30, "icon": "📵"},
    {"id": 6, "title": "5-min gratitude journal", "category": "morning", "difficulty": 1, "duration_minutes": 5, "icon": "📓"},
    {"id": 7, "title": "10-min stretch", "category": "morning", "difficulty": 1, "duration_minutes": 10, "icon": "🤸"},
    {"id": 8, "title": "Read 5 pages of a book", "category": "morning", "difficulty": 1, "duration_minutes": 10, "icon": "📖"},
    {"id": 9, "title": "Meditate 5 min", "category": "morning", "difficulty": 2, "duration_minutes": 5, "icon": "🧘"},
    {"id": 10, "title": "Tidy one surface", "category": "morning", "difficulty": 1, "duration_minutes": 3, "icon": "✨"},

    # Health (10)
    {"id": 11, "title": "30-min workout", "category": "health", "difficulty": 3, "duration_minutes": 30, "icon": "💪"},
    {"id": 12, "title": "10K steps", "category": "health", "difficulty": 2, "duration_minutes": 90, "icon": "👟"},
    {"id": 13, "title": "Eat one piece of fruit", "category": "health", "difficulty": 1, "duration_minutes": 1, "icon": "🍎"},
    {"id": 14, "title": "No sugary drinks", "category": "health", "difficulty": 2, "duration_minutes": 0, "icon": "🥤"},
    {"id": 15, "title": "8 hours sleep", "category": "health", "difficulty": 2, "duration_minutes": 0, "icon": "😴"},
    {"id": 16, "title": "Take the stairs", "category": "health", "difficulty": 1, "duration_minutes": 5, "icon": "🪜"},
    {"id": 17, "title": "Cook one meal", "category": "health", "difficulty": 2, "duration_minutes": 30, "icon": "🍳"},
    {"id": 18, "title": "5-min foam roll", "category": "health", "difficulty": 1, "duration_minutes": 5, "icon": "🎯"},
    {"id": 19, "title": "Stand for 1 hour straight", "category": "health", "difficulty": 1, "duration_minutes": 60, "icon": "🧍"},
    {"id": 20, "title": "Floss", "category": "health", "difficulty": 1, "duration_minutes": 2, "icon": "🪥"},

    # Mind (10)
    {"id": 21, "title": "20-min deep work session", "category": "mind", "difficulty": 2, "duration_minutes": 20, "icon": "🧠"},
    {"id": 22, "title": "5-min box breathing", "category": "mind", "difficulty": 1, "duration_minutes": 5, "icon": "🫁"},
    {"id": 23, "title": "Write down 3 priorities", "category": "mind", "difficulty": 1, "duration_minutes": 3, "icon": "📝"},
    {"id": 24, "title": "Read 1 article fully", "category": "mind", "difficulty": 1, "duration_minutes": 15, "icon": "📰"},
    {"id": 25, "title": "10-min journaling", "category": "mind", "difficulty": 1, "duration_minutes": 10, "icon": "✍️"},
    {"id": 26, "title": "Learn 1 new word", "category": "mind", "difficulty": 1, "duration_minutes": 2, "icon": "🔤"},
    {"id": 27, "title": "15-min language practice", "category": "mind", "difficulty": 2, "duration_minutes": 15, "icon": "🗣️"},
    {"id": 28, "title": "10-min drawing/doodling", "category": "mind", "difficulty": 1, "duration_minutes": 10, "icon": "🎨"},
    {"id": 29, "title": "5-min meditation", "category": "mind", "difficulty": 1, "duration_minutes": 5, "icon": "🧘"},
    {"id": 30, "title": "Inbox zero (5-min sweep)", "category": "mind", "difficulty": 2, "duration_minutes": 5, "icon": "📥"},

    # Work (10)
    {"id": 31, "title": "No social media till lunch", "category": "work", "difficulty": 3, "duration_minutes": 0, "icon": "🚫"},
    {"id": 32, "title": "1 hour no meetings", "category": "work", "difficulty": 2, "duration_minutes": 60, "icon": "🎤"},
    {"id": 33, "title": "Reply to 5 emails", "category": "work", "difficulty": 1, "duration_minutes": 10, "icon": "📧"},
    {"id": 34, "title": "Update 1 task in your tracker", "category": "work", "difficulty": 1, "duration_minutes": 2, "icon": "✅"},
    {"id": 35, "title": "Review your calendar tomorrow", "category": "work", "difficulty": 1, "duration_minutes": 5, "icon": "📅"},
    {"id": 36, "title": "1 hour focused on hardest task", "category": "work", "difficulty": 3, "duration_minutes": 60, "icon": "🎯"},
    {"id": 37, "title": "Reach out to 1 person", "category": "work", "difficulty": 1, "duration_minutes": 5, "icon": "🤝"},
    {"id": 38, "title": "Take a real lunch break", "category": "work", "difficulty": 2, "duration_minutes": 30, "icon": "🥗"},
    {"id": 39, "title": "Learn 1 keyboard shortcut", "category": "work", "difficulty": 1, "duration_minutes": 2, "icon": "⌨️"},
    {"id": 40, "title": "End-of-day shutdown ritual", "category": "work", "difficulty": 1, "duration_minutes": 5, "icon": "🔚"},

    # Social (10)
    {"id": 41, "title": "Send 1 thank-you message", "category": "social", "difficulty": 1, "duration_minutes": 2, "icon": "💌"},
    {"id": 42, "title": "Call a friend/family", "category": "social", "difficulty": 2, "duration_minutes": 15, "icon": "📞"},
    {"id": 43, "title": "Compliment a stranger", "category": "social", "difficulty": 2, "duration_minutes": 1, "icon": "😊"},
    {"id": 44, "title": "Share something you made", "category": "social", "difficulty": 2, "duration_minutes": 5, "icon": "🎁"},
    {"id": 45, "title": "Listen to a podcast episode", "category": "social", "difficulty": 1, "duration_minutes": 30, "icon": "🎙️"},
    {"id": 46, "title": "Write a handwritten note", "category": "social", "difficulty": 1, "duration_minutes": 10, "icon": "✏️"},
    {"id": 47, "title": "Active listening 10 min", "category": "social", "difficulty": 2, "duration_minutes": 10, "icon": "👂"},
    {"id": 48, "title": "Plan a hangout", "category": "social", "difficulty": 1, "duration_minutes": 5, "icon": "🎉"},
    {"id": 49, "title": "Surprise a loved one", "category": "social", "difficulty": 2, "duration_minutes": 10, "icon": "❤️"},
    {"id": 50, "title": "End-of-day: 3 things that went well", "category": "social", "difficulty": 1, "duration_minutes": 3, "icon": "🌟"},
]

if __name__ == "__main__":
    # Write to data/habits.json
    out_path = Path(__file__).parent / "habits.json"
    out_path.write_text(json.dumps(HABITS, indent=2))
    print(f"Wrote {len(HABITS)} habits to {out_path}")
