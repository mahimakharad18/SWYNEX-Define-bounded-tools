# Short Report — Define Bounded Tools

## Objective
Define bounded, read-only tools for a simulated support triage agent and demonstrate approval boundaries.

## Implementation
Two local tools are defined:
- `lookup_case`: exact read-only lookup in the supplied practice CSV.
- `evaluate_action`: deterministic decision evaluation; it never executes the requested action.

## Policy
- `read ticket` → `allow read`
- `change plan` → `require approval` (no plan change is performed)
- `delete account` → `deny`
- Unsupported action → `deny`
- Missing/blank required field → `invalid_input`

## Results
The program processes the 24 supplied practice rows and writes `working-output.csv`. Three validation cases cover a normal request, missing input, and an unsupported action. Their expected and observed outcomes are recorded in `validation-results.csv`.

## Safety and limitations
All inputs are fictional practice data. The implementation is local and read-only, with no production integration, authentication, or approval execution. See `TOOL_CONTRACT.md` for the complete contract.
