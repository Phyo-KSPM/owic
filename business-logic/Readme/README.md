# Business Logic Specification

**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Version:** 1.0

---

## Table of Contents

- [Overview](#overview)
- [Domain Model](#domain-model)
- [Application State Machine](#application-state-machine)
- [Workflow Orchestration](#workflow-orchestration)
- [Verification Engine](#verification-engine)
- [Document Validation Rules](#document-validation-rules)
- [Quota Management Logic](#quota-management-logic)
- [Training (LMS) Logic](#training-lms-logic)
- [Payment Logic](#payment-logic)
- [Digital Pass Issuance Logic](#digital-pass-issuance-logic)
- [Revocation Logic](#revocation-logic)
- [Mobile Verification Logic](#mobile-verification-logic)
- [Notification Rules](#notification-rules)
- [SLA & Escalation](#sla--escalation)
- [Fraud Detection Rules](#fraud-detection-rules)
- [Policy Configuration](#policy-configuration)

---

## Overview

Business Logic layer သည် d-OWIC ၏ **လုပ်ငန်းစည်းမျဉ်းများ** နှင့် **workflow rules** အားလုံးကို သတ်မှတ်သည်။ UI နှင့် database ကြား ရှိသော application service layer တွင် implement လုပ်သည်。

**မြန်မာဘာသာ:** ဘယ်အချိန်မှာ ဘယ် gate ကို ဖြတ်သန်းရမလဲ၊ ဘယ် validation ကို ဘယ်အဆင့်မှာ စစ်ရမလဲ ဆိုတာ ဤ document မှာ အသေးစိတ် ဖော်ပြထားသည်။

---

## Domain Model

### Core Entities & Relationships

```
Worker (1) ──── (N) Application (N) ──── (1) JobOrder (N) ──── (1) Agency
                      │
                      ├── (N) Document
                      ├── (N) VerificationResult
                      ├── (N) TrainingProgress
                      ├── (0..1) Payment
                      └── (0..1) OwicPass
```

### Entity Lifecycle Ownership

| Entity | Created By | State Changed By |
|--------|------------|----------------|
| Worker | Self-registration | Worker, Admin |
| Application | Worker | Worker, Agency, System, Admin |
| Job Order | Agency | Agency, Admin |
| Document | Worker/Agency | System (OCR), Agency, Admin |
| Payment | System (on gate) | Payment Gateway webhook |
| OWIC Pass | System (on approval) | Admin (revoke) |

---

## Application State Machine

### States & Transitions

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> submitted: worker.submit()
    submitted --> agency_verification: auto
    agency_verification --> agency_approved: agency.approve()
    agency_verification --> agency_rejected: agency.reject()
    agency_rejected --> draft: worker.resubmit()
    agency_approved --> ministry_review: auto
    ministry_review --> assessment_running: officer.startReview()
    assessment_running --> training_required: allChecksPass()
    assessment_running --> rejected: officer.reject()
    training_required --> payment_pending: training.complete()
    payment_pending --> approved: payment.success()
    approved --> pass_issued: pass.generate()
    ministry_review --> rejected: officer.reject()
    draft --> withdrawn: worker.withdraw()
    submitted --> withdrawn: worker.withdraw()
```

### Transition Guards

| Transition | Guard Conditions |
|------------|------------------|
| `draft → submitted` | All required docs uploaded; job order linked; worker has no other active application |
| `submitted → agency_verification` | Application data valid |
| `agency_approved → ministry_review` | Agency license active; quota reserved |
| `assessment_running → training_required` | All automated checks pass OR officer override with justification |
| `training_required → payment_pending` | All mandatory modules passed |
| `payment_pending → approved` | Full payment received |
| `approved → pass_issued` | Biometrics complete; HSM signing success |

### Forbidden Transitions

- Cannot skip `agency_verification` (no direct to ministry)
- Cannot go `payment_pending → pass_issued` without `approved`
- Cannot re-open `rejected` application — must create new or appeal workflow
- `pass_issued` is terminal (renewal = new application)

---

## Workflow Orchestration

### End-to-End Pipeline

```
┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
│ Worker   │──►│ Agency   │──►│ Ministry │──►│ Auto     │──►│ Training │
│ Submit   │   │ Verify   │   │ Review   │   │ Verify   │   │ + Pay    │
└──────────┘   └──────────┘   └──────────┘   └──────────┘   └────┬─────┘
                                                                    │
                                                              ┌─────▼─────┐
                                                              │ Pass Issue│
                                                              └───────────┘
```

### Event-Driven Actions

| Event | Triggered Actions |
|-------|-------------------|
| `ApplicationSubmitted` | Notify agency; reserve quota slot; start SLA timer |
| `AgencyApproved` | Add to ministry queue; notify worker |
| `AgencyRejected` | Release quota slot; notify worker with reason |
| `MinistryApproved` | Queue pass generation job |
| `MinistryRejected` | Release quota; notify worker; log audit |
| `PaymentCompleted` | Update status; trigger pass generation if all gates pass |
| `PassIssued` | Notify worker; add to mobile sync registry |
| `PassRevoked` | Push revocation sync; notify worker; flag scan alerts |

---

## Verification Engine

### Automated Checks (Run on `assessment_running`)

| Check ID | Logic | Pass | Fail Action |
|----------|-------|------|-------------|
| `CHK_AGENCY_LICENSE` | `agency.status === 'active' && license_expiry > today` | Continue | Block + notify |
| `CHK_JOB_QUOTA` | `job_order.positions_pending < positions_total` | Continue | Block |
| `CHK_PASSPORT` | Immigration API: passport valid, name match | Continue | Flag for officer |
| `CHK_PASSPORT_EXPIRY` | `passport_expiry > today + 6 months` | Continue | Fail |
| `CHK_MEDICAL_FRESH` | `medical_doc.date > today - 90 days` | Continue | Request re-upload |
| `CHK_REMITTANCE` | Central Bank API: remittance rate compliant | Continue | Worker action required |
| `CHK_TAX` | Tax gateway: no outstanding tax OR paid in this flow | Continue | Redirect to payment |
| `CHK_DUPLICATE` | No other active application for same passport | Continue | Fraud flag |
| `CHK_OCR_CONFIDENCE` | All fields > 80% confidence OR officer confirmed | Continue | Officer review |

### Verification Execution

```typescript
async function runVerificationEngine(applicationId: string) {
  const checks = [
    checkAgencyLicense,
    checkJobQuota,
    checkPassportValidity,
    checkPassportExpiry,
    checkMedicalFreshness,
    checkRemittance,
    checkTaxStatus,
    checkDuplicateApplication,
    checkOcrConfidence,
  ];

  for (const check of checks) {
    const result = await check(applicationId);
    await saveVerificationResult(applicationId, result);
    if (result.status === 'fail' && result.blocking) {
      await notifyStakeholders(applicationId, result);
    }
  }

  const allPassed = await allBlockingChecksPassed(applicationId);
  if (allPassed) {
    await transitionStatus(applicationId, 'training_required');
  }
}
```

### Remittance Compliance Logic

```
Required remittance rate = config[destination_country].remittance_rate  // e.g. 25%
Worker declared salary = job_order.salary_amount
Required annual remittance = salary * 12 * rate

IF bank_api.verified_remittance(worker, period=12months) >= required:
  PASS
ELSE IF manual_proof_uploaded AND officer_approved:
  PASS (with audit)
ELSE:
  FAIL → worker must link bank or upload proof
```

---

## Document Validation Rules

### Required Documents by Application Type

| Document | New Application | Renewal |
|----------|-----------------|---------|
| Passport | Required | Required |
| Employment Contract | Required | Required |
| Visa / Work Permit | Required | If applicable |
| Medical Report | Required (< 90 days) | Required (< 90 days) |
| Agency Letter | Auto-generated preferred | Auto-generated |
| Remittance Proof | If auto-check fails | If auto-check fails |

### File Validation

| Rule | Value |
|------|-------|
| Max file size | 10 MB per file |
| Allowed types | PDF, JPG, PNG |
| Max versions | 5 per document type |
| Virus scan | Must pass before OCR |
| OCR trigger | Automatic on clean upload |

### Document Approval Chain

```
Uploaded → Virus Scan → OCR → Auto-Verify Rules
  → [Pass] Auto-Verified
  → [Fail] Pending Agency/Admin Review
  → Agency/Admin: Accept | Reject | Needs Clarification
```

---

## Quota Management Logic

### Quota Reservation

```
ON application.submitted:
  IF job_order.available_slots > 0:
    job_order.positions_pending += 1
    RESERVE slot
  ELSE:
    REJECT submission with QUOTA_EXCEEDED

ON application.rejected OR application.withdrawn:
  job_order.positions_pending -= 1
  RELEASE slot

ON pass_issued:
  job_order.positions_pending -= 1
  job_order.positions_filled += 1
  CONSUME slot
```

### Quota Hierarchy

1. Check **job order** level quota first
2. Check **per-destination** agency quota
3. Check **agency total** quota
4. All three must have available slots

---

## Training (LMS) Logic

### Completion Rules

```
FOR EACH module WHERE is_mandatory = true:
  REQUIRE watch_progress >= 95%
  REQUIRE quiz_score >= passing_score (default 70%)
  REQUIRE quiz_attempts <= max_attempts (default 3)

IF all mandatory modules passed:
  application.training_complete = true
  IF application.status == 'training_required':
    TRANSITION to 'payment_pending'
```

### Anti-Skip Logic

- Video progress tracked via heartbeat every 10 seconds
- Cannot mark complete if `watched_seconds < video_duration * 0.95`
- Quiz randomized question order
- Cooldown 24 hours after 3 failed attempts

---

## Payment Logic

### Fee Calculation

```typescript
function calculateFees(application: Application): FeeBreakdown {
  const dest = application.destination_country;
  return {
    processingFee: config.get(`fee.processing.${dest}`),
    incomeTax: calculateTax(application.worker, dest),
    welfareFund: config.get('fee.welfare'),
    trainingFee: config.get('fee.training') || 0,
    total: sum above
  };
}
```

### Payment Flow Rules

1. Fees calculated at transition to `payment_pending`
2. Payment session expires after 30 minutes
3. Webhook idempotency via `idempotency_key`
4. Partial payment NOT allowed — must pay full amount
5. On `payment.success`:
   - Update payment status
   - Generate receipt
   - If all gates pass → transition to `approved` → queue pass generation
6. On `payment.failed`:
   - Notify worker
   - Allow retry (max 5 attempts per 24 hours)

### Treasury Routing

| Fee Type | Treasury Account |
|----------|------------------|
| Processing fee | Ministry account A |
| Income tax | Tax treasury account |
| Welfare fund | Welfare fund account |

---

## Digital Pass Issuance Logic

### Pre-Issuance Gate Check

```typescript
function canIssuePass(application: Application): boolean {
  return (
    application.status === 'approved' &&
    allDocumentsApproved(application) &&
    allVerificationChecksPassed(application) &&
    trainingComplete(application) &&
    paymentPaid(application) &&
    biometricsComplete(application) &&
    !hasActiveFraudFlags(application)
  );
}
```

### Issuance Process

1. Generate unique `owic_id` = `OWIC-{year}-{sequential}`
2. Build QR payload JSON
3. Sign payload with Ministry private key (HSM)
4. Generate PDF from template
5. Store pass record with status `valid`
6. Transition application to `pass_issued`
7. Emit `PassIssued` event
8. Queue mobile sync registry update

### OWIC ID Format

`OWIC-2026-00012345` (year + 8-digit sequential)

### Pass Validity

- Default validity: 2 years from issue date
- Expiry job runs daily: `status = expired` where `expiry_date < today`

---

## Revocation Logic

### Revocation Triggers

| Trigger | Initiated By |
|---------|--------------|
| Fraud confirmed | Fraud officer |
| Identity mismatch at airport | Immigration officer flag |
| Worker report lost/compromised | Worker request + admin approval |
| Agency license revoked | System cascade |
| Admin manual revoke | Ministry director |

### Revocation Process

1. Set `owic_passes.status = 'revoked'`
2. Set `revoked_at`, `revoked_by`, `revocation_reason`
3. Append audit log
4. **Priority** queue: push to mobile revocation sync (< 5 min SLA)
5. Notify worker via SMS + in-app
6. If worker at airport: scan returns REVOKED immediately after sync

### Re-Issue Rules

- Revoked pass cannot be un-revoked
- Worker must submit new application (type: renewal)
- Previous revocation reason reviewed by officer

---

## Mobile Verification Logic

### Verification Decision Tree

```
SCAN QR
  │
  ├─ Signature invalid? → FORGED (stop)
  │
  ├─ Expiry date passed? → EXPIRED (stop)
  │
  ├─ In revocation list? → REVOKED (stop)
  │
  ├─ Online available?
  │    ├─ Yes → Query central registry
  │    │    ├─ Not found → NOT_FOUND
  │    │    └─ Found + valid → VALID
  │    └─ No → Check offline cache
  │         ├─ In cache + not revoked → OFFLINE_CACHED
  │         └─ Not in cache → OFFLINE_UNKNOWN
  │
  └─ LOG scan result (mandatory)
```

### Offline Cache Rules

- Cache refreshed every 15 minutes when online
- Revocation list refreshed with priority
- Pass registry delta sync daily + on-demand
- Cache stale > 1 hour → show warning banner to officer

---

## Notification Rules

| Event | Worker | Agency | Admin | Channel |
|-------|--------|--------|-------|---------|
| Application submitted | — | ✓ | — | In-app |
| Agency approved | ✓ | — | — | SMS + in-app |
| Agency rejected | ✓ | — | — | SMS + in-app |
| Document rejected | ✓ | — | — | In-app |
| Training reminder (48h) | ✓ | — | — | SMS |
| Payment success | ✓ | — | — | SMS + email |
| Pass issued | ✓ | — | — | SMS + in-app |
| Pass expiring (30d, 7d) | ✓ | — | — | SMS |
| Pass revoked | ✓ | — | ✓ | SMS |
| SLA overdue (agency) | — | ✓ | ✓ | In-app |
| Fraud flag raised | — | — | ✓ | In-app + email |

---

## SLA & Escalation

| Stage | SLA | Escalation |
|-------|-----|------------|
| Agency verification | 48 hours | Reminder at 24h; escalate to agency admin at 48h |
| Ministry review | 24 hours | Supervisor alert at 24h; director at 48h |
| Pass issuance (after approval) | 1 hour | Auto-retry; alert sysadmin |
| Revocation sync to devices | 5 minutes | Priority queue; alert if failed |
| Payment webhook processing | 30 seconds | Retry 3x; manual reconcile |

### Priority Queue Logic

```
priority_score =
  (flight_date within 7 days ? 100 : 0) +
  (waiting_hours * 2) +
  (sla_breached ? 50 : 0)
ORDER BY priority_score DESC
```

---

## Fraud Detection Rules

| Rule ID | Condition | Action |
|---------|-----------|--------|
| `FRD_001` | Same passport on 2+ active applications | Block + fraud flag |
| `FRD_002` | OCR name vs registered name Levenshtein > 3 | Officer review |
| `FRD_003` | Agency letter hash not in registry | Block + fraud flag |
| `FRD_004` | > 10 applications same IP in 1 hour | Rate limit + flag |
| `FRD_005` | Document metadata shows editing software | Officer review |
| `FRD_006` | Same OWIC scanned at 2 locations < 30 min | Alert supervisor |
| `FRD_007` | Blacklisted worker/agency match | Block immediately |

---

## Policy Configuration

Configurable via Admin Console `system_config` table:

| Key | Default | Description |
|-----|---------|-------------|
| `passport.min_validity_months` | 6 | Minimum passport validity |
| `medical.max_age_days` | 90 | Medical report freshness |
| `training.passing_score` | 70 | Quiz pass percentage |
| `training.max_attempts` | 3 | Quiz retries |
| `sla.agency_hours` | 48 | Agency verification SLA |
| `sla.ministry_hours` | 24 | Ministry review SLA |
| `pass.validity_years` | 2 | OWIC pass validity |
| `payment.session_timeout_minutes` | 30 | Payment session expiry |
| `remittance.rate.TH` | 0.25 | Thailand remittance requirement |
| `fee.processing.TH` | 50000 | Processing fee MMK |

---

## Related Documentation

- [Database Design](../database/Readme/README.md)
- [Backend API](../backend/Readme/README.md)
- [Core Modules](../../core-modules/)
- [Citizen Portal](../../core-modules/citizen-portal/Readme/README.md)

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
