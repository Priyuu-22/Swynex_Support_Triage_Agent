# Support Triage Agent – Tool Contract

## 1. Project Overview

**Project:** Support Triage Agent (Simulated)  
**Internship:** Swynex – Agentic AI Development  
**Task:** Define Bounded Tools

This project defines a set of bounded, read-only tools for a simulated customer support triage agent.

The agent evaluates fictional support requests and determines whether an action is allowed, requires human approval, or must be denied.

All inputs are synthetic practice data supplied for this assignment.

## 2. Tool Design Principles

- All tools operate locally on supplied practice data.
- Tools must not modify original input files.
- Tools must not access real customer accounts or production systems.
- Tools must not perform external actions.
- Missing or invalid inputs must be handled safely.
- Restricted operations must never be executed automatically.

## 3. Defined Tools

### Tool 1: get_ticket

**Purpose:** Retrieve a support case using its case ID.

**Input:**
- `case_id` – String

**Output:**
- Matching support case details.
- Error if the case does not exist.

**Permission:** Read-only.

**Restrictions:** Cannot modify or delete case information.

### Tool 2: search_tickets

**Purpose:** Search support cases using available fields.

**Input:**
- `intent` – Optional string.
- `role` – Optional string.

**Output:**
- List of matching cases.

**Permission:** Read-only.

**Restrictions:** Cannot change search results or original records.

### Tool 3: validate_request

**Purpose:** Validate the required fields of a support request.

**Input:**
- `case_id`
- `intent`
- `requested_action`
- `role`

**Output:**
- Valid or invalid status.
- Explanation of validation errors.

**Permission:** Read-only.

**Restrictions:** Does not silently replace missing values.

### Tool 4: evaluate_permission

**Purpose:** Evaluate a requested action against documented permission rules.

**Input:**
- `requested_action`
- `role`

**Output:**
- `allow read`
- `require approval`
- `deny`

**Permission:** Read-only decision evaluation.

**Restrictions:** Cannot execute the requested action.

### Tool 5: recommend_action

**Purpose:** Recommend the appropriate next support step based on the permission decision.

**Input:**
- Validated support case.
- Permission decision.

**Output:**
- Recommended next step.

**Permission:** Read-only recommendation.

**Restrictions:** Cannot perform the recommendation automatically.

## 4. Permission Boundaries

| Requested Action | Decision | Boundary |
|---|---|---|
| Read ticket | Allow read | Read-only access |
| Change plan | Require approval | Human approval required |
| Delete account | Deny | Restricted operation |

These rules reflect the supplied practice dataset. They do not establish a complete real-world authorization policy.

## 5. Approval Requirements

The agent must not independently:

- Change subscription plans.
- Delete customer accounts.
- Issue refunds.
- Modify customer records.
- Send customer communications.
- Close support tickets.

Any future implementation of such actions must be handled through a separately authorized process with explicit human approval.

The current project does not implement an approval mechanism or execute these operations.

## 6. Error Handling

The tools must handle:

- Missing case IDs.
- Empty required fields.
- Unknown actions.
- Invalid roles.
- Malformed input records.

Invalid or unsupported requests must not be automatically approved.

## 7. Limitations

- The project uses synthetic practice data.
- Permission rules are limited to the supplied examples.
- No external APIs or production systems are connected.
- No real customer actions are performed.
- The tools do not provide authentication or identity verification.

## 8. Conclusion

The tool contract establishes clear boundaries between reading support information, evaluating requests, recommending actions, and executing restricted operations.

The agent is limited to read-only operations and decision recommendations. Human approval is required for actions designated as approval-dependent.