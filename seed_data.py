
"""
Seed script - Insert 20 fictional demo leads
Run once locally: python seed_data.py

NOTE:
This script inserts demo records into the database configured by src.database.
Running it again will insert another batch of 20 leads.
"""

import sys
import os
import random

sys.path.insert(0, os.path.dirname(__file__))

from src.database import (
    init_database,
    save_enquiry,
    save_lead,
    create_assignment,
    update_enquiry_status,
)

samples = [
    {
        "text": "I want to join Data Science course in Nagpur. Batch kab start ho raha hai?",
        "programme": "Data Science", "location": "Nagpur", "urgency": "Medium",
        "intent": "Course Enquiry", "priority": "High",
        "owner": "Data Science Sales Team",
        "rationale": "Clear programme interest with Nagpur location"
    },
    {
        "text": "Digital Marketing fees kitni hai Nagpur center ke liye? Demo class available hai kya?",
        "programme": "Digital Marketing", "location": "Nagpur", "urgency": "Medium",
        "intent": "Fees Enquiry", "priority": "Medium",
        "owner": "Digital Marketing Sales Team",
        "rationale": "Fees and demo enquiry for Digital Marketing"
    },
    {
        "text": "Urgent: Full Stack Development admission chahiye is week in Nagpur.",
        "programme": "Full Stack Development", "location": "Nagpur", "urgency": "High",
        "intent": "Course Enquiry", "priority": "High",
        "owner": "Full Stack Sales Team",
        "rationale": "High urgency Full Stack enquiry from Nagpur"
    },
    {
        "text": "I am from Nagpur and interested in AI and Machine Learning programme. Career guidance chahiye.",
        "programme": "AI & Machine Learning", "location": "Nagpur", "urgency": "Medium",
        "intent": "Career Guidance", "priority": "High",
        "owner": "AI/ML Sales Team",
        "rationale": "AI/ML interest with career guidance request"
    },
    {
        "text": "Business Analytics course ke baare mein jaanna hai. Placement support milta hai kya Nagpur mein?",
        "programme": "Business Analytics", "location": "Nagpur", "urgency": "Medium",
        "intent": "Course Enquiry", "priority": "Medium",
        "owner": "Analytics Sales Team",
        "rationale": "Business Analytics enquiry with placement question"
    },
    {
        "text": "UI/UX Design course fees and duration batao please. Nagpur center.",
        "programme": "UI/UX Design", "location": "Nagpur", "urgency": "Medium",
        "intent": "Fees Enquiry", "priority": "Medium",
        "owner": "Design Sales Team",
        "rationale": "UI/UX fees enquiry for Nagpur"
    },
    {
        "text": "Data Science online batch available hai kya? Nagpur se remote join karna hai.",
        "programme": "Data Science", "location": "Nagpur", "urgency": "Medium",
        "intent": "Course Enquiry", "priority": "High",
        "owner": "Data Science Sales Team",
        "rationale": "Data Science remote enquiry from Nagpur"
    },
    {
        "text": "Please share the syllabus and fee structure for Full Stack Development in Nagpur.",
        "programme": "Full Stack Development", "location": "Nagpur", "urgency": "Medium",
        "intent": "Fees Enquiry", "priority": "Medium",
        "owner": "Full Stack Sales Team",
        "rationale": "Syllabus and fees request for Full Stack"
    },
    {
        "text": "I want immediate admission in Digital Marketing. Can someone call me today? I am in Nagpur.",
        "programme": "Digital Marketing", "location": "Nagpur", "urgency": "High",
        "intent": "Course Enquiry", "priority": "High",
        "owner": "Digital Marketing Sales Team",
        "rationale": "High urgency Digital Marketing admission request"
    },
    {
        "text": "Nagpur mein AI Machine Learning ka weekend batch hai kya? Job ke saath karna hai.",
        "programme": "AI & Machine Learning", "location": "Nagpur", "urgency": "Medium",
        "intent": "Course Enquiry", "priority": "High",
        "owner": "AI/ML Sales Team",
        "rationale": "Weekend batch enquiry for working professional"
    },
    {
        "text": "Hello, just browsing courses. Maybe later I will join something in Nagpur.",
        "programme": "Not Specified", "location": "Nagpur", "urgency": "Low",
        "intent": "General Enquiry", "priority": "Low",
        "owner": "General Counsellor Team",
        "rationale": "Vague browsing enquiry - low priority"
    },
    {
        "text": "Data Science course ka duration kitna hai aur placement guarantee hai kya?",
        "programme": "Data Science", "location": "Nagpur", "urgency": "Medium",
        "intent": "Course Enquiry", "priority": "High",
        "owner": "Data Science Sales Team",
        "rationale": "Duration and placement related enquiry"
    },
    {
        "text": "I am interested in Python programming course in Mumbai. Please share details.",
        "programme": "Python", "location": "Mumbai", "urgency": "Medium",
        "intent": "Course Enquiry", "priority": "Medium",
        "owner": "Programming Sales Team",
        "rationale": "Python course interest from Mumbai"
    },
    {
        "text": "Need an AI and ML course with practical projects in Pune. Please contact me soon.",
        "programme": "AI & Machine Learning", "location": "Pune", "urgency": "High",
        "intent": "Course Enquiry", "priority": "High",
        "owner": "AI/ML Sales Team",
        "rationale": "High interest in practical AI/ML training"
    },
    {
        "text": "Can I get details about Power BI and data analytics training in Hyderabad?",
        "programme": "Data Analytics", "location": "Hyderabad", "urgency": "Low",
        "intent": "Course Enquiry", "priority": "Medium",
        "owner": "Analytics Sales Team",
        "rationale": "Data Analytics course information request"
    },
    {
        "text": "I want to enroll in UI UX design course next month in Bangalore.",
        "programme": "UI/UX Design", "location": "Bangalore", "urgency": "Medium",
        "intent": "Course Enquiry", "priority": "Medium",
        "owner": "Design Sales Team",
        "rationale": "Future UI/UX enrolment interest"
    },
    {
        "text": "Please call me today regarding Full Stack course admission in Delhi.",
        "programme": "Full Stack Development", "location": "Delhi", "urgency": "High",
        "intent": "Course Enquiry", "priority": "High",
        "owner": "Full Stack Sales Team",
        "rationale": "Immediate follow-up requested"
    },
    {
        "text": "I want to learn Excel and Power BI for my office job in Nashik.",
        "programme": "Data Analytics", "location": "Nashik", "urgency": "Medium",
        "intent": "Career Guidance", "priority": "Medium",
        "owner": "Analytics Sales Team",
        "rationale": "Upskilling enquiry for office work"
    },
    {
        "text": "Is there a weekend Digital Marketing course in Indore? I work full time.",
        "programme": "Digital Marketing", "location": "Indore", "urgency": "Low",
        "intent": "Course Enquiry", "priority": "Medium",
        "owner": "Digital Marketing Sales Team",
        "rationale": "Weekend batch enquiry from working professional"
    },
    {
        "text": "I want to learn Data Science and need fee details and placement assistance in Chennai.",
        "programme": "Data Science", "location": "Chennai", "urgency": "High",
        "intent": "Fees Enquiry", "priority": "High",
        "owner": "Data Science Sales Team",
        "rationale": "Fees and placement support enquiry"
    },
]


def seed():
    print("Initializing database...")
    init_database()

    print(f"Inserting {len(samples)} fictional demo leads...")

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
            "confidence_score": round(random.uniform(0.75, 0.95), 2),
        }

        lead_id = save_lead(lead_data)
        update_enquiry_status(enquiry_id, "classified")
        create_assignment(lead_id, s["owner"], s["rationale"])
        update_enquiry_status(enquiry_id, "assigned")

        print(
            f"[{i}/20] {s['programme']} | "
            f"{s['location']} | {s['priority']}"
        )

    print(f"\nDone! {len(samples)} fictional demo leads inserted.")
    print("Refresh your dashboard to see the demo data.")


if __name__ == "__main__":
    seed()
