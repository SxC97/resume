---
name: Shrey Choudhary
headline: Platform & Security Engineer
location: Bentonville, AR
email: ShreyC97@gmail.com
phone: ""
linkedin: https://linkedin.com/in/ShreyChoudhary
github: https://github.com/SxC97
website: ""
metrics: 150+ | automation tools; 17K+ | projects audited; 65→98% | incidents in 12h; 3h→18m | upgrade validation
facts: Open to platform, security, AI and hardware roles; Open to relocation; US citizen, no sponsorship required
---

## Summary

Platform and security engineer working where cloud infrastructure, security and GenAI meet. I build the automation and AI-assisted tooling that lets a small team run a large analytics platform safely.

## Experience

### Walmart Global Tech — Data Platform
*Software Engineer III* :: Dec 2025 – Present

- Built an admin toolkit of 150+ automation tools (CLI plus a Model Context Protocol server) that lets engineers and AI agents manage a 12-instance enterprise Dataiku fleet, with read-only and write-guarded access modes.
- Designed an upgrade validation harness that tests every connection, data transformation and LLM integration on each instance, cutting pre-upgrade testing from 3+ hours to about 18 minutes across ~10K connections and catching broken environments before users hit them.
- Led a fleet-wide credential rotation after a security finding: wrote the rotation tooling, moved 50 of 50 affected connections across 11 instances to a new key under change control, then retired the old key.
- Built a secrets scanner from scratch in one week that audits 17K+ production analytics projects for hardcoded credentials, storing counts only so the scan never becomes a new leak.
- Designed infrastructure as code for analytics projects: one git-defined bundle deploys to every instance in rollout waves, with drift detection that opens a pull request instead of overwriting manual changes, plus rollback.
- Found the root cause of recurring out-of-memory kills on production nodes (resource limits silently ignored after an OS upgrade) and drove the cgroup v2 rollout that fixes it.
- Built an agentic development workflow (isolated per-agent git worktrees, locking, CI/CD and publishing scripts, a shared project template) so several AI coding agents can work in parallel without collisions.

### Digital Shadows / ReliaQuest — XDR SaaS company
*Senior Cybersecurity Engineer — Global Tech Lead* :: Jul 2021 – Jul 2024

- Threat-Intelligence LLM Initiative: partnered with the internal LLM group to integrate our intel library; authored 100+ wiki entries (TTPs, CVEs, remediation playbooks) for ingestion; scoped a project to train a model on our archive of confirmed threats to reduce false-positive alerts.
- Implemented Lucene and SQL rule sets that raised the share of incidents resolved within 12 hours from 65% to 98%.

## Selected Projects

### Local LLM benchmarking

- Profiled a 31B-parameter open model on Apple silicon and showed generation speed was limited by memory bandwidth, not compute, which set realistic expectations for on-device coding agents.

### Survey-to-docs pipeline

- Analyzed 160+ user survey responses and turned the recurring gaps into 8 targeted how-to guides and a prioritized vendor feature list.

## Skills

**Languages:** Python, TypeScript, Bash, SQL

**Cloud & infra:** GCP (IAM, BigQuery, Cloud Storage, Compute), Terraform, Ansible, Kubernetes, Docker, Git, Linux (cgroups, SSSD, process supervision)

**Security:** secret scanning, credential rotation, least-privilege access design, secure code review (XSS, TLS, rate limiting)

**AI, automation & platforms:** Model Context Protocol servers, LLM application integration, AI agent tooling, CI/CD, REST APIs, Dataiku DSS, Grafana, OpenObserve

## Certifications and Education

- **AWS Certified Cloud Practitioner** (Amazon Web Services · Mar 2025) · **CompTIA Security+** (Sep 2025)
- **Walmart Global Tech Academy** — AI Agents, DevOps, Cloud Application Development · 2026
- **B.S. Computer Science — Minor in Cybersecurity** — University of Houston–Clear Lake · 2015 – 2020
- **Graduate coursework in AI/ML** — University of Colorado Boulder · 2023
