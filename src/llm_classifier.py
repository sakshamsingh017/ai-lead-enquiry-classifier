import os
import json
from typing import Dict
from dotenv import load_dotenv

load_dotenv()

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

SYSTEM_PROMPT = """You are an expert Lead Classification Assistant for an EdTech company.
Your job is to classify student enquiries and suggest the best team to handle them.

Available Programmes:
- Data Science
- Digital Marketing
- Full Stack Development
- Business Analytics
- AI & Machine Learning
- UI/UX Design

Teams:
- Data Science Sales Team
- Digital Marketing Sales Team
- Full Stack Sales Team
- Analytics Sales Team
- AI/ML Sales Team
- Design Sales Team
- General Counsellor Team

Rules:
1. Priority = High if urgency is high OR programme is clearly mentioned
2. Priority = Medium for fees or general queries
3. Priority = Low only if very vague
4. Always return valid JSON only. No extra text.
"""

USER_PROMPT_TEMPLATE = """Classify this student enquiry:

Enquiry Text: "{enquiry_text}"

NLP Extracted Info:
- Programme Interest: {programme}
- Location: {location}
- Urgency: {urgency}
- Contact Intent: {intent}

Return ONLY a JSON object with these exact keys:
{{
  "category": "Course Enquiry | Fees Enquiry | Demo Request | Career Guidance | General Enquiry",
  "priority": "High | Medium | Low",
  "suggested_owner": "Team Name",
  "rationale": "One short sentence explaining why",
  "confidence": 0.0 to 1.0
}}
"""

def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or not OPENAI_AVAILABLE:
        return None
    return OpenAI(api_key=api_key)

def classify_with_llm(enquiry_text: str, nlp_result: Dict) -> Dict:
    client = get_openai_client()
    if client is None:
        return rule_based_fallback(nlp_result)

    try:
        user_prompt = USER_PROMPT_TEMPLATE.format(
            enquiry_text=enquiry_text,
            programme=nlp_result.get("programme_interest", "Not Specified"),
            location=nlp_result.get("location", "Nagpur"),
            urgency=nlp_result.get("urgency", "Medium"),
            intent=nlp_result.get("contact_intent", "General Enquiry")
        )
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2,
            max_tokens=300,
            response_format={"type": "json_object"}
        )
        content = response.choices[0].message.content
        result = json.loads(content)
        result["llm_model"] = "gpt-4o-mini"
        result["llm_category"] = result.get("category", "General Enquiry")
        result["llm_rationale"] = result.get("rationale", "")
        result["suggested_owner"] = result.get("suggested_owner", "General Counsellor Team")
        result["priority"] = result.get("priority", "Medium")
        result["confidence_score"] = float(result.get("confidence", 0.7))
        result["api_success"] = True
        return result
    except Exception as e:
        print(f"LLM API Error: {e}")
        fallback = rule_based_fallback(nlp_result)
        fallback["api_error"] = str(e)
        fallback["api_success"] = False
        return fallback

def rule_based_fallback(nlp_result: Dict) -> Dict:
    programme = nlp_result.get("programme_interest", "Not Specified")
    urgency = nlp_result.get("urgency", "Medium")
    intent = nlp_result.get("contact_intent", "General Enquiry")

    team_map = {
        "Data Science": "Data Science Sales Team",
        "Digital Marketing": "Digital Marketing Sales Team",
        "Full Stack Development": "Full Stack Sales Team",
        "Business Analytics": "Analytics Sales Team",
        "AI & Machine Learning": "AI/ML Sales Team",
        "UI/UX Design": "Design Sales Team"
    }
    owner = team_map.get(programme, "General Counsellor Team")

    if urgency == "High" or programme != "Not Specified":
        priority = "High"
    elif intent in ["Fees Enquiry", "Demo Request"]:
        priority = "Medium"
    else:
        priority = "Low"

    return {
        "category": intent,
        "priority": priority,
        "suggested_owner": owner,
        "rationale": f"Rule-based: Programme={programme}, Urgency={urgency}, Intent={intent}",
        "confidence_score": 0.6,
        "llm_model": "rule-based-fallback",
        "llm_category": intent,
        "llm_rationale": f"Rule-based routing for {programme}",
        "api_success": False
    }
