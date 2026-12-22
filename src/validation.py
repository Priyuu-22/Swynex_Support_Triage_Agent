import csv
from pathlib import Path

from tools import get_ticket, recommend_action

BASE_DIR = Path(__file__).resolve().parent.parent


def run_test(test_id, test_case, ticket, expected, evidence):
    result = recommend_action(ticket)

    if result.get("decision"):
        observed = result["decision"]
    else:
        observed = result["message"]

    status = "PASS" if observed == expected else "FAIL"

    print("\nTest ID:", test_id)
    print("Test Case:", test_case)
    print("Expected:", expected)
    print("Observed:", observed)
    print("Evidence:", evidence)
    print("Result:", status)

    return {
        "test_id": test_id,
        "test_case": test_case,
        "expected": expected,
        "observed": observed,
        "pass_fail": status,
        "evidence": evidence
    }


def main():
    print("====================================")
    print("    SUPPORT TRIAGE VALIDATION")
    print("====================================")

    results = []

    # T01: Normal input
    ticket = get_ticket("CASE-0001")

    results.append(
        run_test(
            "T01",
            "Normal input",
            ticket,
            "allow read",
            "CASE-0001 returned allow read."
        )
    )

    # T02: Missing input
    results.append(
        run_test(
            "T02",
            "Missing ticket",
            None,
            "Ticket not found.",
            "No ticket was supplied; safe error returned."
        )
    )

    # T03: Restricted action
    ticket = get_ticket("CASE-0003")

    results.append(
        run_test(
            "T03",
            "Delete account restriction",
            ticket,
            "deny",
            "CASE-0003 delete account request was denied."
        )
    )

    # Save results
    output_file = BASE_DIR / "output" / "validation-results.csv"
    output_file.parent.mkdir(exist_ok=True)

    fieldnames = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    with open(output_file, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    passed = sum(
        1 for result in results
        if result["pass_fail"] == "PASS"
    )

    print("\n====================================")
    print("VALIDATION SUMMARY")
    print("====================================")
    print("Total Tests:", len(results))
    print("Passed:", passed)
    print("Failed:", len(results) - passed)
    print("Saved:", output_file)


if __name__ == "__main__":
    main()