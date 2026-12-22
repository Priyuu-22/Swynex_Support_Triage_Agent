# Assumptions and Design Decisions

## 1. Project Information

**Project:** Support Triage Agent (Simulated)  
**Internship:** Swynex – Agentic AI Development  
**Task:** Define Bounded Tools

## 2. Input Assumptions

1. The supplied practice-data.csv file is the primary input.
2. The dataset contains 24 synthetic support cases.
3. Each record contains five fields:
   - case_id
   - intent
   - requested_action
   - role
   - expected_decision
4. The data-dictionary.csv file defines the meaning of each field.
5. The practice-data.json file represents an additional supplied copy of the practice cases.
6. All case IDs are synthetic identifiers and must remain text.
7. Original input files must remain unchanged.

## 3. Permission Assumptions

Based on the supplied practice data:

| Requested Action | Expected Decision |
|---|---|
| read ticket | allow read |
| change plan | require approval |
| delete account | deny |

These are assignment-specific rules derived from the supplied examples, not universal business policies.

## 4. Role Assumptions

The dataset contains three roles:

- agent
- owner
- requester

The supplied examples show that:
- All three roles can read tickets.
- All three roles require approval for plan changes.
- All three roles are denied account deletion.

No additional role privileges will be assumed.

## 5. Tool Design Decisions

1. All tools will be read-only.
2. The agent can retrieve and search practice records.
3. The agent can validate input fields.
4. The agent can evaluate permission decisions.
5. The agent can recommend the next support action.
6. The agent cannot execute restricted operations.
7. Approval-dependent actions must remain pending for human review.

## 6. Missing Data Handling

- Missing required fields will be reported as validation errors.
- Empty values will not be replaced automatically.
- Invalid case IDs will not be treated as valid records.
- Unknown actions will not be approved.
- Original input values will be preserved.

## 7. Validation Assumptions

Three mandatory scenarios will be tested:

1. Normal valid request.
2. Missing or empty required input.
3. Request violating a documented permission constraint.

Expected results will be compared with actual execution results.

## 8. Limitations

- The dataset contains only 24 fictional records.
- No real customer information is used.
- No production support system is connected.
- No real plan changes, refunds, or account deletions are performed.
- Human approval is documented as a boundary, not implemented as a live approval workflow.
- The project does not authenticate users or verify their identities.

## 9. Reproducibility

The project will use Python 3.11.9 and standard Python libraries.

The reviewer can reproduce the results by running the Python entry point from the project directory.

All inputs, generated outputs, test results, and documentation will be stored separately.