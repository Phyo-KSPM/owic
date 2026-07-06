# Agency / Employer Dashboard

**Module:** Agency / Employer Dashboard (အလုပ်ခန့်အပ်ရေး အေဂျင်စီ Portal)  
**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Primary Users:** Licensed recruitment agencies, overseas employers (authorized representatives)

---

## Table of Contents

- [Module Purpose](#module-purpose)
- [Target Users & Access](#target-users--access)
- [Functional Scope](#functional-scope)
- [Agency Registration & Onboarding](#agency-registration--onboarding)
- [Job Order Management](#job-order-management)
- [Applicant Management](#applicant-management)
- [Applicant Verification Workflow](#applicant-verification-workflow)
- [Licensing & Compliance](#licensing--compliance)
- [Job Quota Tracking](#job-quota-tracking)
- [Document Review (Agency Side)](#document-review-agency-side)
- [Communication & Coordination](#communication--coordination)
- [Reporting & Analytics](#reporting--analytics)
- [Integrations](#integrations)
- [Business Rules](#business-rules)
- [Non-Functional Requirements](#non-functional-requirements)

---

## Module Purpose

Agency / Employer Dashboard သည် **လိုင်စင်ရ အလုပ်ခန့်အပ်ရေး အေဂျင်စီများ** နှင့် ခွင့်ပြုထားသော နိုင်ငံခြား အလုပ်ရှင်များ အတွက် OWIC လျှောက်လွှာ လုပ်ငန်းစဉ်တွင် ပါဝင်သော အခန်းကဏ္ဍများကို ဒစ်ဂျစ်တယ်ဖြင့် စီမံခန့်ခွဲရန် ရည်ရွယ်သည်။

အေဂျင်စီများသည် —

- Job order (အလုပ်ခေါ်စာ) တင်သွင်းနှင့် စီမံခန့်ခွဲနိုင်
- လျှောက်ထားသူ အလုပ်သမားများကို အတည်ပြု/ငြင်းပယ်
- လိုင်စင်နှင့် job quota လိုက်နာမှု စစ်ဆေးနိုင်
- Ministry review မတိုင်မီ applicant data ကို စစ်ဆေးပြီး တင်ပြနိုင်

**မြန်မာဘာသာ အကျဉ်းချုပ်:** အလုပ်သမားနှင့် Ministry ကြား တရားဝင် အလယ်အလတ် — အတုအယောင် agency letter နှင့် broker လိမ်လည်မှု လျော့ချရန် licensed agency များကိုသာ system တွင် အသုံးပြုခွင့် ပေးသည်။

---

## Target Users & Access

| Role | Permissions | Description |
|------|-------------|-------------|
| **Agency Admin** | Full agency account management | Company owner / director |
| **Agency Officer** | Job orders, applicant review | Day-to-day processing staff |
| **Agency Viewer** | Read-only reports | Audit / compliance staff |
| **Employer Representative** | View assigned job orders & applicants | Overseas employer liaison (optional) |

**Access Control:** Role-Based Access Control (RBAC) — agency staff see only their agency's data

**Authentication:** Agency license number + credentials; MFA for admin accounts

---

## Functional Scope

```
┌────────────────────────────────────────────────────────────────┐
│              Agency / Employer Dashboard                        │
├──────────────┬──────────────┬──────────────┬───────────────────┤
│  Job Orders  │  Applicants  │  Verification│  Quota & License  │
├──────────────┼──────────────┼──────────────┼───────────────────┤
│  Documents   │  Reports     │  Messaging   │  Compliance Alerts│
└──────────────┴──────────────┴──────────────┴───────────────────┘
```

| Feature Area | Summary |
|--------------|---------|
| Job Order Management | Create, publish, update overseas job vacancies |
| Applicant Verification | Confirm worker-application matches job order |
| Licensing Compliance | Monitor agency license status and renewals |
| Quota Tracking | Track allocated vs used worker slots per destination |
| Document Review | Pre-validate contracts and agency letters |
| Reporting | Departure pipeline, approval rates, quota utilization |

---

## Agency Registration & Onboarding

### Onboarding Flow

1. Agency submits registration with **Ministry-issued license number**
2. System validates license against **Ministry agency registry**
3. Agency uploads: business registration, license certificate, authorized signatory ID
4. Ministry Admin approves agency account (via Admin Review Console)
5. Agency receives dashboard access credentials

### Agency Profile

| Field | Description |
|-------|-------------|
| Agency Name | Registered business name |
| License Number | Ministry of Labour license ID |
| License Expiry | Auto-alert before renewal due |
| Authorized Destinations | Countries agency is permitted to recruit for |
| Contact Information | Office address, phone, email |
| Bank Account | For remittance verification linkage (if required) |
| Quota Allocation | Per-destination worker slot limits |

### Account Status

| Status | Meaning |
|--------|---------|
| `Pending Approval` | Awaiting Ministry verification |
| `Active` | Full dashboard access |
| `Suspended` | License issue — cannot create new job orders |
| `Revoked` | License cancelled — read-only historical access |

---

## Job Order Management

### Purpose

Job order သည် အလုပ်သမား တစ်ဦးချင်းစီ၏ OWIC လျှောက်လွှာနှင့် ချိတ်ဆက်ရန် **တရားဝင် အလုပ်ခေါ်စာ မှတ်တမ်း** ဖြစ်သည်။

### Create Job Order

| Field | Required | Description |
|-------|----------|-------------|
| Job Order Reference | Auto-generated | Unique ID (e.g., JO-2026-001234) |
| Destination Country | Yes | Target country for employment |
| Employer Name | Yes | Overseas employer / company |
| Job Title / Category | Yes | Position type (e.g., domestic worker, factory) |
| Number of Positions | Yes | Quota slots for this order |
| Salary / Contract Terms | Yes | Monthly salary, contract duration |
| Contract Template | Optional | Standard contract document upload |
| Validity Period | Yes | Job order start and end dates |
| Special Requirements | Optional | Medical, skills, language requirements |

### Job Order Lifecycle

```
Draft → Published → Active → Filled / Partially Filled → Closed → Expired
```

### Job Order Actions

| Action | Description |
|--------|-------------|
| **Publish** | Make available for worker applications to link |
| **Amend** | Update terms (requires re-approval if material change) |
| **Suspend** | Temporarily stop new applications |
| **Close** | All positions filled or order cancelled |
| **Extend** | Renew validity period before expiry |

### Job Order Visibility

- Published job orders visible to workers in Citizen Portal (agency selection)
- Workers link application to specific job order reference
- Closed/expired orders reject new applicant links

---

## Applicant Management

### Applicant List View

Agency dashboard တွင် အေဂျင်စီနှင့် ချိတ်ဆက်ထားသော လျှောက်လွှာများ စာရင်းပြသသည်:

| Column | Description |
|--------|-------------|
| Application ID | Unique OWIC application reference |
| Worker Name | Applicant full name |
| Passport Number | Masked for privacy (last 4 digits visible) |
| Job Order Ref | Linked job order |
| Application Status | Current workflow stage |
| Submitted Date | Application submission timestamp |
| Agency Action Required | Yes/No flag |

### Filters & Search

- Filter by status, destination country, job order, date range
- Search by name, passport number, application ID
- Export to CSV/Excel for internal records

### Applicant Detail View

- Worker profile summary (non-sensitive fields)
- Uploaded documents (contract, visa, medical — agency-visible subset)
- Verification checklist status
- Communication history with worker
- Ministry review status (read-only after submission)

---

## Applicant Verification Workflow

### Agency's Role in OWIC Pipeline

```
Worker Submits (Citizen Portal)
        ↓
Agency Verification  ← Agency Dashboard action required
        ↓
Ministry Review (Admin Console)
        ↓
Digital Assessment (Automated)
        ↓
... (training, payment, issuance)
```

### Verification Checklist

Agency officer သည် applicant တစ်ဦးချင်းစီအတွက် အောက်ပါ အချက်များ အတည်ပြုရသည်:

| Check | Agency Confirms |
|-------|-----------------|
| **Identity Match** | Worker matches person in job order / contract |
| **Contract Authenticity** | Employment contract is genuine and signed |
| **Job Order Match** | Application linked to correct active job order |
| **Employer Validity** | Overseas employer details are correct |
| **Salary Compliance** | Salary meets minimum requirements for destination |
| **Position Availability** | Quota slot available on job order |

### Verification Actions

| Action | Result |
|--------|--------|
| **Approve** | Application forwarded to Ministry review queue |
| **Reject** | Application returned to worker with reason |
| **Request Correction** | Worker notified to update documents/info |
| **Flag for Review** | Escalate suspicious application to Ministry |

### SLA

- Agency should complete verification within **48 hours** of worker submission (configurable)
- Overdue applications trigger reminder notifications
- Repeated SLA breaches affect agency compliance score

---

## Licensing & Compliance

### License Monitoring

| Feature | Description |
|---------|-------------|
| License Status Display | Active / Expiring Soon / Expired |
| Renewal Reminders | 90 / 30 / 7 days before expiry |
| Renewal Application | Submit renewal documents via dashboard |
| Compliance Score | Based on verification SLA, rejection rates, fraud flags |

### Compliance Alerts

- License expiring — cannot publish new job orders
- Quota exceeded attempt blocked
- Worker complaint filed against agency
- Ministry audit request — document submission required
- Destination country restriction activated

### Fraud Prevention (Agency Side)

- System blocks applications linked to **unlicensed or suspended** agencies
- Agency letters digitally generated with agency credentials (reduces counterfeit)
- Duplicate job orders across agencies flagged
- Unusual application volume patterns alerted to Ministry

---

## Job Quota Tracking

### Quota Model

| Level | Description |
|-------|-------------|
| **Agency Total Quota** | Maximum workers agency can recruit per period |
| **Per-Destination Quota** | Breakdown by destination country |
| **Per-Job-Order Quota** | Positions allocated to specific job order |

### Quota Dashboard

```
Agency Total Quota:     500
├── Used:               312  (62%)
├── Pending (in pipeline): 45
└── Available:          143

By Destination:
├── Thailand:    120/200 used
├── Malaysia:     95/150 used
├── Japan:        67/100 used
└── UAE:          30/50 used
```

### Quota Rules

- Cannot approve applicant if job order quota full
- Pending applications reserve quota slot (released if rejected/withdrawn)
- Ministry can adjust quota allocations via Admin Console
- Quota utilization reports submitted to Ministry automatically

---

## Document Review (Agency Side)

### Agency-Visible Documents

| Document | Agency Can View | Agency Can Upload |
|----------|-----------------|-------------------|
| Employment Contract | Yes | Yes (template / signed copy) |
| Agency Letter | Yes | Yes (system-generated preferred) |
| Worker Passport | Partial (masked) | No |
| Visa | Yes | No (worker uploads) |
| Medical Report | Yes | No |

### Agency Document Actions

- Upload signed contract on behalf of worker (with worker consent)
- Generate standardized agency letter linked to job order
- Validate contract terms match job order before approval
- Flag document discrepancies to worker for correction

### Digital Agency Letter

System-generated agency letters include:
- Agency license number (verified)
- Job order reference
- Worker name and passport
- Cryptographic reference hash linking to central database
- Reduces counterfeit agency letter fraud

---

## Communication & Coordination

### Worker Communication

| Channel | Use Case |
|---------|----------|
| In-App Message | Request document correction, notify approval |
| SMS (via system) | Urgent action required |
| Status Updates | Automatic on verification approve/reject |

### Ministry Communication

- Receive audit requests and compliance notices
- Submit responses and supporting documents
- View Ministry announcements (policy changes, destination updates)

### Employer Coordination (Optional)

- Share applicant pipeline status with overseas employer representative
- Employer confirms position still available
- Contract amendments coordinated through agency

---

## Reporting & Analytics

### Standard Reports

| Report | Description |
|--------|-------------|
| **Application Pipeline** | Count by status stage |
| **Verification Performance** | Average verification time, SLA compliance |
| **Quota Utilization** | By destination, by job order |
| **Rejection Analysis** | Reasons for applicant rejections |
| **Departure Forecast** | Workers approaching OWIC issuance |
| **Compliance Summary** | License status, alerts, scores |

### Export

- PDF summary reports for agency management
- CSV/Excel data export for accounting
- Scheduled monthly report email to agency admin

---

## Integrations

| System / Module | Integration |
|-----------------|-------------|
| **Citizen Portal** | Workers link applications to agency job orders |
| **Admin Review Console** | Verified applications enter Ministry queue |
| **Ministry Agency Registry** | License validation, quota allocation |
| **Verification Engine** | Agency legitimacy auto-check |
| **Central Bank** | Remittance data (read-only for agency compliance view) |
| **Immigration Database** | Passport validation (indirect via worker application) |

---

## Business Rules

| Rule | Description |
|------|-------------|
| **Licensed Only** | Only Ministry-licensed agencies receive dashboard accounts |
| **Active License Required** | Cannot verify applicants with expired/suspended license |
| **Job Order Required** | Every applicant must link to active, published job order |
| **Quota Enforcement** | System blocks verification when quota exhausted |
| **No Self-Verification** | Agency cannot verify applications for another agency's job orders |
| **Dual Approval** | Agency approval required before Ministry review begins |
| **Document Integrity** | System-generated agency letters preferred over manual uploads |
| **Audit Trail** | Every agency action logged with officer ID and timestamp |
| **Data Isolation** | Agency A cannot view Agency B's applicants or job orders |

---

## Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| **Availability** | 99.5% uptime (business hours critical) |
| **Performance** | Applicant list load < 2 seconds for 1000 records |
| **Security** | MFA for admin; session management; IP allowlist (optional) |
| **Audit** | Full action log retained per government retention policy |
| **Scalability** | Support 500+ licensed agencies nationwide |
| **Data Privacy** | Worker PII access minimized to verification needs only |

---

## Related Modules

- [Citizen Portal](../../citizen-portal/Readme/README.md) — Worker application submission
- [Admin Review Console](../../admin-review-console/Readme/README.md) — Ministry review after agency verification
- [Mobile Verification App](../../mobile-verification-app/Readme/README.md) — Final pass verification at departure

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
