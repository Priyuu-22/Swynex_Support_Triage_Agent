# Swynex Support Triage Agent

## Project Overview

The Swynex Support Triage Agent is a beginner-friendly, rule-based support triage application developed as part of the Agentic AI Development Internship task.

The application uses synthetic customer support data to identify requests, validate ticket information, evaluate permission rules, and provide safe action recommendations.

All operations are performed locally using Python. No real customer accounts or external systems are accessed.

## Objectives

- Build reusable support triage tools.
- Read and search support tickets.
- Validate required input fields.
- Evaluate permission boundaries.
- Recommend safe actions.
- Test the application using validation cases.

## Technologies Used

- Python 3.11.9
- Visual Studio Code
- CSV
- JSON
- Python Standard Library

## Project Structure

```text
Swynex_Support_Triage_Agent/
│
├── data/
│   ├── practice-data.csv
│   ├── practice-data.json
│   └── data-dictionary.csv
│
├── src/
│   ├── main.py
│   ├── tools.py
│   ├── validation.py
│   └── check_data.py
│
├── output/
│   └── validation-results.csv
│
├── documentation/
│   ├── tool_contract.md
│   ├── assumptions.md
│   └── validation_report.md
│
└── README.md
```

## Tools Implemented

### 1. get_ticket()
Retrieves a support ticket using its case ID.

### 2. search_tickets()
Searches tickets using intent and role.

### 3. validate_request()
Checks whether all required ticket fields are present.

### 4. evaluate_permission()
Evaluates the requested action using predefined permission rules.

### 5. recommend_action()
Provides a safe recommendation based on the ticket information.

## Permission Rules

| Requested Action | Decision |
|---|---|
| Read ticket | Allow read |
| Change plan | Require approval |
| Delete account | Deny |

Approval-required actions are only flagged for human review. The application does not execute them.

## Installation and Setup

1. Install Python 3.11 or later.
2. Install Visual Studio Code.
3. Open the project folder in VS Code.
4. Open the integrated terminal.
5. Run the following commands.

Verify Python:

```bash
python --version
```

Verify input files:

```bash
python src/check_data.py
```

## How to Run the Project

Execute the main application:

```bash
python src/main.py
```

The application provides these options:

1. View Ticket
2. Search Tickets
3. Get Triage Recommendation
4. Exit

## Validation and Testing

Run the validation script:

```bash
python src/validation.py
```

The application was tested using three validation scenarios:

| Test ID | Scenario | Expected Result |
|---|---|---|
| T01 | Normal input | Allow read |
| T02 | Missing ticket | Ticket not found |
| T03 | Restricted action | Deny |

**Validation result:** 3 tests passed, 0 failed.

The validation results are saved in `output/validation-results.csv`.

## Safety Boundaries

- Uses synthetic practice data only.
- Original input files are not modified.
- Tools are read-only and perform local computation.
- No external API or production system is connected.
- No real account changes are performed.
- Approval-required actions remain recommendations for human review.
- Restricted actions are denied.

## Limitations

- Uses predefined permission rules.
- Does not connect to a real customer support platform.
- Does not implement user authentication.
- Does not execute account modifications.
- Does not include a live human approval workflow.
- Does not use a connected LLM or autonomous model.

## Conclusion

The Swynex Support Triage Agent demonstrates how bounded support tools can retrieve information, validate requests, evaluate permission rules, and recommend safe actions.

The project successfully completed all three validation test cases using synthetic practice data.

**Project Status: Completed and validated.**