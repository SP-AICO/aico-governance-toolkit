# AI Agent Oversight Card — synthetic example

**Synthetic example · not a real deployment · AICO Open Governance Toolkit v1.0.0**

## 1. Identification

| Field | Entry |
|---|---|
| Agent name and version | Invoice Exception Assistant v0.3 (synthetic) |
| Business owner | Finance Operations Lead (synthetic) |
| Technical owner | Finance Systems (synthetic) |
| Lifecycle stage | discovery |
| Date / next review | 2026-12-01 / 2027-02-01 |

## 2. Purpose and users

- Purpose: flag invoice exceptions for human review.
- Decisions or outputs supported: exception flags and suggested reason codes.
- Who uses the output: accounts payable team.
- Out of scope: payment approval, vendor onboarding, credit decisions.

## 3. Inputs, tools and data

| Input or tool | Source | Purpose | Sensitive data? |
|---|---|---|---|
| Invoice scan | Accounts payable queue | Extract line items | Yes — financial data |
| Vendor master | ERP | Match supplier | Yes — financial data |
| Policy library | Finance intranet | Suggest reason codes | No |

Data classification: confidential financial data. Retention: internal records schedule. Access: accounts payable team.

## 4. Limits

- Approved tools and actions: read-only access; no payment actions.
- Forbidden actions: approve, pay, edit master data, contact vendors.
- Spend, rate or volume limits: pilot capped at 200 invoices per week.
- Data boundaries: approved tenant and repository only.
- Environment limits: test environment and supervised pilot.

## 5. Human approval points

| Action | Who approves | Evidence required |
|---|---|---|
| Move an invoice to exception queue | Accounts payable analyst | Reason code and source page |
| Override a suggested code | Finance Operations Lead | Written note and timestamp |

## 6. Logging and monitoring

- What is logged: input document ID, model version, output, human decision, timestamp.
- Where logs are stored and for how long: internal log store; pilot retention 90 days.
- Who reviews logs and how often: Finance Systems weekly.
- Alert thresholds: more than 5% override rate or any payment-related action.

## 7. Stop and escalation

- Manual stop mechanism: disable agent in pilot console.
- Automatic stop conditions: payment-related action or repeated data-access error.
- Escalation contact: Finance Operations Lead.
- Incident process: internal incident form.
- Communication plan: weekly pilot summary to the AI Steering Committee.

## 8. Testing and review

- Pre-deployment tests: 50 synthetic invoices; accuracy and error review.
- Last test date and result: 2026-11-20; results logged.
- Review cadence: monthly.
- Open issues: reason-code taxonomy.
- Evidence location: internal pilot folder.

## 9. Change history

| Date | Change | Approved by |
|---|---|---|
| 2026-11-20 | Initial pilot card | AI Steering Committee (synthetic) |
