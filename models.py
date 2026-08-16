def insert_note(conn, title, content):
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)",
        (title, content)
    )

    conn.commit()
    return cursor.lastrowid


def get_all_notes(conn):
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    rows = cursor.fetchall()

    # convert sqlite3.Row objects into plain dicts so the API
    # returns {"id": ..., "title": ..., "content": ...} instead of raw arrays
    return [dict(row) for row in rows]


def delete_note(conn, note_id):
    cursor = conn.cursor()

    cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))

    conn.commit()
    return cursor.rowcount  # 0 means nothing was deleted (bad id)
