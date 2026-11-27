import re
from typing import Dict

PROGRAMMES = [
    "data science", "digital marketing", "full stack", "full stack development",
    "business analytics", "ai", "machine learning", "ai & machine learning",
    "ui/ux", "ui/ux design", "python", "java", "web development"
]

LOCATIONS = [
    "nagpur", "pune", "mumbai", "delhi", "bangalore", "bengaluru", "hyderabad",
    "chennai", "kolkata", "ahmedabad", "jaipur", "noida", "gurgaon",
    "gurugram", "remote", "online", "work from home"
]

URGENCY_KEYWORDS = {
    "high": ["urgent", "asap", "immediately", "right away", "this week", "today", "tomorrow", "quick", "fast"],
    "medium": ["soon", "this month", "next week", "within 15 days"],
    "low": ["later", "sometime", "future", "no rush", "whenever"]
}

INTENT_KEYWORDS = {
    "Course Enquiry": ["join", "enroll", "admission", "course", "program", "programme", "batch", "start"],
    "Fees Enquiry": ["fees", "fee", "cost", "price", "charges", "payment", "installment", "emi"],
    "Demo Request": ["demo", "trial", "free class", "preview", "sample class"],
    "Career Guidance": ["career", "job", "placement", "salary", "roadmap"],
    "Support": ["help", "support", "issue", "problem", "query"]
}

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text

def extract_programme(text: str) -> str:
    text = clean_text(text)
    for prog in PROGRAMMES:
        if prog in text:
            if "data science" in prog: return "Data Science"
            if "digital marketing" in prog: return "Digital Marketing"
            if "full stack" in prog: return "Full Stack Development"
            if "business analytics" in prog: return "Business Analytics"
            if "ai" in prog or "machine learning" in prog: return "AI & Machine Learning"
            if "ui/ux" in prog: return "UI/UX Design"
            return prog.title()
    return "Not Specified"

def extract_location(text: str) -> str:
    text = clean_text(text)
    for loc in LOCATIONS:
        if loc in text:
            return loc.title()
    return "Nagpur"   # default location

def extract_urgency(text: str) -> str:
    text = clean_text(text)
    for level, keywords in URGENCY_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                return level.title()
    return "Medium"

def extract_intent(text: str) -> str:
    text = clean_text(text)
    scores = {}
    for intent, keywords in INTENT_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in text)
        if score > 0:
            scores[intent] = score
    if scores:
        return max(scores, key=scores.get)
    return "General Enquiry"

def process_enquiry(raw_text: str) -> Dict:
    if not raw_text or not raw_text.strip():
        return {
            "programme_interest": "Not Specified",
            "location": "Nagpur",
            "urgency": "Medium",
            "contact_intent": "General Enquiry",
            "cleaned_text": "",
            "error": "Empty input"
        }
    cleaned = clean_text(raw_text)
    return {
        "programme_interest": extract_programme(raw_text),
        "location": extract_location(raw_text),
        "urgency": extract_urgency(raw_text),
        "contact_intent": extract_intent(raw_text),
        "cleaned_text": cleaned,
        "error": None
    }
