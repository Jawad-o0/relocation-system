CREATE TABLE IF NOT EXISTS users (
 id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE,
 password_hash TEXT NOT NULL,
 role TEXT NOT NULL CHECK(role IN ('customer','owner','reviewer'))
);
CREATE TABLE IF NOT EXISTS applications (
 id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES users(id),
 full_name TEXT NOT NULL DEFAULT '', education TEXT NOT NULL DEFAULT '',
 experience_years INTEGER NOT NULL DEFAULT 0 CHECK(experience_years BETWEEN 0 AND 60),
 language_level TEXT NOT NULL DEFAULT '',
 status TEXT NOT NULL DEFAULT 'Draft' CHECK(status IN ('Draft','Submitted','Under review','Released')),
 payment_status TEXT NOT NULL DEFAULT 'Pending' CHECK(payment_status IN ('Pending','Confirmed')),
 payment_reference TEXT, payment_confirmed_by INTEGER REFERENCES users(id), payment_confirmed_at TEXT,
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS documents (
 id INTEGER PRIMARY KEY, application_id INTEGER NOT NULL REFERENCES applications(id),
 original_name TEXT NOT NULL, stored_name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS scoring_rules (
 id INTEGER PRIMARY KEY, destination TEXT NOT NULL UNIQUE, pathway TEXT NOT NULL,
 education_weight INTEGER NOT NULL CHECK(education_weight BETWEEN 0 AND 100),
 experience_weight INTEGER NOT NULL CHECK(experience_weight BETWEEN 0 AND 100),
 language_weight INTEGER NOT NULL CHECK(language_weight BETWEEN 0 AND 100),
 CHECK(education_weight + experience_weight + language_weight = 100)
);
CREATE TABLE IF NOT EXISTS assessments (
 id INTEGER PRIMARY KEY, application_id INTEGER NOT NULL UNIQUE REFERENCES applications(id),
 reviewer_id INTEGER NOT NULL REFERENCES users(id),
 education_rating INTEGER NOT NULL CHECK(education_rating BETWEEN 0 AND 5),
 experience_rating INTEGER NOT NULL CHECK(experience_rating BETWEEN 0 AND 5),
 language_rating INTEGER NOT NULL CHECK(language_rating BETWEEN 0 AND 5),
 validation_notes TEXT NOT NULL, research_notes TEXT NOT NULL,
 rule_snapshot TEXT NOT NULL, recommendations TEXT NOT NULL,
 approved_at TEXT
);
