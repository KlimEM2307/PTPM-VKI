import sqlite3
from typing import Optional, List, Dict, Any

class DatabaseRepository:
    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self._init_db()

    def _init_db(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                message TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def add(self, comment_id: int, username: str, message: str) -> bool:
        if not isinstance(comment_id, int):
            raise TypeError("ID должен быть целым числом")
        if not isinstance(username, str) or not isinstance(message, str):
            raise TypeError("Имя и сообщение должны быть строками")
        if len(username) > 256:
            raise ValueError("Имя слишком длинное")
        if len(message) > 8096:
            raise ValueError("Сообщение слишком длинное")

        try:
            self.conn.execute(
                "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
                (comment_id, username, message)
            )
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            raise ValueError(f"Комментарий с ID {comment_id} уже существует")

    def get_by_id(self, comment_id: int) -> Optional[Dict[str, Any]]:
        row = self.conn.execute(
            "SELECT id, name, message FROM comments WHERE id = ?", (comment_id,)
        ).fetchone()
        return {"id": row[0], "name": row[1], "message": row[2]} if row else None

    def get_by_name(self, username: str) -> List[Dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, name, message FROM comments WHERE name = ?", (username,)
        ).fetchall()
        return [{"id": r[0], "name": r[1], "message": r[2]} for r in rows]

    def update(self, comment_id: int, new_message: str) -> bool:
        if not isinstance(new_message, str):
            raise TypeError("Сообщение должно быть строкой")
        if len(new_message) > 8096:
            raise ValueError("Сообщение слишком длинное")

        cursor = self.conn.execute(
            "UPDATE comments SET message = ? WHERE id = ?",
            (new_message, comment_id)
        )
        self.conn.commit()
        return cursor.rowcount > 0

    def delete(self, comment_id: int) -> bool:
        cursor = self.conn.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
        self.conn.commit()
        return cursor.rowcount > 0