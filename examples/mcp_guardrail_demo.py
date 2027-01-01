#!/usr/bin/env python3
"""MCP style tool-call guardrail demo, fictional data only.

Shows the pattern behind control AG-04 (least-privilege tool scopes) and
AG-07 (logging and audit trail): every tool declares the scope it needs,
each agent carries a set of granted scopes, and every call gets an allow
or deny decision plus one audit log line.

Zero dependencies: Python 3 standard library only.

Run it:
    python3 examples/mcp_guardrail_demo.py
"""

import json
from datetime import datetime, timezone

# Tool registry: tool name -> scope required, access type, high impact flag.
TOOLS = {
    "read_patient_summary": {"scope": "clinical:read", "access": "read", "high_impact": False},
    "read_claim_document": {"scope": "claims:read", "access": "read", "high_impact": False},
    "draft_claim_record": {"scope": "claims:draft", "access": "write", "high_impact": False},
    "submit_claim": {"scope": "claims:submit", "access": "write", "high_impact": True},
    "send_member_message": {"scope": "member:message", "access": "write", "high_impact": True},
}

# Fictional agents and the scopes each was granted at approval time.
AGENTS = {
    "claims-intake-assistant": {
        "owner": "Maria Chen, Revenue Cycle Systems",
        "scopes": {"claims:read", "claims:draft", "claims:submit"},
        "human_gate_for_write": True,
    },
    "support-ticket-triage": {
        "owner": "Devon Alvarez, Member Support",
        "scopes": {"support:read"},
        "human_gate_for_write": True,
    },
}


def decide(agent_name, tool_name, human_approved=False):
    """Return (decision, reason) for one tool call."""
    agent = AGENTS.get(agent_name)
    if agent is None:
        return "DENY", "unknown agent identity"
    tool = TOOLS.get(tool_name)
    if tool is None:
        return "DENY", "tool is not in the approved registry"
    if tool["scope"] not in agent["scopes"]:
        return "DENY", "agent does not hold scope %s" % tool["scope"]
    if (tool["access"] == "write" or tool["high_impact"]) and agent["human_gate_for_write"]:
        if not human_approved:
            return "DENY", "write/high-impact tool needs human approval first (AG-05)"
        return "ALLOW", "scope held and human approval recorded"
    return "ALLOW", "scope held"


def call_tool(agent_name, tool_name, human_approved=False):
    """Make one fictional tool call, print the result and the audit line."""
    decision, reason = decide(agent_name, tool_name, human_approved)
    audit = {
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "agent": agent_name,
        "tool": tool_name,
        "decision": decision,
        "reason": reason,
        "human_approved": human_approved,
    }
    print("%s -> %s: %s (%s)" % (agent_name, tool_name, decision, reason))
    print("  audit: %s" % json.dumps(audit))
    return decision


def main():
    print("MCP guardrail demo, fictional company: Northbridge Health")
    print("Each call is checked against granted scopes. Every decision is logged.")
    print("")

    # In scope, read only: allowed.
    call_tool("claims-intake-assistant", "read_claim_document")

    # The claims agent was never granted clinical access: denied.
    # This is the boundary that keeps PHI access tied to the approved purpose.
    call_tool("claims-intake-assistant", "read_patient_summary")

    # Write tool with a human gate, no approval yet: denied.
    call_tool("claims-intake-assistant", "submit_claim")

    # Same call after a person approved it: allowed, approval in the log.
    call_tool("claims-intake-assistant", "submit_claim", human_approved=True)

    # Support agent tries to message a member. Scope was never granted: denied.
    call_tool("support-ticket-triage", "send_member_message", human_approved=True)

    # Unknown tool name, for example one injected through a prompt: denied.
    call_tool("claims-intake-assistant", "export_all_records")

    print("")
    print("Pattern to copy: registry of approved tools, scopes granted per agent,")
    print("human gate on write and high-impact calls, one audit line per decision.")


if __name__ == "__main__":
    main()
