
import sqlite3
import pytest
from app_model.records import (
    load_csv,
    get_columns,
    get_all_records,
    count_records,
    search_records,
    add_record,
    update_record,
    delete_record,
    Earthquake
)


def create_connection():
    conn = sqlite3.connect(":memory:")
    conn.execute("""
        CREATE TABLE records (
            id TEXT,
            mag REAL,
            place TEXT
        )
    """)
    conn.executemany(
        "INSERT INTO records VALUES (?, ?, ?)",
        [
            ("eq1", 3.5, "India"),
            ("eq2", 4.2, "Japan"),
            ("eq3", 5.1, "India")
        ]
    )
    return conn


def test_load_csv(tmp_path):
    conn = sqlite3.connect(":memory:")
    csv_file = tmp_path / "earthquakes.csv"
    csv_file.write_text(
        "id,mag,place\neq1,3.5,India\neq2,4.2,Japan"
    )

    result = load_csv(conn, csv_file)

    assert result == 2
    assert count_records(conn) == 2
    conn.close()


def test_get_columns():
    conn = create_connection()
    columns = get_columns(conn)

    assert columns == ["id", "mag", "place"]
    conn.close()


def test_get_all_records():
    conn = create_connection()
    records = get_all_records(conn)

    assert len(records) == 3
    assert "row_id" in records.columns
    conn.close()


def test_count_records():
    conn = create_connection()

    assert count_records(conn) == 3
    conn.close()


def test_search_records():
    conn = create_connection()
    results = search_records(conn, "place", "India")

    assert len(results) == 2
    conn.close()


def test_search_invalid_column():
    conn = create_connection()

    with pytest.raises(ValueError):
        search_records(conn, "unknown", "India")

    conn.close()


def test_add_record():
    conn = create_connection()

    add_record(conn, {
        "id": "eq4",
        "mag": 4.8,
        "place": "UAE"
    })

    assert count_records(conn) == 4
    conn.close()


def test_update_record():
    conn = create_connection()
    result = update_record(conn, 1, "place", "UAE")

    assert result == 1
    conn.close()


def test_delete_record():
    conn = create_connection()
    result = delete_record(conn, 1)

    assert result == 1
    assert count_records(conn) == 2
    conn.close()


def test_earthquake_summary():
    earthquake = Earthquake(5.2, "India")

    assert earthquake.get_summary() == "An earthquake of magnitude 5.2 occurred at India."


def test_high_magnitude():
    earthquake = Earthquake(5.2, "India")

    assert earthquake.is_high_magnitude() is True


def test_low_magnitude():
    earthquake = Earthquake(3.5, "Japan")

    assert earthquake.is_high_magnitude() is False
