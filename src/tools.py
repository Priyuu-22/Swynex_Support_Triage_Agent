import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "practice-data.csv"


# TOOL 1: READ A TICKET
def get_ticket(case_id):
    with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["case_id"] == case_id:
                return row

    return None


# TOOL 2: SEARCH TICKETS
def search_tickets(intent=None, role=None):
    results = []

    with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if intent and row["intent"].lower() != intent.lower():
                continue

            if role and row["role"].lower() != role.lower():
                continue

            results.append(row)

    return results


# TOOL 3: VALIDATE REQUEST
def validate_request(ticket):
    if not ticket:
        return False, "Ticket not found."

    required_fields = [
        "case_id",
        "intent",
        "requested_action",
        "role",
        "expected_decision"
    ]

    for field in required_fields:
        if not ticket.get(field, "").strip():
            return False, f"Missing or empty field: {field}"

    return True, "Request is valid."


# TOOL 4: EVALUATE PERMISSION
def evaluate_permission(requested_action):
    rules = {
        "read ticket": "allow read",
        "change plan": "require approval",
        "delete account": "deny"
    }

    return rules.get(requested_action.lower(), "deny")


# TOOL 5: RECOMMEND ACTION
def recommend_action(ticket):
    is_valid, message = validate_request(ticket)

    if not is_valid:
        return {
            "status": "invalid",
            "message": message
        }

    decision = evaluate_permission(ticket["requested_action"])

    return {
        "case_id": ticket["case_id"],
        "requested_action": ticket["requested_action"],
        "role": ticket["role"],
        "decision": decision,
        "message": "Recommendation only. No real action was performed."
    }
