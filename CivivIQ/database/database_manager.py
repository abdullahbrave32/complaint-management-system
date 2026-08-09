import sqlite3
from datetime import datetime


class DatabaseManager:

    def __init__(self, database_name="civiciq.db"):
        self.database_name = database_name
        self.create_table()

    def get_connection(self):
        return sqlite3.connect(self.database_name)

    def create_table(self):
        connection = self.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint_id TEXT UNIQUE NOT NULL,
                description TEXT NOT NULL,
                category TEXT,
                priority TEXT,
                location TEXT,
                date TEXT,
                status TEXT DEFAULT 'Open',
                assigned_department TEXT,
                ai_summary TEXT,
                ai_confidence REAL,
                created_at TEXT
            )
        """)

        connection.commit()
        connection.close()

    def add_complaint(self, complaint):
        connection = self.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO complaints (
                complaint_id,
                description,
                category,
                priority,
                location,
                date,
                status,
                assigned_department,
                ai_summary,
                ai_confidence,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            complaint["complaint_id"],
            complaint["description"],
            complaint["category"],
            complaint["priority"],
            complaint["location"],
            complaint["date"],
            complaint.get("status", "Open"),
            complaint["assigned_department"],
            complaint["ai_summary"],
            complaint.get("ai_confidence", 0),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        connection.commit()
        connection.close()

    def get_all_complaints(self):
        connection = self.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                complaint_id,
                description,
                category,
                priority,
                location,
                date,
                status,
                assigned_department,
                ai_summary,
                ai_confidence,
                created_at
            FROM complaints
            ORDER BY id DESC
        """)

        rows = cursor.fetchall()
        connection.close()

        complaints = []

        for row in rows:
            complaints.append({
                "complaint_id": row[0],
                "description": row[1],
                "category": row[2],
                "priority": row[3],
                "location": row[4],
                "date": row[5],
                "status": row[6],
                "assigned_department": row[7],
                "ai_summary": row[8],
                "ai_confidence": row[9],
                "created_at": row[10]
            })

        return complaints

    def update_status(self, complaint_id, status):
        connection = self.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE complaints
            SET status = ?
            WHERE complaint_id = ?
        """, (status, complaint_id))

        connection.commit()
        connection.close()

    def delete_complaint(self, complaint_id):
        connection = self.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM complaints
            WHERE complaint_id = ?
        """, (complaint_id,))

        connection.commit()
        connection.close()

    def get_complaint(self, complaint_id):
        connection = self.get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                complaint_id,
                description,
                category,
                priority,
                location,
                date,
                status,
                assigned_department,
                ai_summary,
                ai_confidence,
                created_at
            FROM complaints
            WHERE complaint_id = ?
        """, (complaint_id,))

        row = cursor.fetchone()
        connection.close()

        if row is None:
            return None

        return {
            "complaint_id": row[0],
            "description": row[1],
            "category": row[2],
            "priority": row[3],
            "location": row[4],
            "date": row[5],
            "status": row[6],
            "assigned_department": row[7],
            "ai_summary": row[8],
            "ai_confidence": row[9],
            "created_at": row[10]
        }

