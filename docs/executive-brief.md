# Executive Brief: Governing AI Agents in Regulated Healthcare

One page, for executives and boards. Fictional examples only.

## The situation

AI agents are moving from demos into production work: reading clinical notes, drafting claims, submitting prior authorizations, answering members. Each agent is, in effect, a new employee with system access. It can read sensitive data, call tools, and take actions at machine speed.

The risk is not that the technology fails. The risk is that nobody can answer basic questions about it. Who owns this agent? Who approved its access to patient data? What can it change without a person checking first? When something goes wrong, where is the record of what it did?

Those are the questions auditors, enterprise customers, and regulators now ask. Teams that cannot answer them stall: deals wait on security reviews, audits produce findings, and AI programs slow down right when the business wants speed.

## What good looks like

Fourteen controls, grouped in plain terms:

- **Accountability.** Every agent has a named owner and a dated approval before it touches production data.
- **Bounded access.** Each agent holds only the tool scopes its job needs, under its own identity, never a shared human login.
- **Human gates.** A person approves before the agent submits, sends, deletes, or changes a record that affects a patient, member, or payment.
- **Data boundaries.** Clear rules for PHI and PII: what the agent may read, where data may go, and a signed BAA before patient data reaches a vendor.
- **Evidence.** Logs of tool calls, decisions, and approvals, kept long enough for audit. Access recertified every 90 days. A tested kill switch.

None of this needs a new platform. It needs an inventory, a control list, and the discipline to keep evidence current. This pack includes all three, plus a checker that flags the common gaps automatically.

## What it costs to run

The first pass is the work: list your agents, assign owners, write down scopes and approvals. For a mid-size healthcare company that is days to a few weeks of focused effort, not a program. After that, the cost is a 90-day recertification rhythm and log review, folded into the compliance calendar you already run for HIPAA, HITRUST, or SOC 2.

The cost of skipping it is higher: a failed customer security review can hold up a contract worth far more than the control work, and one agent incident with no audit trail turns a fixable problem into a reportable one.

## What the board should ask

1. How many AI agents do we run, and who owns each one?
2. Which agents can touch PHI or take write actions, and who approved that?
3. Where a human gate exists, show me the approval logs.
4. When were agent access rights last recertified?
5. How fast can we shut an agent off, and when did we last test it?

If management can answer with records, your AI program can move. If the answers are verbal, governance is the bottleneck, and it is fixable in weeks.

---

Joseph Sambuco, technology executive and AI governance advisor for regulated healthcare. HITRUST, HIPAA, SOC 2, and the controls and evidence behind them.
