---
course: "Reliability Engineering for AI Services"
code: "AE-403"
version: "2027.6.1"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-403/slides/day4.html"
---

# Reliability Engineering for AI Services

## Day 4: Integrity and readiness

Model provenance, signatures, bills of materials and production readiness reviews

#### [day4#title] Integrity and readiness

*SDAIA Academy · Reliability Engineering for AI Services*

Day 4: Model provenance, signatures, bills of materials and production readiness reviews

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-403

#### [day4#agenda] Integrity and readiness

*Today*

- **Session 1 · The model supply chain**: A model is files from somewhere; provenance and a hash for every file say which ones
- **Session 2 · Signing and verification**: A signed manifest of hashes binds every file to a signer; verification fails on any change
- **Session 3 · Bills of materials and admission**: A machine learning bill of materials and an admission policy reject unsigned or unlicensed models
- **Session 4 · Production readiness reviews**: A readiness review ranks findings by risk and sets launch conditions the owner can meet

#### [day4#review-day3] Which action closes INC-0731's biggest gap?

*Review of Day 3*

**Question:** INC-0731's review lists five contributing factors. Which corrective action blocks v2.4, and the next regression with another cause, before it reaches all Arabic users?

- A. Remind release engineers to test Arabic carefully
- B. Shorten the alert's long window to 30 minutes
- C. Fix the digit normalisation in the prompt template
- D. Route every model release through a canary with a per-language quality gate

### Session 1: The model supply chain

#### [day4#s1] The model supply chain

*Session 1*

- Trace a model artefact to its source and revision
- Hash every file and compare with the publisher's list
- Name where tampering hides in a model folder

Course map: Day 4 of 4, session 1 of 4

#### [day4#model-is-files] A model is a folder of files from somewhere

*From publisher to engine*

1. **Publisher** trains and releases
2. **Hub or mirror** stores and serves copies
3. **Your registry** what the pipeline pulls
4. **Engine** loads it for users

A file can be swapped at each hop: the weights, the configuration, even the licence.

#### [day4#what-can-change] Every file in the folder can change behaviour

*Inside the folder*

- **Weights.** One changed shard (a part of the weights) plants a behaviour that only some inputs trigger.
- **Tokenizer and config.** The tokenizer cuts text into tokens. A changed vocabulary or setting silently changes every answer.
- **Loadable code.** Pickled formats (saved Python objects) can run code when loaded; safetensors stores numbers only.

#### [day4#hash-explained] A hash is a fingerprint of a file's bytes

*A fingerprint*

- **Same bytes, same hash.** On any computer: two parties can compare files without sending them.
- **One byte changed.** A completely different hash, with no pattern that shows where the change is.
- **One way only.** Nobody can rebuild the file from its hash, or in practice make another file with the same hash.

SHA-256, the method used here, gives 64 characters per file. A hash is also called a digest.

#### [day4#provenance-record] Provenance is the record of where a file came from

*Three candidate fallback models*

| Artefact | Publisher | Obtained from | Licence |
| --- | --- | --- | --- |
| `assistant-small-v1` | the operator's ML platform team | the publisher | Apache-2.0 |
| `assistant-small-v1-mirror` | the operator's ML platform team | a third-party mirror | Apache-2.0 |
| `assistant-tiny-q4` | an external research group | the publisher | research use only |

#### [day4#hash-finding] Do the files match the publisher's list?

*Every file of the three, hashed*

```
# file: Lab 4.1 finding
artefact   assistant-small-v1-mirror
file       model-00002-of-00002.safetensors
expected   be1f25b1cc7b4c31...
found      eff1f6fb22ae544a...
decision   do not admit; obtain from the publisher and verify its signature
```

64 bytes of 24,576 differ. A hash proves the bytes differ, not who changed them or why.

#### [day4#pin-revision] A colleague pulls this model next year. Do the same files arrive?

*One model, asked for twice*

- Not by name: a name or a branch such as "main" can point to different files tomorrow
- Pin the model: record its source, its exact revision and every file's hash
- The pipeline downloads that revision only; a new revision needs a new review

#### [day4#verify-at-load] Check the bytes at every hop, not only at download

*Where to check*

- At download: hashes against the publisher's list, as in Lab 4.1
- At admission: the release gate of Session 3
- At load: the serving start-up checks the folder before the engine reads it

A copy changed between two hops fails at the next check.

#### [day4#hash-list-limit] The list sits beside the files on the mirror. Does it help?

*Files and their list*

- No: whoever can change a shard on a mirror can change the list beside it
- The publisher must sign the list
- The key to check it must reach you another way, not from the mirror
- Then a change to any file, or to the list, fails verification

#### [day4#check-hash] The hashes match; is the model safe to admit?

*Checkpoint*

**Question:** Every file of a downloaded model matches the hash list published on the same mirror. What can you conclude?

- A. The files are the publisher's originals
- B. The files match that list, and nothing more until the list is verified
- C. The model may be used commercially
- D. The model will answer as well as the original

#### [day4#lab-4-1] Provenance and the tampered file

Lab 4.1 · 25 min

Trace the provenance of three model artefacts and find the tampered file by its hash.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_1_provenance.ipynb)

- [ ] Read the three provenance records (5 min)
- [ ] Hash every file of each artefact (6 min)
- [ ] Compare with the publisher's list (7 min)
- [ ] Write the finding for the release engineer (7 min)
- [ ] ✱ Stretch: Find which file types can run code when loaded

### Session 2: Signing and verification

#### [day4#s2] Signing and verification

*Session 2*

- Sign a model folder as a manifest of hashed files
- Verify the signature at admission
- Explain what a signature proves and what it does not

Course map: Day 4 of 4, session 2 of 4

#### [day4#signed-manifest] A signature on one list covers every file in the folder

*Model signing*

1. **Hash** every file in the folder
2. **List** the manifest: each file and its digest
3. **Sign** the list, with the publisher's private key
4. **Bundle** list and signature, in one file beside the model

Anyone with the matching public key can check the list, and nobody without the private key can make a new one.

#### [day4#signing-terms] Each name is one layer around the list of hashes

*Four names on the signing path*

| Name | What it is |
| --- | --- |
| in-toto statement | a standard record that names the files and their digests |
| DSSE (Dead Simple Signing Envelope) | the wrapper that carries the statement and its signature |
| Sigstore bundle | one file with the envelope and what a verifier needs to check it |
| OpenSSF Model Signing | the library and format that sign a whole model folder this way |

#### [day4#key-or-keyless] Sign with a key you guard, or keylessly with an identity

*Two ways to sign*

- **A key.** A private and a public key. Verification needs the public key from a trusted channel. The lab uses this: no account, no network.
- **Keyless (Sigstore).** A short-lived certificate for a sign-in identity, recorded in a public log. Verification names the identity and its provider.

#### [day4#sign-code] Two lines sign; two lines verify

*In code*

```
# file: Lab 4.2
model_signing.signing.Config().use_elliptic_key_signer(
    private_key="key.priv").sign(model, "model.sig")

model_signing.verifying.Config().use_elliptic_key_verifier(
    public_key="key.pub").verify(model, "model.sig")   # raises on failure
```

#### [day4#verify-results] What does the verifier say?

*Three checks*

| Check | Result |
| --- | --- |
| signed folder, signer's public key | verified |
| `tokenizer.json` with one number changed | signature mismatch: hash mismatch for tokenizer.json |
| original folder, a different public key | key mismatch |

#### [day4#key-custody] Guard the release key like access to production

*The release key*

- The private key lives in a hardware module or the cloud's key service, never in a repository
- Only the release pipeline can sign with it; nobody can export it
- Every signature is logged: which folder, which pipeline run, and when

#### [day4#key-rotation] Plan for a leaked key before one leaks

*Losing a key*

- The pipeline trusts a short list of public keys, each with a start and an end date
- Rotate on a schedule: new releases are signed with a new key
- If a key leaks, remove it from the list at once
- Then re-sign every model still in service, after checking its files against their recorded hashes

#### [day4#what-signature-proves] The signature is valid. What has been proved?

*Limits*

- **Proved:** every file is what the key holder signed
- **Not proved:** that the model is good, safe or free of planted behaviour
- **Not proved:** that you may use it: licences are a separate rule

- **Where the key comes from.** The pipeline holds the trusted public key. A key shipped beside the model can be replaced with the model.

#### [day4#check-signature] The signature verifies

*Checkpoint*

**Question:** A model folder and its signature bundle both came from a partner's file share, along with the public key to check them. The signature verifies. What has been shown?

- A. The partner released these exact files
- B. The model contains no planted behaviour
- C. Only that the files match whoever holds that key, which could be anyone with access to the share
- D. The postal operator may deploy it in production

#### [day4#lab-4-2] Sign and verify a model folder

Lab 4.2 · 25 min

Sign a manifest of model files with a key, verify it, and show that a changed file fails verification.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_2_signing.ipynb)

- [ ] Generate a key pair (3 min)
- [ ] Sign the model folder (6 min)
- [ ] Read the signed statement (5 min)
- [ ] Verify, change one file, verify again (7 min)
- [ ] Verify against the wrong key (4 min)
- [ ] ✱ Stretch: Sign only the files the engine loads and say what that leaves out

### Session 3: Bills of materials and admission

#### [day4#s3] Bills of materials and admission

*Session 3*

- Write a CycloneDX ML-BOM for a model
- Write an admission policy with logged reasons
- Run the gate on valid, tampered and unlicensed artefacts

Course map: Day 4 of 4, session 3 of 4

#### [day4#ml-bom] A bill of materials (BOM) says what the release contains

*What is inside?*

```
# file: assistant-small-v1.cdx.json (Lab 4.3)
"components": [{
  "type": "machine-learning-model", "name": "assistant-small-v1",
  "publisher": "the operator's ML platform team",
  "licenses": [{"license": {"id": "Apache-2.0"}}],
  "modelCard": {"modelParameters": {"task": "text-generation"}},
  "components": [{"type": "file", "name": "model-00001-of-00002.safetensors",
                  "hashes": [{"alg": "SHA-256", "content": "750bb039..."}]}]
}]
```

The format is CycloneDX, an open standard; its machine learning profile (ML-BOM) adds the model card.

Each file hash in the BOM must equal the digest in the signed manifest.

#### [day4#admission-rules] The admission gate has four rules, and all must pass

*Who may enter production*

1. The signature verifies with the release key the pipeline holds
2. The bill of materials validates, and its hashes equal the signed digests
3. The licence is on the allow list: the licences your organisation accepts (here Apache-2.0, MIT)
4. No file format that runs code when loaded

#### [day4#licence-gate] A licence is a rule the gate checks, not a note in a document

*Licences*

- A research-only licence forbids use in a production service, however good the model is
- Apache-2.0 and MIT allow commercial use with notice; other model licences limit the use or the users
- Legal decides the allow list once; the gate reads the licence from the bill of materials on every release

A licence breach found after launch means withdrawing the model, not fixing it.

#### [day4#gate-run] Which rule stops which candidate?

*The pipeline run*

| Artefact | Signature | Bill of materials | Licence | Decision |
| --- | --- | --- | --- | --- |
| assistant-small-v1 | verified | matches | Apache-2.0 | admit |
| assistant-small-v1-mirror | mismatch | shard 2 differs | Apache-2.0 | reject |
| assistant-tiny-q4 | verified | matches | research only | reject |

#### [day4#cluster-admission] The cluster refuses any pod the gate did not admit

*In the cluster*

```
# file: release/kyverno-model-admission.yaml
kind: ValidatingPolicy
spec:
  validationActions: [Deny]
  validations:
  - expression: >-
      has(object.metadata.annotations) &&
      "models.example/signature" in object.metadata.annotations &&
      object.metadata.annotations["models.example/signature"] == "verified"
  # the same form for the bill of materials and the licence
```

#### [day4#bom-with-release] Keep the bill of materials with the release record

*Keeping the records*

- Store the BOM, the signature bundle and the gate log under the release's version
- An incident review can then say which files were serving at each minute
- When a component turns out faulty, or its licence changes, search the BOMs for every release that uses it

#### [day4#gate-fails-closed] The verifier crashes during a release. Admit or reject?

*When the gate breaks*

- Reject, with that reason: the gate fails closed, so no verdict means no admission
- An emergency override needs two roles to approve, and is logged and reviewed
- Start in audit mode: log what the gate would refuse for a week, then enforce

#### [day4#classification-note] The model's records are classified data too

*Data governance*

- Admission logs and bills of materials name suppliers, versions and keys: classify them before sharing
- Telemetry with answers can hold personal data: it inherits the answers' classification
- Where the release key and the model store live is a cloud control to review

#### [day4#check-admission] Which artefact does the gate admit?

*Checkpoint*

**Question:** Four candidate models for the fallback mode. The postal operator's allow list is Apache-2.0 and MIT. Which one passes all four rules?

- A. Apache-2.0, signature mismatch on one shard
- B. Research-only licence, signature verified
- C. MIT, signature verified, safetensors files, BOM hashes match
- D. Apache-2.0, signature verified, weights in a pickled .bin file

#### [day4#lab-4-3] Bill of materials and admission gate

Lab 4.3 · 25 min

Write a bill of materials for the valid artefact and a policy that rejects unsigned, tampered or unlicensed models, then run the gate on all three with logs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_3_bom_admission.ipynb)

- [ ] Write the ML-BOM and validate it (8 min)
- [ ] Write the admission rules (7 min)
- [ ] Run the gate on the three artefacts (6 min)
- [ ] Read the logs as the auditor would (4 min)
- [ ] ✱ Stretch: Map each rule to the supplied Kyverno policy

### Session 4: Production readiness reviews

#### [day4#s4] Production readiness reviews

*Session 4*

- Apply a readiness checklist to another team's evidence
- Rank findings by likelihood and impact
- Set a launch decision with dated conditions

Course map: Day 4 of 4, session 4 of 4

#### [day4#readiness-review] A readiness review decides whether another team's service may launch

*Before launch*

- **Evidence.** Measured results, not claims: curves, logs, replays, drills.
- **Ranking.** Findings ordered by risk to users and to the organisation.
- **Decision.** Launch, launch with dated conditions, or not yet, and what would change it.

#### [day4#checklist-areas] Thirteen items in six areas: this week, as questions

*The checklist*

| Area | The question |
| --- | --- |
| Objectives | Per language, with burn-rate alerts? |
| Capacity | Load-tested to the busiest hour, with admission limits and a lost zone survived? |
| Degradation | Modes tested under faults, and disclosed? |
| Incidents | Roles, a decision log, the breach procedure? |
| Release | Releases decided on the remaining budget; a canary with a quality gate; a tested rollback? |
| Integrity | A verified signature and a bill of materials? |

#### [day4#read-the-claim] How would you mark this claim?

*Delivery-estimate assistant*

**Delivery-estimate team:** Objectives for availability and first-token time: **met**. 95% under 2 s to first token.

**Reviewer:** The postal operator's standard is 1.5 s. Partial.

Read every claim: "met" is the team's word, not the review's.

#### [day4#risk-arithmetic] Risk = likelihood × impact × gap

*Scoring findings*

| Finding | Likelihood | Impact | Gap | Risk |
| --- | --- | --- | --- | --- |
| Load test only at the average hour | 4 | 4 | 1 (missing) | 16 |
| Quality objective on English only | 4 | 5 | 0.5 (partial) | 10 |

Likelihood and impact run from 1 to 5; the gap is 1 when missing, 0.5 when partial, 0 when met.

> **The rule.** A missing item with impact 5 blocks the launch; any other with risk 8 or more becomes a dated condition.

#### [day4#ranked-findings] Which finding decides the launch?

*The five largest, ranked*

| Finding | Status | Impact | Risk |
| --- | --- | --- | --- |
| Load test only at the average hour (2.1 a second; the busiest was 6.4) | missing | 4 | 16 |
| Weights from a third-party mirror, unsigned | missing | 5 | 15 |
| Quality objective on English samples only | partial | 5 | 10 |
| Runbook (the on-call instructions) without roles or a decision log | missing | 3 | 9 |
| Quality alert on a daily average | partial | 4 | 8 |

The unsigned weights: the only missing item with impact 5, although not the highest score.

#### [day4#launch-decision] Not yet: an unsigned model blocks the launch

*The decision*

- **Blocking.** The model signature. Nobody can show the weights are the publisher's, and Lab 4.1 found a tampered mirror.
- **Launch conditions.** Busiest-hour load test and per-language quality within 14 days; runbook and quality alerts within 30, each with its proof.

#### [day4#capstone-kickoff] Your capstone is this review, on a real or supplied service, with measured evidence

*The capstone*

- A peer's service, or the supplied release pack for version 2.7 of the parcel assistant (`labs/capstone/`)
- Objectives, capacity, degradation, an incident drill, release integrity, a decision
- A public GitHub repository; a 10-minute defence with 5 minutes of panel questions
- During the questions, the panel injects a fault and you diagnose it live

#### [day4#check-launch] Which launch decision?

*Checkpoint*

**Question:** A service has every item met except two partial ones: its canary gates on latency only, and its fallback was never tested under a provider failure. Both have likelihood 4 and impact 4, so each scores a risk of 8. What do you decide under the postal operator's rule?

- A. Do not launch until both are fixed
- B. Launch with two dated conditions, each with the evidence that proves it
- C. Launch without conditions
- D. Ask the team to rerun their own checklist

#### [day4#lab-4-4] Readiness review of the delivery-estimate assistant

Lab 4.4 · 25 min

Apply the readiness checklist to the cross-border team's delivery-estimate assistant and rank the findings by risk.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_4_readiness_review.ipynb)

- [ ] Read the checklist and the evidence pack (5 min)
- [ ] Score each item from the evidence (7 min)
- [ ] Rank the findings by risk (6 min)
- [ ] Launch decision and conditions (7 min)
- [ ] ✱ Stretch: Choose the capstone service and the first three items you will test

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Hash what you received.** Against a list you can trust.
- **Verify before admission.** Signature, bill of materials, licence, format: all logged.
- **Review by risk.** Evidence over claims; a decision with dated, provable conditions.

#### [day4#next] Capstone day: the readiness review before the panel

*Next*

- Bring your repository, its logs and a running service (or the simulator) for the live fault
- Ten minutes of review, then five of questions with the live fault
