-- Lessons Database Schema
-- For use with PostgreSQL (or easily adaptable to MySQL/SQLite)

-- Enable UUID extension if needed
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Main lessons table
CREATE TABLE IF NOT EXISTS lessons (
    id SERIAL PRIMARY KEY,
    uuid UUID DEFAULT uuid_generate_v4() UNIQUE NOT NULL,

    -- Core content
    theme VARCHAR(255) NOT NULL,
    one_liner TEXT NOT NULL,
    source_type VARCHAR(50) NOT NULL, -- bible, stoic, psychology, fable, etc.
    category VARCHAR(100), -- kindness, honesty, courage, etc.

    -- Target audience
    age_range VARCHAR(20) NOT NULL DEFAULT '8-12', -- e.g., "5-7", "8-12", "10-14"

    -- Optional metadata
    source_reference TEXT, -- e.g., "Matthew 7:12" or "Meditations, Book 4"
    keywords TEXT[], -- array of tags for searchability
    difficulty VARCHAR(20) DEFAULT 'medium', -- easy, medium, hard

    -- Production tracking
    used BOOLEAN DEFAULT FALSE,
    posted_at TIMESTAMP,
    tiktok_post_id VARCHAR(100),
    video_url TEXT,

    -- Script storage (filled after generation)
    generated_script JSONB,
    generated_at TIMESTAMP,

    -- Audit
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    -- Soft delete
    deleted_at TIMESTAMP
);

-- Index for picking next unused lesson
CREATE INDEX idx_lessons_unused ON lessons(used, id) WHERE used = FALSE AND deleted_at IS NULL;

-- Index for category browsing
CREATE INDEX idx_lessons_category ON lessons(category) WHERE deleted_at IS NULL;

-- Index for source type
CREATE INDEX idx_lessons_source ON lessons(source_type) WHERE deleted_at IS NULL;

-- Index for age range
CREATE INDEX idx_lessons_age ON lessons(age_range) WHERE deleted_at IS NULL;

-- View for next lesson selection
CREATE OR REPLACE VIEW next_lesson AS
SELECT
    id,
    uuid,
    theme,
    one_liner,
    source_type,
    category,
    age_range,
    source_reference,
    keywords,
    difficulty
FROM lessons
WHERE used = FALSE
  AND deleted_at IS NULL
ORDER BY id
LIMIT 1;

-- View for production stats
CREATE OR REPLACE VIEW production_stats AS
SELECT
    COUNT(*) FILTER (WHERE used = FALSE) AS remaining,
    COUNT(*) FILTER (WHERE used = TRUE) AS completed,
    COUNT(*) AS total,
    MAX(posted_at) AS last_posted
FROM lessons
WHERE deleted_at IS NULL;

-- Trigger to update updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_lessons_updated_at
    BEFORE UPDATE ON lessons
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();


-- Sample insert function
CREATE OR REPLACE FUNCTION add_lesson(
    p_theme VARCHAR(255),
    p_one_liner TEXT,
    p_source_type VARCHAR(50),
    p_category VARCHAR(100) DEFAULT NULL,
    p_age_range VARCHAR(20) DEFAULT '8-12',
    p_source_reference TEXT DEFAULT NULL,
    p_keywords TEXT[] DEFAULT NULL,
    p_difficulty VARCHAR(20) DEFAULT 'medium'
)
RETURNS UUID AS $$
DECLARE
    v_uuid UUID;
BEGIN
    INSERT INTO lessons (
        theme, one_liner, source_type, category,
        age_range, source_reference, keywords, difficulty
    ) VALUES (
        p_theme, p_one_liner, p_source_type, p_category,
        p_age_range, p_source_reference, p_keywords, p_difficulty
    )
    RETURNING uuid INTO v_uuid;

    RETURN v_uuid;
END;
$$ LANGUAGE plpgsql;


-- Load initial sample data
INSERT INTO lessons (theme, one_liner, source_type, category, age_range, source_reference, keywords, difficulty)
VALUES
    -- Biblical/Religious
    ('Golden Rule', 'A child learns to treat others as they would want to be treated after experiencing both kindness and unkindness.', 'bible', 'kindness', '8-12', 'Matthew 7:12', ARRAY['empathy', 'kindness', 'reciprocity'], 'easy'),
    ('The Good Samaritan', 'A new kid at school is ignored by the popular kids but helped by an unlikely classmate.', 'bible', 'compassion', '8-12', 'Luke 10:25-37', ARRAY['helping', 'strangers', 'compassion'], 'medium'),
    ('Forgiveness', 'A child struggles to forgive their friend who broke a promise, learning that holding onto anger hurts themselves most.', 'bible', 'forgiveness', '10-14', 'Matthew 18:21-22', ARRAY['forgiveness', 'anger', 'friendship'], 'hard'),
    ('The Prodigal Son', 'A kid who ran away to prove they could do things alone learns that family always welcomes you back.', 'bible', 'family', '8-12', 'Luke 15:11-32', ARRAY['family', 'forgiveness', 'pride'], 'medium'),

    -- Stoic Philosophy
    ('What You Can Control', 'A young athlete learns to focus on their effort rather than winning after losing an important game.', 'stoic', 'resilience', '10-14', 'Epictetus, Enchiridion', ARRAY['control', 'effort', 'acceptance'], 'medium'),
    ('The View From Above', 'A child worrying about a small embarrassment gains perspective by imagining how small their problem looks from space.', 'stoic', 'perspective', '8-12', 'Marcus Aurelius, Meditations', ARRAY['perspective', 'worry', 'cosmos'], 'easy'),
    ('Amor Fati', 'A kid whose family has to move learns to embrace the change as an adventure rather than a loss.', 'stoic', 'acceptance', '8-12', 'Nietzsche/Stoics', ARRAY['change', 'acceptance', 'growth'], 'medium'),

    -- Psychology
    ('Bystander Effect', 'A girl being bullied while others watch and do nothing, until one person breaks the silence.', 'psychology', 'courage', '8-12', 'Darley & Latané, 1968', ARRAY['bystander', 'courage', 'speaking up'], 'medium'),
    ('Growth Mindset', 'A child who says "I can''t do math" learns the power of adding the word "yet".', 'psychology', 'learning', '8-12', 'Carol Dweck', ARRAY['growth', 'learning', 'effort'], 'easy'),
    ('Delayed Gratification', 'A kid chooses to save their allowance for something big instead of spending it immediately on candy.', 'psychology', 'patience', '5-7', 'Marshmallow Test', ARRAY['patience', 'saving', 'goals'], 'easy'),
    ('Confirmation Bias', 'A child who thinks no one likes them learns to notice the kindness they were overlooking.', 'psychology', 'perception', '10-14', 'Cognitive Psychology', ARRAY['perception', 'bias', 'friendship'], 'hard'),

    -- Classic Fables
    ('The Tortoise and the Hare', 'A slow but steady kid surprises everyone by finishing a school project better than the "smart" kids who rushed.', 'fable', 'perseverance', '5-7', 'Aesop', ARRAY['slow', 'steady', 'patience'], 'easy'),
    ('The Boy Who Cried Wolf', 'A kid who exaggerates for attention finds that no one believes them when something real happens.', 'fable', 'honesty', '5-7', 'Aesop', ARRAY['honesty', 'trust', 'consequences'], 'easy'),
    ('The Lion and the Mouse', 'A popular kid who helps a younger student is later helped by that same student when they need it most.', 'fable', 'kindness', '5-7', 'Aesop', ARRAY['kindness', 'helping', 'unexpected'], 'easy'),
    ('The Ant and the Grasshopper', 'A kid who plays all summer struggles when school starts, while their prepared friend offers to help.', 'fable', 'preparation', '8-12', 'Aesop', ARRAY['preparation', 'work', 'helping'], 'easy'),

    -- Modern Social Lessons
    ('Digital Kindness', 'A child learns that words online hurt just as much as words spoken face to face.', 'modern', 'kindness', '8-12', NULL, ARRAY['cyberbullying', 'online', 'empathy'], 'medium'),
    ('FOMO and Contentment', 'A kid obsessed with what others have learns to appreciate what they already enjoy.', 'modern', 'gratitude', '10-14', NULL, ARRAY['comparison', 'social media', 'gratitude'], 'medium'),
    ('Saying No to Peer Pressure', 'A child finds the courage to say no when friends pressure them to do something wrong.', 'modern', 'courage', '10-14', NULL, ARRAY['peer pressure', 'courage', 'integrity'], 'hard'),
    ('Including Others', 'A kid notices a classmate always eating alone and decides to invite them to join.', 'modern', 'inclusion', '5-7', NULL, ARRAY['inclusion', 'friendship', 'kindness'], 'easy'),

    -- Environmental/Social Responsibility
    ('Small Actions Matter', 'A child who picks up one piece of trash inspires others to do the same, cleaning up the whole park.', 'environmental', 'responsibility', '5-7', NULL, ARRAY['environment', 'action', 'ripple effect'], 'easy'),
    ('Sharing Resources', 'Kids learn to share limited art supplies fairly during a class project.', 'social', 'fairness', '5-7', NULL, ARRAY['sharing', 'fairness', 'cooperation'], 'easy');

-- Verify insertion
SELECT COUNT(*) AS lessons_loaded FROM lessons;
