# Implementation Plan

## Done (this delivery)
1. Dataset inspection (`DATASET_ASSESSMENT.md`)
2. Rule coverage matrix against real cases (`RULE_COVERAGE_MATRIX.md`)
3. Data models: `NetworkCase`, `ParsedEvidence` (+ its sub-models,
   including `RouteTableEntry`, `LanBinding`, and the `Dhcp*` family),
   `RuleFinding`, `RuleResult` (`src/models.py`) — also cleaned up
   duplicate/dead class definitions that had accumulated in this file
4. Evidence analyzer: parses `show vlan brief`, `show interfaces <if>
   switchport`, `show interfaces trunk`, `show ip interface brief`,
   `show ip interface <if>`, `ipconfig`, `show ip route` / `show ip route
   static`, `show ip dhcp pool <name>`, `show ip dhcp binding`,
   `show running-config interface <if>` (ip address + ip helper-address),
   `ip dhcp pool` running-config blocks (network + default-router),
   the global `service dhcp` / `no service dhcp` line, `show ip nat
   statistics`, `ip nat inside source list ...` running-config lines,
   `show access-lists` (standard ACL permit/wildcard), `show ip nat pool`,
   plus topology-note/symptom statements ("intended VLAN N", "Gateway
   ... IP: x.x.x.x", "<router> LAN: x.x.x.x/n", "DHCP Server x.x.x.x",
   "subnet x.x.x.x/n") (`src/evidence_analyzer.py`)
5. Rules implemented, in the priority order from the brief:
   - RULE_01 IP Address Validation
   - RULE_02 Subnet Mask Validation
   - RULE_04 Interface Status Validation
   - RULE_03 Default Gateway Validation
   - RULE_05 / RULE_06 / RULE_07 VLAN Validation
   - RULE_08 / RULE_09 Trunk Validation
   - RULE_10 Routing Validation
   - RULE_11 / RULE_12 / RULE_13 / RULE_14 DHCP Validation
   - RULE_15 / RULE_16 / RULE_17 NAT Validation
   - RULE_18 / RULE_19 / RULE_20 / RULE_21 ACL Validation (this phase —
     see item 9/10 for evidence-parsing and rule detail)
6. `src/rule_checker.py` orchestrator (`load_case`, `run`, `run_all`)
7. `tests/test_rules.py` — positive / negative / insufficient-evidence
   test per rule (69 tests, all passing), plus a full-dataset smoke test
8. Ran against all 30 real cases with no crashes (see `RULE_COVERAGE_MATRIX.md`)
9. Evidence analyzer extended: parses `Extended IP access list <name>`
   blocks from `show access-lists` (sequence number, action, protocol,
   network+wildcard source/destination, match counters) and
   `show ip interface <if>` Inbound/Outbound access-list bindings
   (`src/evidence_analyzer.py`)
10. **ACL Validation** rules implemented (`src/rules/acl_validation.py`):
    - RULE_18 ACL Missing ICMP/Return-Traffic Permit (CASE_022)
    - RULE_19 ACL Wildcard Mask Scope Mismatch (CASE_023)
    - RULE_20 ACL Interface/Direction Application Error (CASE_024)
    - RULE_21 ACL Rule Order Shadowing (CASE_025)

## Next (not built yet — flagged, not silently skipped)
11. **Segmentation** (RULE_22) / **Port Security** (RULE_23): not
    implementable from the current 30-case dataset — no case supplies
    the required evidence. If the dataset grows to include such cases,
    these become implementable without changing the engine's
    architecture.
12. Full-dataset evaluation (ground-truth comparison against all 30
    cases) and the limitations report, now that ACL Validation is
    complete and every rule category the brief asked for (short of the
    two dataset-blocked ones above) is implemented.

## Explicitly deferred to the AI Diagnosis Engine (out of this component's scope)
DNS Validation, Wireless Validation, and OSPF Adjacency Validation are
not among the project's 13 rule categories, so their dataset cases
(DNS: 4, Wireless: 2, OSPF-adjacency Routing cases CASE_019/CASE_020: 2)
remain deliberately undiagnosed by the rule engine — that gap is exactly
the kind of case the brief says should motivate the AI reasoning layer.
