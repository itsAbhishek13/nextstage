# Phase 5: NetSage Security Insight

## Purpose

Phase 5 adds an evidence-grounded security interpretation layer to NetSage AI.
It consumes existing `NetworkCase`, `ParsedEvidence`, and deterministic
`RuleFinding` objects. It does not scan networks, exploit systems, or claim
that an attack occurred.

## Classification

- Configuration Issue
- Connectivity Issue
- Routing Issue
- Service Issue
- Security Misconfiguration
- Potential Security Exposure

## CIA Mapping

CIA mapping is applied only when justified by the deterministic finding.

Examples:

- ACL control failures can affect Confidentiality and Integrity.
- DHCP failures primarily affect Availability.
- NAT boundary configuration issues can indicate potential exposure or
  availability problems, but do not prove compromise.

## Core Principle

Security Insight follows the same rule as the rest of NetSage AI:

**Evidence before inference.**

If the available evidence does not support a security conclusion, the module
returns a conservative result rather than inventing a risk.

## Scope Boundary

This component is not:

- an IDS
- a vulnerability scanner
- a penetration-testing tool
- a SIEM
- an automated network configuration system

It is a structured interpretation layer for supported configuration and
service-impact findings.
