"""Validate the input and build a CSV extract and an offline dashboard."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3

import pandas as pd

ROOT = Path(__file__).resolve().parent


def analyze(db):
    """Run the SQL and check the snapshot before replacing any output."""
    source = pd.read_csv(ROOT / 'input.csv')
    assert source.condition.is_unique and source.returns.between(0, source.admissions).all()
    assert source.admissions.sum() == 8474199
    source.to_sql('source', db, index=False)
    results = pd.read_sql_query((ROOT / 'analysis.sql').read_text(encoding='utf-8'), db)
    assert results.returns.sum() == 1661654 and results.pooled_pct.iloc[0] == 19.61
    return results


def main():
    with closing(sqlite3.connect(":memory:")) as db:
        results = analyze(db)

    meta = json.loads((ROOT / "report.json").read_text(encoding="utf-8"))
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    payload = results.to_json(orient="records", double_precision=14)
    page = template.replace("/*META*/", json.dumps(meta)).replace("/*ROWS*/", payload)
    results.to_csv(ROOT / "results.csv", index=False)
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print("Checks passed:", meta["title"])


if __name__ == "__main__":
    main()
