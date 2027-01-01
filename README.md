# AI Agent Governance Control Pack for Regulated Healthcare

AI agents in healthcare now read patient data, call production tools, and take actions that used to need a person. Most teams can build the agent. Fewer can answer the questions that come next: who owns it, who approved its access, what can it change without a human in the loop, and where is the evidence when an auditor or a customer security review asks?

This pack is a small, practical answer. It has a control catalog, an evidence checker you can run against an agent inventory, and a short demo of tool-call guardrails for MCP style access. It is built for teams that have to move fast and still pass HIPAA, HITRUST, and SOC 2 reviews.

## Who it is for

- Healthcare and pharma teams putting AI agents near PHI, PII, or production systems
- Security and GRC owners who need controls and evidence, not slideware
- Technology executives and advisors who need a repeatable way to assess agent risk
- Founders whose enterprise deals stall on AI and security questionnaires

## What is inside

| Path | What it does |
| --- | --- |
| `controls/control-catalog.md` | 14 controls for AI agents, each with the risk it addresses, the evidence to keep, and indicative framework mappings |
| `check_agents.py` | Zero-dependency Python checker. Reads an agent inventory and reports PASS and GAP lines per agent |
| `agent_inventory.example.json` | Fictional inventory the checker runs against: one clean agent, two with gaps |
| `agent_inventory.example.yaml` | The same inventory in YAML, for reading |
| `examples/mcp_guardrail_demo.py` | Runnable demo of allow and deny decisions for tool calls by scope, with an audit log line per decision |
| `docs/executive-brief.md` | One page business case in board language |
| `docs/worked-example.md` | One fictional healthcare agent, intake to questionnaire answers |
| `docs/linkedin-launch-post.md` | Draft launch post and profile text. Draft only, not posted |

## Quickstart

You need Python 3. Nothing to install.

Run the evidence checker against the example inventory:

```bash
python3 check_agents.py agent_inventory.example.json --as-of 2027-01-01
```

The `--as-of` date pins the recertification check so the example output stays the same whenever you run it. Leave it off and the checker uses today.

You will see one clean agent and two agents with gaps: no owner, write access with no human gate, PHI access with no logging, a stale recertification, and a tool with no scope listed. The checker exits with code 1 when it finds gaps, so it can run in CI or a scheduled job.

Run the guardrail demo:

```bash
python3 examples/mcp_guardrail_demo.py
```

It shows tool calls being allowed or denied by scope, with an audit log line for each decision.

To check your own agents, copy the example inventory, replace the fictional entries with yours, and run the checker on your file.

## Control summary

| ID | Control |
| --- | --- |
| AG-01 | Named owner for every agent |
| AG-02 | Approval record before production access |
| AG-03 | Agent identity separate from human identity |
| AG-04 | Least-privilege tool scopes |
| AG-05 | Human gate for write and high-impact actions |
| AG-06 | PHI and PII boundary rules |
| AG-07 | Logging and audit trail for agent actions |
| AG-08 | Model and vendor inventory, with BAA where PHI is involved |
| AG-09 | Prompt and input handling rules |
| AG-10 | Output review for clinical or member-facing content |
| AG-11 | Incident response for agent misuse |
| AG-12 | Access recertification every 90 days |
| AG-13 | Change control for prompts, tools, and models |
| AG-14 | Kill switch and access revocation |

Full detail, evidence lists, and framework mappings are in `controls/control-catalog.md`.

## Sample data note

Every company, agent, person, and record in this repo is fictional. Northbridge Health does not exist. No real patient data, employer data, or client data is used anywhere in this pack.

## Author

Joseph Sambuco, technology executive and AI governance advisor for regulated healthcare. HITRUST, HIPAA, SOC 2, and the controls and evidence behind them. Twenty-five years across healthcare security, cloud architecture, and platform engineering.

## License

MIT. Use it, adapt it, and share it. If it helps your team pass a review, that is the point.
