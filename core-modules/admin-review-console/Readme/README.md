# Admin Review Console

**Module:** Admin Review Console (ဝန်ထမ်း စီမံခန့်ခွဲမှု Console)  
**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Primary Users:** Ministry of Labour officers, supervisors, system administrators

---

## Table of Contents

- [Module Purpose](#module-purpose)
- [Target Users & Roles](#target-users--roles)
- [Functional Scope](#functional-scope)
- [Application Review Workflow](#application-review-workflow)
- [Document Review Tools](#document-review-tools)
- [Approval & Rejection](#approval--rejection)
- [Agency Management (Admin)](#agency-management-admin)
- [Digital Pass Issuance Control](#digital-pass-issuance-control)
- [Audit Logging](#audit-logging)
- [Reporting & Analytics](#reporting--analytics)
- [System Configuration](#system-configuration)
- [Fraud Detection & Investigation](#fraud-detection--investigation)
- [Integrations](#integrations)
- [Business Rules](#business-rules)
- [Non-Functional Requirements](#non-functional-requirements)

---

## Module Purpose

Admin Review Console သည် **Ministry of Labour ဝန်ထမ်းများ** အတွက် d-OWIC စနစ် တစ်ခုလုံးကို စီမံခန့်ခွဲရန်၊ လျှောက်လွှာများ စစ်ဆေးအတည်ပြုရန်၊ audit နှင့် compliance ကို ထိန်းသိမ်းရန် ရည်ရွယ်သော **ဗဟို စီမံခန့်ခွဲမှု platform** ဖြစ်သည်။

ဤ module သည် —

- Agency verification ပြီးသော လျှောက်လွှာများကို Ministry officer များ review လုပ်ခြင်း
- Application approve / reject / request resubmission
- Digital OWIC pass ထုတ်ပေးမှု အတည်ပြုခြင်း
- Agency license နှင့် quota စီမံခန့်ခွဲခြင်း
- Strict audit trail — ဘ officer က ဘယ် worker data ကို ဘယ်အချိန် ကြည့်ရှု/အတည်ပြုလဲ မှတ်တမ်းတင်

**မြန်မာဘာသာ အကျဉ်းချုပ်:** အလုပ်သမား ဒေတာလုံခြုံရေးနှင့် government accountability ကို RBAC နှင့် audit log ဖြင့် ထိန်းသိမ်းသော Ministry ဗဟို console ဖြစ်သည်။

---

## Target Users & Roles

### Role Hierarchy (RBAC)

| Role | Permissions |
|------|-------------|
| **System Administrator** | Full system config, user management, integration settings |
| **Ministry Director** | All reports, policy config, override approvals |
| **Review Officer** | Application review, approve/reject, document verification |
| **Verification Officer** | Document-focused review (subset of Review Officer) |
| **Agency Compliance Officer** | Agency license management, quota allocation, audits |
| **Fraud Investigation Officer** | Flagged case investigation, pass revocation |
| **Helpdesk Operator** | View application status, assist workers (read-only PII) |
| **Auditor (Read-Only)** | Full audit log access, no modification rights |

### Access Principles

- **Least Privilege:** Officers see only data required for their role
- **Separation of Duties:** Reviewer cannot approve own submissions
- **MFA Required:** All Ministry accounts require multi-factor authentication
- **Session Logging:** Login/logout, IP address, device recorded

---

## Functional Scope

```
┌────────────────────────────────────────────────────────────────┐
│                   Admin Review Console                          │
├──────────────┬──────────────┬──────────────┬───────────────────┤
│  Application │  Document    │  Agency Mgmt │  Pass Issuance    │
│  Review      │  Review      │              │  Control          │
├──────────────┼──────────────┼──────────────┼───────────────────┤
│  Audit Logs  │  Reports     │  Fraud Cases │  System Config    │
├──────────────┴──────────────┴──────────────┴───────────────────┤
│              Verification Engine Monitoring                       │
└────────────────────────────────────────────────────────────────┘
```

---

## Application Review Workflow

### Review Queue

Applications enter Ministry queue after **Agency Verification** is complete.

```
Agency Approved → Ministry Review Queue → Officer Assigned
  → Document Review → Automated Assessment Review
  → Officer Decision → Approved / Rejected / Resubmission
  → (If Approved) → Digital Pass Issuance Queue
```

### Queue Management

| Feature | Description |
|---------|-------------|
| **Work Queue** | Prioritized list of pending applications |
| **Auto-Assignment** | Round-robin or workload-based officer assignment |
| **Manual Assignment** | Supervisor assigns specific cases |
| **Priority Flags** | Urgent (flight date near), standard, bulk |
| **SLA Tracking** | Time in queue, overdue alerts |
| **Bulk Actions** | Batch approve low-risk pre-verified applications (policy-gated) |

### Application Review Screen

Officer သည် တစ်မျက်နှာတည်းတွင် မြင်ရသည်:

- Worker profile and application summary
- All uploaded documents (viewer with zoom, annotation)
- OCR-extracted data vs manual entry comparison
- Agency verification record (who approved, when)
- Automated assessment results (pass/fail per check)
- Training completion status
- Payment status
- Biometric status
- Full application timeline
- Previous OWIC history (if renewal)

### Review Actions

| Action | Effect |
|--------|--------|
| **Approve** | Move to digital pass issuance queue |
| **Reject** | Application closed; worker notified with reason |
| **Request Resubmission** | Specific documents flagged; returned to worker |
| **Escalate** | Forward to supervisor or fraud investigation |
| **Add Internal Note** | Officer comment (not visible to worker) |
| **Add Worker-Visible Comment** | Instruction visible in Citizen Portal |

---

## Document Review Tools

### Document Viewer

- Side-by-side document comparison (e.g., passport vs OCR data)
- Annotation and highlighting for internal review
- Version history — compare re-uploaded documents
- Tamper detection indicators (metadata analysis)

### Verification Aids

| Tool | Function |
|------|----------|
| **OCR Confidence Score** | Highlight low-confidence extracted fields |
| **Passport DB Lookup** | One-click Immigration database check |
| **Agency Registry Lookup** | Verify agency license in real-time |
| **Duplicate Detection** | Flag same passport on multiple active applications |
| **Document Expiry Check** | Auto-flag expired medical/passport |

### Document Decision per Item

| Decision | Result |
|----------|--------|
| Accepted | Document marked approved |
| Rejected | Worker must re-upload with officer comment |
| Needs Clarification | Request additional supporting document |

---

## Approval & Rejection

### Approval Criteria Checklist

Officer confirms (system pre-validates where possible):

- [ ] Identity verified against Immigration database
- [ ] All required documents accepted
- [ ] Agency verification complete and valid
- [ ] Automated assessment checks passed (or exceptions documented)
- [ ] Pre-departure training completed
- [ ] All payments received
- [ ] Biometrics captured or e-ID linked
- [ ] No fraud flags active

### Rejection Reasons (Standardized)

| Code | Reason |
|------|--------|
| `DOC_INVALID` | Invalid or fraudulent document |
| `DOC_EXPIRED` | Document past validity period |
| `IDENTITY_MISMATCH` | Identity data inconsistency |
| `AGENCY_INVALID` | Agency license or job order issue |
| `QUOTA_EXCEEDED` | Job quota no longer available |
| `REMITTANCE_FAIL` | Remittance compliance not met |
| `TAX_UNPAID` | Tax payment incomplete |
| `FRAUD_SUSPECTED` | Referred to investigation |
| `OTHER` | Free-text explanation required |

### Exception Handling

- Supervisor override for edge cases (logged with justification)
- Conditional approval with post-departure follow-up (policy-defined)
- Appeal workflow — worker submits appeal; assigned to different officer

---

## Agency Management (Admin)

### Agency Account Administration

| Function | Description |
|----------|-------------|
| **Approve New Agencies** | Onboard agency dashboard accounts |
| **License Management** | Set license expiry, renew, suspend, revoke |
| **Quota Allocation** | Assign per-destination worker quotas |
| **Compliance Monitoring** | View agency compliance scores and SLA |
| **Audit Requests** | Request document submission from agencies |
| **Suspension** | Immediate block on new job orders and verifications |

### Job Order Oversight

- View all published job orders nationwide
- Flag suspicious job orders for investigation
- Force-close job orders (fraud, employer withdrawal)
- Amend quota on specific job orders

---

## Digital Pass Issuance Control

### Issuance Queue

Approved applications enter automated issuance pipeline:

1. System validates all gates (documents, training, payment, biometrics)
2. Generate unique OWIC ID
3. Sign QR code with Ministry private key
4. Generate PDF and wallet-format pass
5. Notify worker via Citizen Portal
6. Record issuance in central registry

### Manual Controls

| Control | Use Case |
|---------|----------|
| **Hold Issuance** | Investigation pending |
| **Revoke Pass** | Fraud discovered post-issuance |
| **Re-issue Pass** | Data correction, lost pass |
| **Extend Expiry** | Policy exception |
| **Bulk Issuance** | Pilot phase batch processing |

### Pass Registry

- Search all issued passes by OWIC ID, passport, name, date
- View pass status: Valid / Expired / Revoked / Suspended
- Revocation immediately propagates to Mobile Verification App sync

---

## Audit Logging

### Logged Events

Every sensitive action recorded immutably:

| Event Category | Examples |
|----------------|----------|
| **Authentication** | Login, logout, failed login, MFA events |
| **Data Access** | Officer viewed worker PII, downloaded document |
| **Review Actions** | Approve, reject, resubmission request |
| **Pass Actions** | Issued, revoked, re-issued |
| **Agency Actions** | License changed, quota adjusted, suspended |
| **System Config** | Policy change, fee update, integration toggle |
| **Export** | Report downloaded, data exported |

### Audit Log Fields

```
Timestamp | Officer ID | Role | Action | Resource Type | Resource ID
| IP Address | Device | Before State | After State | Justification (if override)
```

### Audit Features

- Search and filter by officer, date, action type, worker ID
- Export audit logs for compliance reviews
- Retention per government data retention policy
- Tamper-evident log storage (append-only)
- Auditor role: read-only access to full audit trail

---

## Reporting & Analytics

### Operational Dashboards

| Dashboard | Metrics |
|-----------|---------|
| **Application Volume** | Daily/weekly/monthly submissions |
| **Processing Time** | Average time per workflow stage |
| **Approval Rate** | Approved vs rejected vs pending |
| **Officer Workload** | Cases per officer, SLA compliance |
| **Revenue** | Fees, tax, welfare fund collections |
| **Remittance Compliance** | Pass/fail rates by destination |
| **Agency Performance** | Verification SLA, rejection rates |
| **Fraud Alerts** | Open investigations, confirmed cases |

### Strategic Reports

- Migrant worker departure statistics by destination country
- Remittance monitoring summary for Central Bank liaison
- Agency license renewal pipeline
- System adoption metrics (digital vs legacy comparison)
- Quarterly Ministry executive summary (auto-generated)

### Export & Scheduling

- PDF, CSV, Excel export
- Scheduled report delivery to Ministry leadership
- API access for inter-ministry reporting (RESTful)

---

## System Configuration

### Configurable Parameters (Admin Only)

| Parameter | Example |
|-----------|---------|
| Processing fees | By destination country |
| Tax rates | Per policy update |
| Training modules | Add/remove mandatory modules |
| Document validity windows | Medical report 3 months |
| Passport minimum validity | 6 months remaining |
| SLA thresholds | Agency 48h, Ministry 24h |
| Payment gateways | Enable/disable KBZPay, WaveMoney, etc. |
| Notification templates | SMS/email content |
| Biometric centers | Add/remove booking locations |
| Quota defaults | Per-agency baseline allocation |

### Integration Management

- Central Bank API connection status
- Immigration passport validation API health
- Bank remittance lookup service status
- Payment gateway webhook monitoring
- National e-ID integration toggle

### User Management

- Create/deactivate Ministry officer accounts
- Assign roles and permissions
- Password reset and MFA enrollment
- Access review — periodic certification of active users

---

## Fraud Detection & Investigation

### Automated Fraud Flags

| Flag | Trigger |
|------|---------|
| `DUPLICATE_PASSPORT` | Same passport on multiple active applications |
| `OCR_MISMATCH` | Significant OCR vs manual data discrepancy |
| `FAKE_AGENCY_LETTER` | Agency letter hash not in system registry |
| `RAPID_SUBMISSIONS` | Unusual volume from single IP/device |
| `BLACKLIST_MATCH` | Worker or agency on watchlist |
| `DOCUMENT_TAMPER` | Metadata or image manipulation detected |

### Investigation Workflow

```
Flag Raised → Assigned to Fraud Officer → Evidence Collection
  → Interview (if needed) → Decision: Clear / Reject / Revoke / Refer Legal
```

### Investigation Tools

- Cross-reference worker history across all applications
- Agency relationship graph (linked officers, shared devices)
- Document forensic analysis results
- Communication log review
- Coordinate with Immigration and law enforcement (manual process)

---

## Integrations

| System / Module | Admin Console Interaction |
|-----------------|---------------------------|
| **Citizen Portal** | Receives applications; sends status updates |
| **Agency Dashboard** | Receives agency-verified applications; manages agencies |
| **Mobile Verification App** | Pass registry sync; revocation propagation |
| **Ministry of Immigration** | Passport validation API |
| **Central Bank of Myanmar** | Remittance monitoring dashboards |
| **Commercial Banks** | Payment and remittance data |
| **Ministry of Foreign Affairs** | Inter-ministry API (RESTful) |
| **National e-ID** | Biometric verification status |
| **Payment Gateways** | Transaction reconciliation, treasury reporting |

---

## Business Rules

| Rule | Description |
|------|-------------|
| **Four-Eyes Principle** | High-risk approvals may require supervisor co-sign |
| **No Self-Review** | Officer cannot review applications they submitted as worker |
| **Immutable Audit** | Audit logs cannot be deleted or modified |
| **Revocation Immediate** | Revoked passes invalid within sync interval (target: < 5 min) |
| **PII Access Justification** | Optional: officer must state reason for accessing sensitive records |
| **SLA Accountability** | Overdue cases escalated automatically to supervisor |
| **Policy Versioning** | Config changes logged with effective date |
| **Data Retention** | Worker data retained per Ministry policy; deletion rules enforced |

---

## Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| **Availability** | 99.9% uptime (government critical system) |
| **Performance** | Review screen load < 2 seconds including documents |
| **Security** | AES-256 at rest, TLS 1.3, MFA, RBAC |
| **Audit** | 100% coverage of privileged actions |
| **Disaster Recovery** | RPO < 1 hour, RTO < 4 hours |
| **Scalability** | 10,000+ applications/month at nationwide scale |
| **Compliance** | Government data protection and retention standards |

---

## Related Modules

- [Citizen Portal](../../citizen-portal/Readme/README.md) — Worker-facing application source
- [Agency Employer Dashboard](../../agency-employer-dashboard/Readme/README.md) — Upstream agency verification
- [Mobile Verification App](../../mobile-verification-app/Readme/README.md) — Downstream pass verification at borders

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
