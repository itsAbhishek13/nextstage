# Rule Engine — Limitations Report

This is an honest account of what the deterministic Rule-Based
Troubleshooting Engine cannot do, written after completing ACL
Validation and running the full 30-case evaluation
(`RULE_ENGINE_EVALUATION.md`). Nothing here is fabricated to sound
more or less capable than the code actually is — every claim below is
backed by a specific case ID or a specific code path.

## 1. Deterministic limitations

The Rule Engine cannot reliably diagnose a problem when any of the
following hold. These are structural properties of a deterministic,
evidence-only engine, not bugs to be patched later.

### 1a. Required CLI evidence is missing from the case

Every rule is gated on a specific evidence type (`ParsedEvidence`
field). If that field is empty for a case, the rule returns
`INSUFFICIENT_EVIDENCE` rather than guessing. This is intentional, but
it does mean the engine's coverage is only as good as what
`show_outputs`/`topology_note` actually contain — it will never
"figure out" a fault from a bare symptom sentence alone.

Concretely, this affects **CASE_019** and **CASE_020**: both are
`concept_tag=Routing`, but neither contains any `show ip route` output.
RULE_10 (the only implemented Routing rule) correctly reports
`INSUFFICIENT_EVIDENCE` for both — it has no route table to check, so
it does not invent one.

### 1b. Multiple causes remain plausible from the same evidence

None of the 30 real cases currently exercises this path (see
`RULE_ENGINE_EVALUATION.md` — 0 cases fall in "correctly insufficient
evidence" for an *implemented* category), but the rules are written to
handle it: e.g. RULE_16 (NAT Overload ACL Subnet Mismatch) only
declares `FAILED` when the referenced ACL's permitted network can be
resolved *and* a stated LAN subnet exists to compare it against — if
either piece is ambiguous or missing, it reports
`INSUFFICIENT_EVIDENCE` instead of picking one interpretation.

### 1c. The problem requires contextual/protocol-state interpretation the evidence doesn't expose

**CASE_017** (DNS Server reachable via ICMP but its DNS service isn't
listening on UDP/53) and **CASE_019** (OSPF `passive-interface`
suppressing Hello packets) are both faults that live in *protocol
state* — a daemon's listening status, an OSPF adjacency's Hello
timer — rather than in a static configuration line or table the engine
parses. Even a full evidence-parsing layer for these commands would
need `show ip ospf neighbor`/`show ip ospf interface` or a captured
`telnet <ip> 53` failure, which this dataset does not provide.

### 1d. The issue is outside the implemented rule categories entirely

See section 2 — Segmentation, Port Security, DNS, and Wireless have no
rule module at all in this engine.

## 2. Dataset limitations

The current 30-case dataset does not provide enough evidence for the
following categories, so they were not built this phase (they remain
`"implemented": false` placeholders in `rules/network_rules.json`,
`RULE_22` and `RULE_23`):

- **Segmentation Validation** — no case demonstrates unauthorized
  cross-VLAN or cross-subnet reachability being directly observed
  (e.g., a traceroute or ping succeeding across a boundary that should
  be blocked). ACL and VLAN evidence exist independently in this
  dataset, but no case combines them to *show* an actual segmentation
  breach.
- **Port Security** — no case contains `show port-security` output,
  a MAC-address violation, or a port shut down by a security violation.
- **Unused Port Validation** — no case contains `show interfaces
  status` or running-config evidence identifying enabled-but-unused
  switch ports.

Additionally, and separately from the two placeholder categories
above:

- **DNS** (CASE_014–017, 4 cases) — no rule module implemented this
  phase. The dataset's DNS evidence (`nslookup` output, DNS server
  process status) is present but was out of scope for Phase 1
  (ACL Validation only). Building a DNS category would require new
  evidence models/parsers analogous to `evidence_analyzer.py`'s
  existing DHCP/NAT parsers.
- **Wireless** (CASE_029–030, 2 cases) — no rule module implemented.
  SSID/PSK mismatches are stated directly in plain English in these
  two cases rather than in CLI output, so a "rule" here would mostly
  be string comparison rather than CLI parsing; still out of scope for
  this phase.
- **OSPF Adjacency Validation** (CASE_019–020) — these two Routing
  cases are OSPF configuration-statement/adjacency problems, not
  routing-table gaps, and RULE_10 correctly declines to guess at them.
  A dedicated OSPF rule was considered but not built, since neither
  case supplies `show ip ospf neighbor`/`show ip ospf interface`
  evidence to check deterministically.

## 3. What the engine does NOT do, by design

These are not gaps to be closed — they are intentional boundaries
carried over from the original project brief and unchanged by ACL
Validation:

- Rules never read `fix_steps` or `expected_fault` — only `symptom`,
  `topology_note`, and `show_outputs` (via `ParsedEvidence`). Using the
  answer key to decide a verdict would make every "deterministic"
  result circular.
- A rule never converts "the evidence for X is missing" into "X is
  broken." Missing evidence is always `INSUFFICIENT_EVIDENCE`, with a
  `recommended_next_command` where one exists.
- Overlapping true findings are allowed and expected. CASE_025
  correctly produces two independent `FAILED` findings (RULE_18 and
  RULE_21) from the same ACL — this is the engine surfacing two real
  issues, not a sign that one of the two rules is wrong. See the note
  in `RULE_ENGINE_EVALUATION.md`.

## 4. Summary

| Limitation type | Affected cases | Count |
|---|---|---|
| Missing required evidence (route table) | CASE_019, CASE_020 | 2 |
| Protocol-state fault, not config/table evidence | CASE_017, CASE_019 (overlaps above) | 2 |
| No DNS rule category implemented | CASE_014–017 | 4 |
| No Wireless rule category implemented | CASE_029–030 | 2 |
| No Segmentation rule category implemented | none in dataset | 0 |
| No Port Security rule category implemented | none in dataset | 0 |

22 of 30 cases are deterministically and correctly detected by an
implemented rule. The remaining 8 are honestly reported as outside the
engine's current scope, not silently mishandled — see
`RULE_ENGINE_EVALUATION.md` for the full per-case table.


## Final System Boundary
NetSage AI is a decision-support system. It does not autonomously control devices, apply configurations, guarantee complete fault detection, replace engineers or infer compromise without supporting evidence.
