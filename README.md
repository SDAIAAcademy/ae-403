<!-- academy:title -->
# Reliability Engineering for AI Services

هندسة الاعتمادية لخدمات الذكاء الاصطناعي

AI Engineering Track · SDAIA Academy · AE-403 · Level 400

Set, measure and defend the reliability standards of an AI service: objectives and error budgets, capacity that survives a lost zone, degraded modes, incidents, release policy and verified models

Participants set and defend reliability standards for AI services that other teams build. For a fictional postal and parcels operator running a bilingual tracking assistant on a self-hosted open-weight model with retrieval, they write service level objectives for availability, latency and answer quality, size and spread capacity so that the objectives survive the loss of a zone, set admission limits and shedding priorities, design and chaos-test degradation paths, lead incident drills and blameless reviews, decide releases from the remaining error budget, and admit models only after verifying signatures and bills of materials.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ae-403/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Design service level objectives for availability, latency and answer quality, with error budgets and the policy that decides releases from them, given a month and a quarter of synthetic telemetry and a sampled online quality signal | Performance | an objectives document and a release policy defended against a reviewer's challenges |
| LO2 | Decide replicas per failure domain, an admission limit and shedding priorities that keep the objectives through the busiest hour and the loss of a zone, given a measured operating point, a recorded traffic trace, the service's dependencies and its objectives | Performance | a placement that survives the loss of any one zone, its cost, and an overload replay in which priority traffic still meets its objective |
| LO3 | Design degradation for overload and dependency failure using load shedding, a smaller fallback model and a cached-answer mode, given overload, retrieval outage, provider timeout and zone loss scenarios | Performance | chaos test results showing each path keeps the minimum service, with quality measured in each mode |
| LO4 | Lead an incident drill from detection to recovery and write a blameless review, given a silent quality regression after a model update | Performance | a timeline, a decision log, owned corrective actions and a new regression test |
| LO5 | Build a release gate that verifies model signatures, a bill of materials and licences before deployment, given signed, tampered and unlicensed model artefacts | Performance | a pipeline run that admits the valid artefact and rejects the others, with logs |
| LO6 | Review another team's AI service for production readiness and set launch conditions, given a peer's service, its telemetry and a readiness checklist | Performance | ranked findings and a launch decision defended before a panel |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Objectives that match what users need | AI services fail differently; Indicators for latency and quality; Objectives and error budgets; Objectives for multi-step tasks | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Capacity and failure | Headroom and failure domains; Admission control and shedding; Degraded modes; Chaos experiments | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Incidents and release policy | Finding silent regressions; Running an incident; Error-budget policy for releases; Learning from incidents | [`slides/day3.html`](slides/day3.html) |
| Day 4 | Integrity and readiness | The model supply chain; Signing and verification; Bills of materials and admission; Production readiness reviews | [`slides/day4.html`](slides/day4.html) |
| Capstone | Readiness review defences |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**A national postal and parcels operator.** The case organisation is a fictional national postal and parcels operator. Its bilingual parcel assistant answers parcel tracking, redelivery and help questions in Arabic and English on a self-hosted open-weight model with retrieval over 3,000 help articles; participants set its objectives, place its replicas across zones and protect its capacity, chaos-test its degraded modes, run an incident drill on a silent quality regression, decide its releases from the remaining error budget, admit models only after verifying them, and finally review a second team's assistant, a delivery-estimate assistant, for launch.

All data is synthetic and generated with a fixed seed by `labs/prepare_data.py`: a month of telemetry, recorded traffic, graded answers, incident records and three small model artefacts (random weights) with their provenance and signatures. The model serving and its load behaviour are a calibrated simulator (`labs/relia.py`), so every lab runs on a laptop CPU or in Colab with no model download; recorded answers stand in for live model calls, and a lab can call a free hosted model instead when a key is set.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | What the uptime check missed | [`D1_1_uptime_blind_spots.ipynb`](labs/D1_1_uptime_blind_spots.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D1_1_uptime_blind_spots.ipynb) |
| 1.2 | Day 1 · Session 2 | Four indicators from one day | [`D1_2_indicators.ipynb`](labs/D1_2_indicators.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D1_2_indicators.ipynb) |
| 1.3 | Day 1 · Session 3 | Objectives and their budgets | [`D1_3_error_budgets.ipynb`](labs/D1_3_error_budgets.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D1_3_error_budgets.ipynb) |
| 1.4 | Day 1 · Session 4 | Indicators for the redelivery flow | [`D1_4_task_objectives.ipynb`](labs/D1_4_task_objectives.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D1_4_task_objectives.ipynb) |
| 2.1 | Day 2 · Session 1 | Capacity after losing a zone | [`D2_1_failure_domains.ipynb`](labs/D2_1_failure_domains.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D2_1_failure_domains.ipynb) |
| 2.2 | Day 2 · Session 2 | A cap and priority shedding | [`D2_2_admission_shedding.ipynb`](labs/D2_2_admission_shedding.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D2_2_admission_shedding.ipynb) |
| 2.3 | Day 2 · Session 3 | Fallback model and cached answers | [`D2_3_degraded_modes.ipynb`](labs/D2_3_degraded_modes.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D2_3_degraded_modes.ipynb) |
| 2.4 | Day 2 · Session 4 | Outage, timeout and a lost zone | [`D2_4_chaos.ipynb`](labs/D2_4_chaos.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D2_4_chaos.ipynb) |
| 3.1 | Day 3 · Session 1 | A burn-rate alert on quality | [`D3_1_quality_burn_rate.ipynb`](labs/D3_1_quality_burn_rate.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D3_1_quality_burn_rate.ipynb) |
| 3.2 | Day 3 · Session 2 | Game day: a model-update regression | [`D3_2_game_day.ipynb`](labs/D3_2_game_day.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D3_2_game_day.ipynb) |
| 3.3 | Day 3 · Session 3 | The release policy over a quarter | [`D3_3_release_policy.ipynb`](labs/D3_3_release_policy.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D3_3_release_policy.ipynb) |
| 3.4 | Day 3 · Session 4 | Blameless review and regression test | [`D3_4_blameless_review.ipynb`](labs/D3_4_blameless_review.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D3_4_blameless_review.ipynb) |
| 4.1 | Day 4 · Session 1 | Provenance and the tampered file | [`D4_1_provenance.ipynb`](labs/D4_1_provenance.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_1_provenance.ipynb) |
| 4.2 | Day 4 · Session 2 | Sign and verify a model folder | [`D4_2_signing.ipynb`](labs/D4_2_signing.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_2_signing.ipynb) |
| 4.3 | Day 4 · Session 3 | Bill of materials and admission gate | [`D4_3_bom_admission.ipynb`](labs/D4_3_bom_admission.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_3_bom_admission.ipynb) |
| 4.4 | Day 4 · Session 4 | Readiness review of the delivery-estimate assistant | [`D4_4_readiness_review.ipynb`](labs/D4_4_readiness_review.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_4_readiness_review.ipynb) |
<!-- /academy:labs -->

## Capstone

A production readiness review of a peer's or a supplied AI service, covering objectives, capacity, degradation, incidents and release integrity with measured evidence in a public repository, defended before a panel of experienced engineers. The follow-up task applies one reliability standard to a service in the participant's own team or an open-source deployment

**Submission:** a public GitHub repository link: the readiness review (objectives, capacity, degradation, incident drill, release integrity) with its measured evidence, logs and commit history. The brief and a template are in `labs/capstone/`. The defence is a 10-minute talk and 5 minutes of panel questions, during which the assessor injects a fault into a running service for the participant to diagnose live.

## Prerequisites

- AE-305 Operating Machine Learning and Language Model Systems
- AE-307 Container Orchestration and Cloud Infrastructure for AI Workloads
- Has written alerting rules on service metrics
- Runs containers on a single-node cluster
- Has released a service through a canary or blue-green rollout
- Has sized a model-serving fleet from a load test of one replica (taught in AE-205)
- Setup: a laptop CPU with uv, or Google Colab. Nothing downloads a model; the self-hosted engine is a calibrated simulator and the answers are recorded. Run 00_setup_check before Day 1; see labs/README.md.

## Pre-work, assessment and follow-up

- **Guided pre-work:** run `labs/00_setup_check.ipynb` (Colab or a laptop with uv), read the
  Google SRE workbook chapter "Implementing SLOs", and bring one service you operate, with its
  current alerts, to Day 1.
- **Supervised entry and exit checks, without AI (20%):** compute error budget burn,
  size replicas that survive the loss of a zone, and order the first actions in an incident.
- **Capstone rubric (60%) and panel defence (20%).** Passing needs 70% overall and at least 60% on
  both the capstone rubric and the supervised checks.
- **AI use:** off for the supervised checks and the Day 3 game day; a tutor that explains but does
  not set objectives or thresholds in the other labs; allowed in the capstone, which is defended
  live.
- **Follow-up task:** within 30 days, apply one reliability standard from the course to a service
  in your own team or an open-source deployment, and send the evidence.

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Inference engine:** vLLM, SGLang, llama.cpp server
- **Load generation:** inference-perf, k6, Locust
- **Metrics, traces and alerting:** Prometheus with Grafana, an OpenTelemetry collector
- **Fault injection:** Chaos Mesh, Toxiproxy
- **Progressive delivery:** Argo Rollouts, Flagger
- **Signing, bills of materials and admission:** OpenSSF Model Signing, CycloneDX ML-BOM, Kyverno
- **Single-node cluster:** kind, k3s
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### Objectives, alerts and incidents

- [Google SRE Workbook: Implementing SLOs](https://sre.google/workbook/implementing-slos/)
- [Google SRE Workbook: Example Error Budget Policy](https://sre.google/workbook/error-budget-policy/)
- [Google SRE Workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
- [Google SRE Workbook: Incident Response](https://sre.google/workbook/incident-response/)
- [Google SRE Book: Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/)
- [Google SRE Book: The Evolving SRE Engagement Model (production readiness reviews)](https://sre.google/sre-book/evolving-sre-engagement-model/)
- [OpenTelemetry semantic conventions for generative AI: metrics](https://github.com/open-telemetry/semantic-conventions-genai)

### Capacity, overload and degradation

- [Google SRE Book: Handling Overload](https://sre.google/sre-book/handling-overload/)
- [Google SRE Book: Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)
- [vLLM documentation: Metrics](https://docs.vllm.ai/en/latest/design/metrics.html)
- [inference-perf: a benchmarking tool for generative AI inference (Kubernetes SIGs)](https://github.com/kubernetes-sigs/inference-perf)
- [Toxiproxy](https://github.com/Shopify/toxiproxy)
- [Chaos Mesh documentation](https://chaos-mesh.org/docs/)
- [Kubernetes documentation: Pod Topology Spread Constraints](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/)

### Releases and model integrity

- [Google SRE Workbook: Canarying Releases](https://sre.google/workbook/canarying-releases/)
- [Argo Rollouts: Analysis and Progressive Delivery](https://argo-rollouts.readthedocs.io/en/stable/features/analysis/)
- [Flagger documentation](https://docs.flagger.app/)
- [OpenSSF Model Signing (sigstore/model-transparency)](https://github.com/sigstore/model-transparency)
- [CycloneDX: Machine Learning Bill of Materials (ML-BOM)](https://cyclonedx.org/capabilities/mlbom/)
- [CycloneDX specification overview](https://cyclonedx.org/specification/overview/)
- [Kyverno: validate rules](https://kyverno.io/docs/policy-types/cluster-policy/validate/)
- [Kyverno 1.20 release announcement (end of ClusterPolicy)](https://kyverno.io/blog/2026/11/12/announcing-kyverno-release-1.20)

### National references

- [Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Personal Data Breach Incidents procedural guide (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataBreachIncidents.pdf)
- [NDMO Data Classification Policy](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [National Cybersecurity Authority: Cloud Cybersecurity Controls (CCC)](https://nca.gov.sa/en/regulatory-documents/controls-list/ccc/)
- [National AI Risk Management Framework: executive summary (SDAIA)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf)
<!-- /academy:sources -->

### National references

- Personal Data Protection Law: https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf
- Personal Data Breach Incidents procedural guide (the 72-hour notification used in Lab 3.2): https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataBreachIncidents.pdf
- NDMO Data Classification Policy: https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf
- National Cybersecurity Authority (NCA) Cloud Cybersecurity Controls: https://nca.gov.sa/en/regulatory-documents/controls-list/ccc/
- National AI Risk Management Framework (executive summary): https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf
