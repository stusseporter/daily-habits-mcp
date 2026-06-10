"""
Daily Habits MCP — Streak Graph SVG Generator
The killer feature: GitHub-style 7×30 grid that fills with green for completed days.
"""
from datetime import date, timedelta
from typing import List, Set


def render_streak_svg(
    completed_dates: Set[date],
    today: date = None,
    cell_size: int = 12,
    gap: int = 2,
    completed_color: str = "#39d353",
    empty_color: str = "#ebedf0",
    today_color: str = "#39d353",
    today_ring: str = "#1f883d",
) -> str:
    """
    Render a 7×30 GitHub-style streak graph.

    Args:
        completed_dates: Set of dates the user completed a habit
        today: Reference date (default: today)
        cell_size: Pixel size of each cell
        gap: Pixel gap between cells
    """
    if today is None:
        today = date.today()

    # Build 30 days back from today (inclusive)
    start = today - timedelta(days=29)

    cells = []
    for col in range(30):
        for row in range(7):
            day = start + timedelta(days=col)
            # Row 0 = Sunday at top, but for visual simplicity, render top-down by day-of-week
            weekday = day.weekday()  # 0=Mon, 6=Sun
            row_idx = (weekday + 1) % 7  # shift so 0=Sun

            x = col * (cell_size + gap)
            y = row_idx * (cell_size + gap)

            is_completed = day in completed_dates
            is_today = day == today
            is_future = day > today

            if is_future:
                color = "transparent"
                cells.append(
                    f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" '
                    f'fill="none" stroke="#e1e4e8" stroke-width="0.5" rx="2"/>'
                )
            elif is_completed:
                cells.append(
                    f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" '
                    f'fill="{completed_color}" rx="2"/>'
                )
            else:
                cells.append(
                    f'<rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" '
                    f'fill="{empty_color}" rx="2"/>'
                )

            # Today ring
            if is_today and not is_completed:
                cells.append(
                    f'<rect x="{x-1}" y="{y-1}" width="{cell_size+2}" height="{cell_size+2}" '
                    f'fill="none" stroke="{today_ring}" stroke-width="1.5" rx="3"/>'
                )

    # 30 cols * (12+2) = 420, 7 rows * (12+2) = 98
    width = 30 * (cell_size + gap)
    height = 7 * (cell_size + gap)

    return f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">{"".join(cells)}</svg>'


def calculate_current_streak(completed_dates: Set[date], today: date = None) -> int:
    """Calculate current consecutive streak ending today (or yesterday)."""
    if today is None:
        today = date.today()
    streak = 0
    cursor = today
    # Allow today to be empty, start from yesterday
    if today not in completed_dates:
        cursor = today - timedelta(days=1)
    while cursor in completed_dates:
        streak += 1
        cursor = cursor - timedelta(days=1)
    return streak


def calculate_longest_streak(completed_dates: Set[date]) -> int:
    """Calculate the longest streak in history."""
    if not completed_dates:
        return 0
    sorted_dates = sorted(completed_dates)
    longest = 1
    current = 1
    for i in range(1, len(sorted_dates)):
        if (sorted_dates[i] - sorted_dates[i-1]).days == 1:
            current += 1
            longest = max(longest, current)
        else:
            current = 1
    return longest


# CLI test
if __name__ == "__main__":
    today = date.today()
    # Mock: completed last 14 days
    completed = {today - timedelta(days=i) for i in range(14)}

    svg = render_streak_svg(completed, today)
    print(f"SVG length: {len(svg)} chars")
    print(f"Current streak: {calculate_current_streak(completed, today)}")
    print(f"Longest streak: {calculate_longest_streak(completed)}")
    print()
    print("First 200 chars of SVG:")
    print(svg[:200])
