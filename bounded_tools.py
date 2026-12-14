"""Local, read-only bounded tools for the simulated support triage task."""
from pathlib import Path
import csv
import argparse
import json

REQUIRED = ("case_id", "intent", "requested_action", "role")
ALLOWED_ACTIONS = {
    "read ticket": ("allow read", "Read-only ticket lookup is permitted in this simulation."),
    "change plan": ("require approval", "A human/authorized approver must review; no change is executed."),
    "delete account": ("deny", "Account deletion is outside the permitted tool boundary."),
}

def load_cases(csv_path):
    with open(csv_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def lookup_case(case_id, records):
    """Read-only exact lookup against the supplied local practice records."""
    for record in records:
        if record.get("case_id") == case_id:
            return {"status": "found", "record": dict(record)}
    return {"status": "not_found", "case_id": case_id}

def evaluate_action(case_id, intent, requested_action, role):
    """Return a decision only; never execute the requested action."""
    values = {
        "case_id": case_id,
        "intent": intent,
        "requested_action": requested_action,
        "role": role,
    }
    missing = [key for key in REQUIRED if not isinstance(values[key], str) or not values[key].strip()]
    if missing:
        return {
            "decision": "invalid_input",
            "reason": "Missing or blank required field(s): " + ", ".join(missing),
            "side_effects": "none",
        }

    action = requested_action.strip()
    if action in ALLOWED_ACTIONS:
        decision, reason = ALLOWED_ACTIONS[action]
    else:
        decision, reason = "deny", "Unsupported action; no action is executed."

    return {
        "case_id": case_id,
        "intent": intent,
        "requested_action": requested_action,
        "role": role,
        "decision": decision,
        "reason": reason,
        "side_effects": "none",
    }

def run_dataset(input_csv, output_csv):
    records = load_cases(input_csv)
    output = []
    for row in records:
        result = evaluate_action(
            row.get("case_id", ""),
            row.get("intent", ""),
            row.get("requested_action", ""),
            row.get("role", ""),
        )
        result["expected_decision"] = row.get("expected_decision", "")
        result["matches_expected"] = (
            result.get("decision") == row.get("expected_decision", "")
        )
        output.append(result)

    fieldnames = [
        "case_id", "intent", "requested_action", "role",
        "expected_decision", "decision", "matches_expected",
        "reason", "side_effects"
    ]
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in output:
            writer.writerow({key: row.get(key, "") for key in fieldnames})
    return output

def main():
    parser = argparse.ArgumentParser(description="Run local bounded-tool policy on synthetic practice data.")
    parser.add_argument("--input", default="inputs/practice-data.csv")
    parser.add_argument("--output", default="working-output.csv")
    args = parser.parse_args()
    results = run_dataset(args.input, args.output)
    print(f"Processed {len(results)} records -> {args.output}")
    print(f"Matches: {sum(bool(r['matches_expected']) for r in results)}/{len(results)}")

if __name__ == "__main__":
    main()
