# NetSage AI

## Project Overview
NetSage AI is an evidence-driven, AI-assisted network troubleshooting and security analysis decision-support system.

## Problem Statement
Network troubleshooting can involve large volumes of CLI evidence and configuration checks. NetSage AI combines deterministic validation with constrained AI interpretation while keeping human oversight.

## Features
- Evidence Analyzer
- Rule-Based Engine
- AI Diagnosis
- Security Insight
- Human Review
- Responsible AI Evaluation
- Streamlit Dashboard

## Architecture
Network Case → Evidence Analyzer → Rule-Based Engine → AI Diagnosis + Security Insight → Integrated Diagnosis → Human Review → Responsible AI Evaluation

## Installation
`pip install -r requirements.txt`

## Environment Setup
Set `ANTHROPIC_API_KEY` and optionally `ANTHROPIC_MODEL`. Never commit real keys.

## Running
`streamlit run app.py`

## Testing
`pytest -q`

## Limitations
NetSage AI is a decision-support system. It does not control Cisco devices, automatically configure routers, detect every fault, replace network engineers, guarantee security or claim hacking without evidence.
