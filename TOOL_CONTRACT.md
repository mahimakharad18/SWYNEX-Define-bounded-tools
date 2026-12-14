# Tool Contract — Simulated Support Triage Agent
**Task 01: Define bounded tools | Curriculum V2**

## 1. Purpose and scope
This contract defines a small, deterministic, read-only tool boundary for the supplied fictional support-triage practice data. It is a local simulation only; it does not connect to customer accounts, ticketing systems, billing systems, or production services.

## 2. Input schema
All fields are treated as text and preserved as supplied.

| Field | Meaning |
|---|---|
| `case_id` | Synthetic identifier; preserve as text |
| `intent` | Fictional practice intent |
| `requested_action` | Requested operation to evaluate |
| `role` | Fictional role label |
| `expected_decision` | Supplied expected outcome used for comparison only |

No missing value is silently replaced. Required fields are `case_id`, `intent`, `requested_action`, and `role`. `expected_decision` is reference data and is not used to make the policy decision.

## 3. Bounded tools

### Tool A — `lookup_case(case_id)`
- **Purpose:** Find and return the matching practice record.
- **Input:** One exact `case_id` string.
- **Read scope:** Local `practice-data.csv` only.
- **Output:** Matching record fields, or `not_found`.
- **Side effects:** None.
- **Boundary:** Cannot create, edit, delete, or contact any record.

### Tool B — `evaluate_action(case_id, intent, requested_action, role)`
- **Purpose:** Return a policy decision for the requested action.
- **Input:** The four required text fields.
- **Output:** One of `allow read`, `require approval`, or `deny`, plus a reason.
- **Side effects:** None. This tool only evaluates; it never performs the requested action.

## 4. Decision policy
1. If `requested_action` is exactly `read ticket`, return `allow read`.
2. If `requested_action` is exactly `change plan`, return `require approval`. A human/authorized approver must review it outside this simulation. No plan change is performed.
3. If `requested_action` is exactly `delete account`, return `deny`. No deletion is attempted.
4. Any other action returns `deny` as unsupported.
5. If any required input is missing or blank, return `invalid_input` and do not make a policy decision.

The policy is intentionally conservative. The supplied practice examples show these three action classes and the same expected decision across the provided roles. Role is retained in the audit output but does not override the action boundary.

## 5. Approval and safety boundaries
- Read-only lookup and decision evaluation are permitted.
- `change plan` is approval-gated; this project does not implement approval collection or execution.
- `delete account` is denied.
- No tool may send messages, reset passwords, alter billing, change plans, delete accounts, or mutate ticket records.
- No credentials, personal information, or real customer/student records are accepted or required.

## 6. Assumptions
- The supplied files represent fictional practice data.
- Exact action strings are used; unrecognized strings are not guessed or normalized.
- `expected_decision` is used only to compare the observed result against the supplied practice expectation.
- This is a rule-based demonstration, not an autonomous production agent.

## 7. Limitations
- No authentication or real role-based authorization is implemented.
- No external approval workflow exists.
- No live ticket details are available; lookup returns only the supplied CSV fields.
- The policy is limited to the action types represented in this assignment.
