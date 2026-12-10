import sqlite3
import pytest
from database.db import init_db, connect

EXPECTED = {"artists","artworks","historical_materials","pigments","binders","brushes",
            "painting_surfaces","techniques","painting_stages","historical_evidence","experiments"}

def test_tables_created(tmp_path):
    names = set(init_db(tmp_path / "t.db"))
    assert EXPECTED <= names

def test_no_records_prefilled(tmp_path):
    p = tmp_path / "t.db"; init_db(p)
    conn = connect(p)
    assert conn.execute("SELECT COUNT(*) FROM artists").fetchone()[0] == 0

def test_sourceless_documented_fact_rejected(tmp_path):
    p = tmp_path / "t.db"; init_db(p)
    conn = connect(p)
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO historical_evidence (subject_table,subject_id,claim,evidence_class)"
                     " VALUES ('artists',1,'x','DOCUMENTED_FACT')")

def test_ai_estimate_allowed_without_source(tmp_path):
    p = tmp_path / "t.db"; init_db(p)
    conn = connect(p)
    conn.execute("INSERT INTO historical_evidence (subject_table,subject_id,claim,evidence_class)"
                 " VALUES ('artists',1,'x','AI_ESTIMATE')")
