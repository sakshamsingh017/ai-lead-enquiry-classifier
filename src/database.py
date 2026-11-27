import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Dict, Any

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "database", "leads.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_database():
    schema_path = os.path.join(os.path.dirname(__file__), "..", "database", "schema.sql")
    conn = get_connection()
    try:
        with open(schema_path, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        conn.commit()
        print("Database initialized successfully")
    except Exception as e:
        print(f"Database init error: {e}")
        raise
    finally:
        conn.close()

def save_enquiry(raw_text: str, source: str = "web_form") -> int:
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO enquiries (raw_text, source, status) VALUES (?, ?, ?)",
            (raw_text, source, "received")
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()

def update_enquiry_status(enquiry_id: int, status: str):
    conn = get_connection()
    try:
        conn.execute(
            "UPDATE enquiries SET status = ? WHERE enquiry_id = ?",
            (status, enquiry_id)
        )
        conn.commit()
    finally:
        conn.close()

def save_lead(data: Dict[str, Any]) -> int:
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO leads (
                enquiry_id, programme_interest, location, urgency,
                contact_intent, enquiry_type, priority, llm_category,
                llm_rationale, suggested_owner, llm_model, confidence_score, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get("enquiry_id"),
            data.get("programme_interest"),
            data.get("location"),
            data.get("urgency"),
            data.get("contact_intent"),
            data.get("enquiry_type"),
            data.get("priority"),
            data.get("llm_category"),
            data.get("llm_rationale"),
            data.get("suggested_owner"),
            data.get("llm_model"),
            data.get("confidence_score"),
            "new"
        ))
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()

def create_assignment(lead_id: int, assigned_to: str, reason: str = "") -> int:
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO lead_assignments (lead_id, assigned_to, assignment_reason, status)
            VALUES (?, ?, ?, 'pending')
        """, (lead_id, assigned_to, reason))
        conn.commit()
        conn.execute(
            "UPDATE leads SET status = 'assigned', updated_at = ? WHERE lead_id = ?",
            (datetime.now().isoformat(), lead_id)
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()

def get_all_leads(limit: int = 50) -> List[Dict]:
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT l.*, e.raw_text, e.source, e.created_at as enquiry_date
            FROM leads l
            JOIN enquiries e ON l.enquiry_id = e.enquiry_id
            ORDER BY l.created_at DESC
            LIMIT ?
        """, (limit,))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()

def get_stats() -> Dict:
    conn = get_connection()
    try:
        cursor = conn.cursor()
        stats = {}
        cursor.execute("SELECT COUNT(*) FROM enquiries")
        stats["total_enquiries"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM leads")
        stats["total_leads"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM leads WHERE priority = 'High'")
        stats["high_priority"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM leads WHERE status = 'assigned'")
        stats["assigned"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM leads WHERE status = 'new'")
        stats["pending"] = cursor.fetchone()[0]
        return stats
    finally:
        conn.close()
