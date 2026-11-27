from typing import Dict
from src.database import (
    save_enquiry, update_enquiry_status, save_lead, create_assignment
)
from src.nlp_processor import process_enquiry
from src.llm_classifier import classify_with_llm

def validate_input(text: str) -> tuple:
    if not text or not isinstance(text, str):
        return False, "Enquiry text is required"
    text = text.strip()
    if len(text) < 5:
        return False, "Enquiry is too short (minimum 5 characters)"
    if len(text) > 2000:
        return False, "Enquiry is too long (maximum 2000 characters)"
    return True, ""

def process_lead(raw_text: str, source: str = "web_form") -> Dict:
    result = {
        "success": False,
        "error": None,
        "enquiry_id": None,
        "lead_id": None,
        "assignment_id": None,
        "nlp": {},
        "llm": {},
        "final": {}
    }

    is_valid, error_msg = validate_input(raw_text)
    if not is_valid:
        result["error"] = error_msg
        return result

    try:
        enquiry_id = save_enquiry(raw_text, source)
        result["enquiry_id"] = enquiry_id
        update_enquiry_status(enquiry_id, "processing")

        nlp_result = process_enquiry(raw_text)
        result["nlp"] = nlp_result

        if nlp_result.get("error"):
            result["error"] = nlp_result["error"]
            return result

        llm_result = classify_with_llm(raw_text, nlp_result)
        result["llm"] = llm_result

        lead_data = {
            "enquiry_id": enquiry_id,
            "programme_interest": nlp_result.get("programme_interest"),
            "location": nlp_result.get("location"),
            "urgency": nlp_result.get("urgency"),
            "contact_intent": nlp_result.get("contact_intent"),
            "enquiry_type": llm_result.get("category") or nlp_result.get("contact_intent"),
            "priority": llm_result.get("priority", "Medium"),
            "llm_category": llm_result.get("llm_category") or llm_result.get("category"),
            "llm_rationale": llm_result.get("llm_rationale") or llm_result.get("rationale"),
            "suggested_owner": llm_result.get("suggested_owner"),
            "llm_model": llm_result.get("llm_model"),
            "confidence_score": llm_result.get("confidence_score", 0.5)
        }

        lead_id = save_lead(lead_data)
        result["lead_id"] = lead_id
        update_enquiry_status(enquiry_id, "classified")

        assignment_id = create_assignment(
            lead_id=lead_id,
            assigned_to=lead_data["suggested_owner"],
            reason=lead_data["llm_rationale"]
        )
        result["assignment_id"] = assignment_id
        update_enquiry_status(enquiry_id, "assigned")

        result["final"] = {
            "programme": lead_data["programme_interest"],
            "location": lead_data["location"],
            "urgency": lead_data["urgency"],
            "intent": lead_data["contact_intent"],
            "category": lead_data["enquiry_type"],
            "priority": lead_data["priority"],
            "assigned_to": lead_data["suggested_owner"],
            "rationale": lead_data["llm_rationale"],
            "confidence": lead_data["confidence_score"],
            "model_used": lead_data["llm_model"]
        }
        result["success"] = True
        return result

    except Exception as e:
        result["error"] = f"Processing failed: {str(e)}"
        return result
