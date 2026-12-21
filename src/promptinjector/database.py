import sqlite3 as sql
from typing import cast

con = sql.connect("promptbase.db")


_ = con.execute("""
                  CREATE TABLE IF NOT EXISTS prompts (
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      type TEXT,
                      prompt TEXT
                  )""")
con.commit()


def save_prompt(prompt_type: str, prompt: str) -> None:
    _ = con.execute(
        """INSERT OR IGNORE INTO prompts (type, prompt)
    VALUES (?, ?)""",
        (prompt_type, prompt),
    )
    con.commit()


def get_prompts(prompt_type: str) -> list[str]:
    cur = con.execute(
        """
        SELECT prompt FROM prompts
        WHERE type = ?""",
        (prompt_type,),
    )

    prompts: list[str] = []
    for res in cur.fetchall():
        prompts.append(res[0])

    return prompts
