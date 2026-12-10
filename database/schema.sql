-- ARTISAN AI schema. Every historical claim must link to a source and carry an evidence class.
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS evidence_class (
    code TEXT PRIMARY KEY,
    label TEXT NOT NULL
);
INSERT OR IGNORE INTO evidence_class (code, label) VALUES
 ('DOCUMENTED_FACT','Documented historical fact'),
 ('SCIENTIFIC_FINDING','Scientific finding'),
 ('EXPERT_INTERPRETATION','Expert interpretation'),
 ('AI_ESTIMATE','AI-generated estimate'),
 ('EXPERIMENTAL_OBSERVATION','Experimental observation');

-- Sources are the provenance layer; evidence rows point to them.
CREATE TABLE IF NOT EXISTS sources (
    id INTEGER PRIMARY KEY,
    citation TEXT NOT NULL,
    source_type TEXT,           -- e.g. book, journal article, museum record, treatise
    url TEXT,
    accessed_on TEXT
);

CREATE TABLE IF NOT EXISTS artists (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    birth_year INTEGER, death_year INTEGER,
    notes TEXT
);

CREATE TABLE IF NOT EXISTS artworks (
    id INTEGER PRIMARY KEY,
    artist_id INTEGER REFERENCES artists(id),
    title TEXT NOT NULL,
    year_created TEXT,
    collection TEXT,
    original_reference_path TEXT,   -- read-only originals; never AI reconstructions
    is_ai_reconstruction INTEGER NOT NULL DEFAULT 0 CHECK (is_ai_reconstruction IN (0,1))
);

CREATE TABLE IF NOT EXISTS pigments (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, composition TEXT, notes TEXT);
CREATE TABLE IF NOT EXISTS binders (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, composition TEXT, notes TEXT);
CREATE TABLE IF NOT EXISTS brushes (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, hair_type TEXT, shape TEXT, notes TEXT);
CREATE TABLE IF NOT EXISTS painting_surfaces (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, support_type TEXT, ground TEXT, notes TEXT);
CREATE TABLE IF NOT EXISTS historical_materials (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, category TEXT, notes TEXT);

CREATE TABLE IF NOT EXISTS techniques (
    id INTEGER PRIMARY KEY,
    artist_id INTEGER REFERENCES artists(id),
    name TEXT NOT NULL,
    description TEXT
);

CREATE TABLE IF NOT EXISTS painting_stages (
    id INTEGER PRIMARY KEY,
    technique_id INTEGER NOT NULL REFERENCES techniques(id) ON DELETE CASCADE,
    stage_order INTEGER NOT NULL,
    description TEXT NOT NULL,
    UNIQUE (technique_id, stage_order)
);

-- Every claim about any subject row lives here, with provenance and classification.
CREATE TABLE IF NOT EXISTS historical_evidence (
    id INTEGER PRIMARY KEY,
    subject_table TEXT NOT NULL,    -- which table the claim is about
    subject_id INTEGER NOT NULL,
    claim TEXT NOT NULL,
    evidence_class TEXT NOT NULL REFERENCES evidence_class(code),
    source_id INTEGER REFERENCES sources(id),
    confidence_note TEXT,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    -- Only AI estimates may lack a source; all other classes require one.
    CHECK (evidence_class = 'AI_ESTIMATE' OR source_id IS NOT NULL)
);

CREATE TABLE IF NOT EXISTS experiments (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    hypothesis TEXT,
    method TEXT,
    result TEXT,
    evidence_class TEXT NOT NULL DEFAULT 'EXPERIMENTAL_OBSERVATION' REFERENCES evidence_class(code),
    related_artwork_id INTEGER REFERENCES artworks(id),
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
