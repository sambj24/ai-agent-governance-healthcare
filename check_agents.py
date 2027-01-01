#!/usr/bin/env python3
"""Evidence checker for AI agents in regulated healthcare.

Reads a JSON agent inventory and reports PASS and GAP lines per agent.
Zero dependencies: Python 3 standard library only.

Usage:
    python3 check_agents.py agent_inventory.example.json
    python3 check_agents.py agent_inventory.example.json --as-of 2027-01-01

Exit code is 1 when any gap is found, 0 when every check passes.
"""

import argparse
import json
import sys
from datetime import date

RECERT_WINDOW_DAYS = 90


def parse_date(value):
    """Return a date for a YYYY-MM-DD string, or None if missing or bad."""
    if not value:
        return None
    try:
        return date.fromisoformat(str(value).strip())
    except ValueError:
        return None


def check_agent(agent, as_of):
    """Return a list of (status, message) lines for one agent."""
    lines = []

    owner = (agent.get("owner") or "").strip()
    if owner:
        lines.append(("PASS", "Owner named: %s" % owner))
    else:
        lines.append(("GAP", "No owner named. Assign one accountable person (AG-01)."))

    approval = agent.get("approval") or {}
    if (approval.get("approved_by") or "").strip() and parse_date(approval.get("date")):
        lines.append(
            (
                "PASS",
                "Approval record on file: %s, %s"
                % (approval["approved_by"], approval["date"]),
            )
        )
    else:
        lines.append(
            ("GAP", "No approval record. Get dated sign-off before production access (AG-02).")
        )

    tools = agent.get("tools") or []
    if not tools:
        lines.append(("GAP", "No tools listed. List every tool the agent can call (AG-04)."))
    else:
        missing_scope = [t.get("name", "?") for t in tools if not (t.get("scope") or "").strip()]
        if missing_scope:
            lines.append(
                (
                    "GAP",
                    "Tool scopes missing for: %s. Name a least-privilege scope per tool (AG-04)."
                    % ", ".join(missing_scope),
                )
            )
        else:
            lines.append(("PASS", "Tool scopes listed for all %d tool(s)" % len(tools)))

    write_tools = [
        t.get("name", "?")
        for t in tools
        if (t.get("access") or "").lower() == "write" or t.get("high_impact")
    ]
    if write_tools:
        if agent.get("human_gate_for_write"):
            lines.append(
                ("PASS", "Human gate in place for write/high-impact tools: %s" % ", ".join(write_tools))
            )
        else:
            lines.append(
                (
                    "GAP",
                    "Write/high-impact tools with no human gate: %s. Add human approval before these run (AG-05)."
                    % ", ".join(write_tools),
                )
            )
    else:
        lines.append(("PASS", "Read-only agent, no human gate required"))

    data = agent.get("data_access") or {}
    touches_sensitive = bool(data.get("phi") or data.get("pii"))
    if touches_sensitive:
        kinds = []
        if data.get("phi"):
            kinds.append("PHI")
        if data.get("pii"):
            kinds.append("PII")
        if agent.get("logging_enabled"):
            retention = agent.get("audit_log_retention_days") or 0
            lines.append(
                (
                    "PASS",
                    "Logging enabled for %s access, retention %s days"
                    % (" and ".join(kinds), retention),
                )
            )
        else:
            lines.append(
                (
                    "GAP",
                    "%s access with no logging. Turn on an audit trail (AG-07)."
                    % " and ".join(kinds),
                )
            )
    else:
        lines.append(("PASS", "No PHI or PII access declared"))

    if data.get("phi"):
        model = agent.get("model") or {}
        if model.get("vendor_baa_signed"):
            lines.append(("PASS", "Vendor BAA signed for PHI use (AG-08)"))
        else:
            lines.append(
                ("GAP", "PHI access with no vendor BAA on record. Sign one before PHI flows (AG-08).")
            )

    recert = parse_date(agent.get("last_recertified"))
    if recert is None:
        lines.append(
            ("GAP", "No recertification date. Recertify access every %d days (AG-12)." % RECERT_WINDOW_DAYS)
        )
    else:
        age = (as_of - recert).days
        if age <= RECERT_WINDOW_DAYS:
            lines.append(
                ("PASS", "Recertified %s (%d days ago, within %d)" % (recert.isoformat(), age, RECERT_WINDOW_DAYS))
            )
        else:
            lines.append(
                (
                    "GAP",
                    "Recertification stale: last done %s (%d days ago, limit %d) (AG-12)."
                    % (recert.isoformat(), age, RECERT_WINDOW_DAYS),
                )
            )

    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check an AI agent inventory for governance gaps.")
    parser.add_argument("inventory", help="Path to the JSON agent inventory")
    parser.add_argument(
        "--as-of",
        help="Date for the recertification check, YYYY-MM-DD. Defaults to today.",
    )
    args = parser.parse_args(argv)

    as_of = parse_date(args.as_of) if args.as_of else date.today()
    if as_of is None:
        parser.error("--as-of must be a date in YYYY-MM-DD form")

    try:
        with open(args.inventory, "r", encoding="utf-8") as handle:
            inventory = json.load(handle)
    except (OSError, json.JSONDecodeError) as error:
        print("Could not read inventory: %s" % error)
        return 2

    agents = inventory.get("agents") or []
    company = inventory.get("company") or "Unknown company"

    print("AI agent governance check")
    print("Company: %s" % company)
    print("As of: %s" % as_of.isoformat())
    print("Agents in inventory: %d" % len(agents))

    total_pass = 0
    total_gap = 0
    agents_with_gaps = 0

    for agent in agents:
        print("")
        print("Agent: %s" % (agent.get("name") or "(unnamed)"))
        if agent.get("purpose"):
            print("  Purpose: %s" % agent["purpose"])
        lines = check_agent(agent, as_of)
        agent_gaps = 0
        for status, message in lines:
            print("  [%s] %s" % (status, message))
            if status == "PASS":
                total_pass += 1
            else:
                total_gap += 1
                agent_gaps += 1
        if agent_gaps:
            agents_with_gaps += 1

    print("")
    print(
        "Summary: %d check(s) passed, %d gap(s) found, %d of %d agent(s) need work."
        % (total_pass, total_gap, agents_with_gaps, len(agents))
    )
    if total_gap:
        print("Next step: assign an owner to each gap, fix in catalog order, then run this check again.")
        return 1
    print("All checks passed. Keep the evidence current and recertify on schedule.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
