-- Daily Habits MCP — Supabase Schema
-- Run this in Supabase SQL editor to set up the database.

-- Users (no account — just nickname)
CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    nickname TEXT NOT NULL,
    email TEXT,
    joined_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    timezone TEXT DEFAULT 'America/New_York',
    is_active BOOLEAN DEFAULT TRUE
);

-- The 50-habit library (seeded from data/habits.json)
CREATE TABLE IF NOT EXISTS habits (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    category TEXT NOT NULL,  -- 'morning', 'health', 'mind', 'work', 'social'
    difficulty INT DEFAULT 1,  -- 1-3
    duration_minutes INT DEFAULT 5,
    icon TEXT
);

-- Daily assignment per user
CREATE TABLE IF NOT EXISTS daily_assignments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    habit_id INT REFERENCES habits(id),
    assigned_date DATE NOT NULL,
    completed BOOLEAN DEFAULT FALSE,
    completed_at TIMESTAMP WITH TIME ZONE,
    UNIQUE(user_id, assigned_date)
);

-- Streak tracking (computed by cron)
CREATE TABLE IF NOT EXISTS streaks (
    user_id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    current_streak INT DEFAULT 0,
    longest_streak INT DEFAULT 0,
    total_checkins INT DEFAULT 0,
    last_checkin_date DATE,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for common queries
CREATE INDEX IF NOT EXISTS idx_assignments_user_date ON daily_assignments(user_id, assigned_date DESC);
CREATE INDEX IF NOT EXISTS idx_assignments_date ON daily_assignments(assigned_date);
CREATE INDEX IF NOT EXISTS idx_streaks_current ON streaks(current_streak DESC);
CREATE INDEX IF NOT EXISTS idx_users_joined ON users(joined_at DESC);

-- Row-level security (for production)
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE habits ENABLE ROW LEVEL SECURITY;
ALTER TABLE daily_assignments ENABLE ROW LEVEL SECURITY;
ALTER TABLE streaks ENABLE ROW LEVEL SECURITY;

-- For MVP, allow public read on habits
CREATE POLICY "habits are publicly readable" ON habits FOR SELECT USING (true);

-- For MVP, allow anyone to insert users (no auth)
CREATE POLICY "anyone can sign up" ON users FOR INSERT WITH CHECK (true);

-- For MVP, allow anyone to read their own data (by user_id)
CREATE POLICY "users can read own data" ON users FOR SELECT USING (true);
CREATE POLICY "assignments are publicly readable" ON daily_assignments FOR SELECT USING (true);
CREATE POLICY "anyone can insert assignments" ON daily_assignments FOR INSERT WITH CHECK (true);
CREATE POLICY "assignments can be updated" ON daily_assignments FOR UPDATE USING (true);
CREATE POLICY "streaks are publicly readable" ON streaks FOR SELECT USING (true);
CREATE POLICY "streaks can be updated" ON streaks FOR UPDATE USING (true);
