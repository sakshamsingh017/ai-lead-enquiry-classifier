"""
Seed script - Insert 12 sample leads with Nagpur location
Run once:  python seed_data.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from src.database import init_database, save_enquiry, save_lead, create_assignment, update_enquiry_status
import random

samples = [
    {"text": "I want to join Data Science course in Nagpur. Batch kab start ho raha hai?", "programme": "Data Science", "location": "Nagpur", "urgency": "Medium", "intent": "Course Enquiry", "priority": "High", "owner": "Data Science Sales Team", "rationale": "Clear programme interest with Nagpur location"},
    {"text": "Digital Marketing fees kitni hai Nagpur center ke liye? Demo class available hai kya?", "programme": "Digital Marketing", "location": "Nagpur", "urgency": "Medium", "intent": "Fees Enquiry", "priority": "Medium", "owner": "Digital Marketing Sales Team", "rationale": "Fees and demo enquiry for Digital Marketing"},
    {"text": "Urgent: Full Stack Development admission chahiye is week in Nagpur.", "programme": "Full Stack Development", "location": "Nagpur", "urgency": "High", "intent": "Course Enquiry", "priority": "High", "owner": "Full Stack Sales Team", "rationale": "High urgency Full Stack enquiry from Nagpur"},
    {"text": "I am from Nagpur and interested in AI and Machine Learning programme. Career guidance chahiye.", "programme": "AI & Machine Learning", "location": "Nagpur", "urgency": "Medium", "intent": "Career Guidance", "priority": "High", "owner": "AI/ML Sales Team", "rationale": "AI/ML interest with career guidance request"},
    {"text": "Business Analytics course ke baare mein jaanna hai. Placement support milta hai kya Nagpur mein?", "programme": "Business Analytics", "location": "Nagpur", "urgency": "Medium", "intent": "Course Enquiry", "priority": "Medium", "owner": "Analytics Sales Team", "rationale": "Business Analytics enquiry with placement question"},
    {"text": "UI/UX Design course fees and duration batao please. Nagpur center.", "programme": "UI/UX Design", "location": "Nagpur", "urgency": "Medium", "intent": "Fees Enquiry", "priority": "Medium", "owner": "Design Sales Team", "rationale": "UI/UX fees enquiry for Nagpur"},
    {"text": "Data Science online batch available hai kya? Nagpur se remote join karna hai.", "programme": "Data Science", "location": "Nagpur", "urgency": "Medium", "intent": "Course Enquiry", "priority": "High", "owner": "Data Science Sales Team", "rationale": "Data Science remote enquiry from Nagpur"},
    {"text": "Please share the syllabus and fee structure for Full Stack Development in Nagpur.", "programme": "Full Stack Development", "location": "Nagpur", "urgency": "Medium", "intent": "Fees Enquiry", "priority": "Medium", "owner": "Full Stack Sales Team", "rationale": "Syllabus and fees request for Full Stack"},
    {"text": "I want immediate admission in Digital Marketing. Can someone call me today? I am in Nagpur.", "programme": "Digital Marketing", "location": "Nagpur", "urgency": "High", "intent": "Course Enquiry", "priority": "High", "owner": "Digital Marketing Sales Team", "rationale": "High urgency Digital Marketing admission request"},
    {"text": "Nagpur mein AI Machine Learning ka weekend batch hai kya? Job ke saath karna hai.", "programme": "AI & Machine Learning", "location": "Nagpur", "urgency": "Medium", "intent": "Course Enquiry", "priority": "High", "owner": "AI/ML Sales Team", "rationale": "Weekend batch enquiry for working professional"},
    {"text": "Hello, just browsing courses. Maybe later I will join something in Nagpur.", "programme": "Not Specified", "location": "Nagpur", "urgency": "Low", "intent": "General Enquiry", "priority": "Low", "owner": "General Counsellor Team", "rationale": "Vague browsing enquiry - low priority"},
    {"text": "Data Science course ka duration kitna hai aur placement guarantee hai kya?", "programme": "Data Science", "location": "Nagpur", "urgency": "Medium", "intent": "Course Enquiry", "priority": "High", "owner": "Data Science Sales Team", "rationale": "Duration and placement related enquiry"}
]

def seed():
    print("Initializing database...")
    init_database()
    print(f"Inserting {len(samples)} sample leads with Nagpur...")
    for i, s in enumerate(samples, 1):
        enquiry_id = save_enquiry(s["text"], source="seed_script")
        update_enquiry_status(enquiry_id, "processing")
        lead_data = {
            "enquiry_id": enquiry_id,
            "programme_interest": s["programme"],
            "location": s["location"],
            "urgency": s["urgency"],
            "contact_intent": s["intent"],
            "enquiry_type": s["intent"],
            "priority": s["priority"],
            "llm_category": s["intent"],
            "llm_rationale": s["rationale"],
            "suggested_owner": s["owner"],
            "llm_model": "seed-data",
            "confidence_score": round(random.uniform(0.75, 0.95), 2)
        }
        lead_id = save_lead(lead_data)
        update_enquiry_status(enquiry_id, "classified")
        create_assignment(lead_id, s["owner"], s["rationale"])
        update_enquiry_status(enquiry_id, "assigned")
        print(f"  [{i}] {s['programme']} | {s['location']} | {s['priority']}")
    print("\nDone! 12 sample leads inserted.")
    print("Ab streamlit run app.py karke refresh karo.")

if __name__ == "__main__":
    seed()
