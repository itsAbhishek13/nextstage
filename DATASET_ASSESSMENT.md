# Dataset Assessment

Source: `data/cases.xlsx` (converted to `data/cases.csv`, 30 rows).

## 1. Number of cases
30 (`CASE_001` – `CASE_030`).

## 2. Column names (actual, not the assumed schema)
`case_id, symptom, topology_note, show_outputs, expected_fault, osi_layer, concept_tag, severity, fix_steps`

**Schema mismatch vs. the project brief:** the brief's expected structure lists
`title, issue_category, security_relevance, security_impact,
expected_next_command, expected_fix, ground_truth` in addition to what's
above. None of these exist in the real dataset. We do not invent them —
`NetworkCase` in `models.py` models only the 9 real columns.
There is also no structured `security_relevance`/`security_impact` field, so
none of the security-focused rule categories (Segmentation, Port Security)
can cite dataset-provided security metadata; any future implementation of
those categories would have to infer everything from `show_outputs` text
alone, and the current 30 cases contain no such evidence anyway (see below).

## 3. Categories present (`concept_tag`)
VLAN (5), Gateway (4), DHCP (4), DNS (4), Routing (4), ACL (4), NAT (3), Wireless (2).

`osi_layer`: Layer 3 (15), Layer 2 (7), Layer 7 (6), Layer 4 (2).
`severity`: High (18), Medium (8), Critical (3), Low (1).

**Note:** DNS and Wireless together account for 6/30 cases but are **not**
among the 13 rule categories requested in the project brief. They are
flagged as an explicit coverage gap, not silently dropped — see
`RULE_COVERAGE_MATRIX.md`.

## 4. Missing values
None. All 9 columns are fully populated for all 30 rows.

## 5. Duplicate case IDs
None — all 30 `case_id` values are unique.

## 6. Cases with usable Cisco/host evidence
All 30 cases contain at least one CLI-style block in `show_outputs`
(`show ...`, `ipconfig`, `ping`, `nslookup`, etc.). The evidence is **not**
structured per-field — it is free text that `evidence_analyzer.py` has to
parse (there is no separate `host_ip` / `gateway_ip` / `vlan_id` column).

## 7. Cases handled deterministically by rules implemented so far
IP (7 cases produce a determinate PASS via RULE_01), Subnet (4 cases),
Gateway (4 cases: 3 FAILED, 1 PASS), Interface Status (4 cases: 1 FAILED,
3 PASS), VLAN — Missing VLAN (1 FAILED), VLAN Assignment Mismatch (1
FAILED), Native VLAN Mismatch (1 FAILED), Trunk Allowed-VLAN (1 FAILED),
Trunk Mode Mismatch (1 FAILED), Routing (2 cases: CASE_018 1 FAILED,
CASE_021 1 PASS + 1 FAILED — asymmetric route), DHCP (4 cases, one
FAILED each: pool exhaustion, missing relay/helper, gateway-leased
binding, global service disabled), NAT (3 cases, one FAILED each:
missing inside interface, ACL/subnet mismatch, missing overload on a
single-address pool). See `RULE_COVERAGE_MATRIX.md` for the exact case IDs.

## 8. Cases requiring insufficient-evidence handling (for now)
Every case not covered by an implemented rule correctly reports
`INSUFFICIENT_EVIDENCE` for that rule rather than a guess. This includes
all DNS and Wireless cases, the OSPF-adjacency Routing cases
(CASE_019, CASE_020 — no `show ip route` output exists for them), and
every case outside a rule's applicable category in general. ACL
Validation (RULE_18–RULE_21) now covers CASE_022–025 deterministically;
see `RULE_ENGINE_EVALUATION.md` for the full 30-case breakdown.

## 9. Schema mismatches affecting rule implementation
- No `expected_next_command` column: the engine computes this itself per
  rule, from what evidence is missing (per the "next command logic" spec).
- No `ground_truth` column: `expected_fault` (free text) is the closest
  analogue, used only for human-readable comparison in Step 9
  (evaluation), never parsed as machine-checkable ground truth.
- No explicit host/gateway/mask columns: all addressing evidence must be
  parsed out of `topology_note` and `show_outputs` prose. This is the
  single biggest engineering cost in this phase, and it's why
  `evidence_analyzer.py` exists as its own module — see its docstring for
  the specific text patterns it recognizes and their limits.
