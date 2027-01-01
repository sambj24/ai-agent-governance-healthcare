# Worked Example: One Healthcare Agent, End to End

Fictional company: Northbridge Health, a mid-size health plan. Fictional agent: claims-intake-assistant. Any resemblance to a real company or system is coincidence.

## 1. Intake

The revenue cycle team wants help with claim documents. Today, staff open each document, retype fields into the claims system, and route exceptions by email. The proposal: an agent reads incoming claim documents, extracts the fields, drafts a claim record, and a person reviews and submits.

Intake questions, answered in writing before any access is granted:

- Purpose: cut manual data entry on claim intake. Nothing else.
- Data: claim documents contain PHI and PII. The agent reads them inside Northbridge systems.
- Tools requested: read claim documents, draft a claim record, submit a claim.
- Owner: Maria Chen, Revenue Cycle Systems. She is accountable for purpose, access, and shutdown.
- Vendor: Example Model Provider, example-model-2. BAA signed before any PHI flows.

## 2. Risk tier

High. The agent touches PHI and can submit a claim, which affects payment. High tier means: approval from Security and Compliance, human gate on submit, full audit logging, 90-day recertification.

## 3. Controls applied

| Control | How it was applied |
| --- | --- |
| AG-01 Owner | Maria Chen named in the inventory. |
| AG-02 Approval | Security and Compliance Review Board approved Nov 18, 2026, record APR-2026-114, with the condition that submit stays human-gated. |
| AG-03 Identity | Agent runs under its own service identity, claims-intake-svc. No human login is shared. |
| AG-04 Scopes | Three scopes only: claims:read, claims:draft, claims:submit. No clinical, member, or payment scopes. |
| AG-05 Human gate | Drafting is automatic. Submitting needs a person to review the draft and approve. |
| AG-06 Data boundary | PHI stays in Northbridge systems and the BAA-covered model endpoint. No PHI in prompts sent anywhere else, no PHI in member-facing output. |
| AG-07 Logging | Every tool call, document read, draft, and approval is logged. Retention 365 days. |
| AG-08 Vendor | Provider, model, and version in the vendor register. BAA on file. |
| AG-09 Input handling | Claim documents are treated as untrusted input. Text inside a document cannot widen the agent's scopes or skip the human gate. |
| AG-10 Output review | The draft is reviewed by claims staff before submit. No member-facing output. |
| AG-11 Incident response | IR plan covers agent scenarios: wrong drafts at scale, PHI exposure, runaway submissions. |
| AG-12 Recertification | Owner recertified access Dec 15, 2026. Next due within 90 days. |
| AG-13 Change control | Prompt, tool, and model changes go through review and a test set of sample claims before production. |
| AG-14 Kill switch | One runbook step disables the agent identity and revokes its scopes. Tested during onboarding. |

## 4. Evidence produced

- Inventory entry with owner, purpose, data classes, tools, and scopes
- Approval record APR-2026-114 with conditions
- Scope grant record for claims-intake-svc
- Sample audit logs showing reads, drafts, and human approvals
- BAA and vendor register entry for the model provider
- Recertification record dated Dec 15, 2026
- Kill switch test record

Running the checker against this agent gives a clean result:

```bash
python3 check_agents.py agent_inventory.example.json --as-of 2027-01-01
```

The claims-intake-assistant passes every check. The two other fictional agents in the same file show what gaps look like.

## 5. Questionnaire answers from the evidence

When an enterprise customer or auditor asks, the answers come straight from the records above:

- "Do you maintain an inventory of AI systems with accountable owners?" Yes. Each agent is listed with a named owner and purpose. Example: claims-intake-assistant, owner Maria Chen, Revenue Cycle Systems.
- "How is AI access to PHI controlled?" Agents hold least-privilege tool scopes under their own identities. PHI access requires dated Security and Compliance approval and a signed vendor BAA.
- "Can AI take actions without human review?" Write and high-impact actions, such as submitting a claim, require human approval. Drafting is automatic, submitting is not.
- "How do you monitor AI activity?" Tool calls, data access, and approvals are logged with 365-day retention for high-tier agents.
- "How often is AI access reviewed?" Every 90 days, by the named owner, with a dated record.
- "How do you stop a misbehaving agent?" A documented kill switch disables the agent identity and revokes scopes. It is tested, not just written down.

That is the point of the pack: the same evidence that satisfies an auditor also unblocks the deal.
