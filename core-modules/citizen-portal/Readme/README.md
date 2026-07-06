# Citizen Portal

**Module:** Citizen Portal (အလုပ်သမား Portal)  
**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Primary Users:** Migrant workers (နိုင်ငံခြားသို့ အလုပ်သွားမည့် မြန်မာနိုင်ငံသား အလုပ်သမားများ)

---

## Table of Contents

- [Module Purpose](#module-purpose)
- [Target Users & Access](#target-users--access)
- [Functional Scope](#functional-scope)
- [User Registration & Authentication](#user-registration--authentication)
- [Biometric Booking](#biometric-booking)
- [Document Management](#document-management)
- [Application Workflow & Status Tracking](#application-workflow--status-tracking)
- [Digital Assessment (Worker View)](#digital-assessment-worker-view)
- [Pre-Departure Training (LMS)](#pre-departure-training-lms)
- [Digital Payment](#digital-payment)
- [Digital OWIC Pass](#digital-owic-pass)
- [Notifications & Support](#notifications--support)
- [Integrations](#integrations)
- [Business Rules](#business-rules)
- [Non-Functional Requirements](#non-functional-requirements)

---

## Module Purpose

Citizen Portal သည် နိုင်ငံခြားသို့ အလုပ်သွားမည့် အလုပ်သမားများအတွက် **OWIC လျှောက်လွှာ တစ်ခုလုံးကို အွန်လိုင်မှ ပြီးမြောက်စေသော ဝင်ရောက်မှု ချန်နယ်** ဖြစ်သည်။

လက်ရှိစနစ်တွင် ရန်ကုန်/နေပြည်တော် ရုံးသို့ ကိုယ်တိုင်ရောက်ရှိပြီး စာရွက်စာတမ်း တင်ပြရသည့် လုပ်ငန်းစဉ်ကို ဖယ်ရှားပြီး —

- နေရာမရွေး (မြန်မာနိုင်ငံတွင်း သို့မဟုတ် နိုင်ငံခြားမှ) လျှောက်ထားနိုင်
- လျှောက်လွှာ အခြေအနေကို real-time ခြေရာခံနိုင်
- စာရွက်စာတမ်း၊ ငွေပေးချေမှု၊ training၊ digital pass ထုတ်ယူမှု တစ်နေရာတည်းတွင် ပြီးမြောက်စေသည်

**မြန်မာဘာသာ အကျဉ်းချုပ်:** အလုပ်သမားများအတွက် government တိုက်ရိုက် ချန်နယ် — broker မလိုဘဲ OWIC ရယူနိုင်ရန် ရည်ရွယ်သည်။

---

## Target Users & Access

| User Type | Description | Access Method |
|-----------|-------------|---------------|
| **New Applicant** | OWIC ပထမဆုံး လျှောက်ထားမည့် အလုပ်သမား | National Digital ID / Passport ဖြင့် signup |
| **Returning Applicant** | OWIC သက်တမ်းတိုး သို့မဟုတ်စ်ပြန်လျှောက်ထားသူ | Existing account login |
| **Applicant Abroad** | နိုင်ငံခြားတွင် ရှိနေသော်လည်း လျှောက်ထားနိုင်သူ | Mobile web browser (cloud portal) |

**Platform:** Cloud-based web portal — mobile-first responsive design (mobile web browsers ဖြင့် အသုံးပြုရန် အဓိက ဒီဇိုင်း)

**Language:** Myanmar (မြန်မာ) primary; English secondary (optional for overseas workers)

---

## Functional Scope

```
┌────────────────────────────────────────────────────────────────┐
│                      Citizen Portal                             │
├──────────────┬──────────────┬──────────────┬───────────────────┤
│ Registration │  Documents   │   Tracking   │  Biometric Book   │
├──────────────┼──────────────┼──────────────┼───────────────────┤
│    LMS       │   Payment    │ Digital Pass │  Notifications    │
└──────────────┴──────────────┴──────────────┴───────────────────┘
```

| Feature Area | Summary |
|--------------|---------|
| Registration & Login | National e-ID / Passport verified identity |
| Biometric Booking | Time-slot reservation or e-ID biometrics reuse |
| Document Upload | Contract, visa, medical, passport — with OCR |
| Application Tracking | Real-time status with step-by-step progress |
| Pre-Departure Training | Mandatory video modules + assessment |
| Payment | Fees, tax, welfare fund via mobile payment gateways |
| Digital Pass | Signed QR pass — PDF download / digital wallet |

---

## User Registration & Authentication

### Signup Flow

1. Worker selects **National Digital ID** or **PJ Passport** as identity method
2. System verifies identity against **Ministry of Immigration Passport Database** (instant validation)
3. Worker completes profile: name, NRC, contact, destination country, recruiting agency
4. OTP verification via SMS / registered mobile number
5. Account created — application draft initiated

### Login Methods

- National Digital ID credentials (when integrated)
- Passport number + OTP
- Email / mobile + password (secondary)

### Profile Management

- View and update contact information (phone, email, address)
- View linked agency and job order reference
- View application history (past OWIC records)
- Upload profile photo (for digital pass display)

### Security

- Session timeout after inactivity
- TLS 1.3 for all data in transit
- PII encrypted at rest (AES-256)
- Failed login attempt lockout

---

## Biometric Booking

### Purpose

Biometric စင်တာ လူထူထပ်မှု လျော့ချရန် **Smart Booking Engine** ဖြင့် အချိန်ရွေးချယ်ခွင့် ပေးသည်။

### Booking Options

| Option | Description |
|--------|-------------|
| **New Biometric Capture** | Ministry-approved biometric center တွင် အချိန်ရွေးချယ်ပြီး မှာယူခြင်း |
| **National e-ID Reuse** | ရှိပြီးသား National e-ID biometrics ကို system မှ reuse — center မလာရောက်လိုပါက |

### Booking Features

- View available centers (Yangon, Naypyidaw, Mandalay, regional centers)
- Select date and time slot
- Receive booking confirmation (SMS + in-app notification)
- Reschedule or cancel (policy limits apply)
- QR code check-in at biometric center on appointment day
- Booking reminder 24 hours and 2 hours before appointment

### Post-Biometric

- Biometric capture status synced to application
- Worker notified when biometrics successfully linked to application

---

## Document Management

### Required Documents

| Document | Purpose | Format |
|----------|---------|--------|
| **Passport** | Identity & travel document | PDF, JPG, PNG (max size enforced) |
| **Employment Contract** | Proof of overseas employment | PDF |
| **Visa / Work Permit** | Destination country authorization | PDF, JPG |
| **Medical Report** | Health clearance for overseas work | PDF |
| **Agency Letter / Job Order** | Link to licensed recruitment agency | PDF |
| **Bank Remittance Proof** | (If manual fallback) Remittance compliance | PDF |

### Upload Features

- Drag-and-drop or camera capture (mobile)
- Multi-file upload per document type
- File type and size validation
- Virus/malware scan on upload
- Version history — re-upload if rejected with officer comments
- Document checklist showing completed / pending / rejected items

### OCR Auto-Parsing

Uploaded passport and visa documents မှ အောက်ပါ အချက်အလက်များကို **OCR** ဖြင့် အလိုအလျောက် ဖတ်ယူသည်:

- Passport number, name, nationality, expiry date
- Visa type, destination country, validity period
- Worker confirms or corrects parsed data before submission

### Document Status

| Status | Meaning |
|--------|---------|
| `Pending Upload` | Not yet submitted |
| `Uploaded` | Awaiting system/agency review |
| `Auto-Verified` | OCR + database check passed |
| `Rejected` | Officer flagged — re-upload required |
| `Approved` | Accepted for application processing |

---

## Application Workflow & Status Tracking

### Application Lifecycle (Worker View)

```
Draft → Submitted → Agency Verified → Under Ministry Review
  → Assessment (Auto) → Training Required → Payment Pending
  → Approved → Digital Pass Issued
```

### Status Tracking Dashboard

Worker သည် dashboard တွင် အောက်ပါ အချက်အလက်များ မြင်ရသည်:

- Current application step (visual progress bar)
- Estimated processing time
- Pending actions (e.g., "Upload medical report", "Complete training", "Pay fees")
- Officer comments / rejection reasons (if any)
- Timeline of all status changes with timestamps

### Application Actions

| Action | When Available |
|--------|----------------|
| Save Draft | Before final submission |
| Submit Application | All required documents uploaded |
| Withdraw Application | Before Ministry approval |
| Request Resubmission | After document rejection |
| Download Receipt | After payment |
| Download Digital Pass | After approval |

---

## Digital Assessment (Worker View)

Worker portal သည် backend **Verification & Integration Engines** ၏ ရလဒ်များကို ပြသသည် (worker ကို directly run မလုပ်ပါ — system automated):

### Automated Checks Displayed to Worker

| Check | Source | Worker Sees |
|-------|--------|-------------|
| Agency Licensing | Ministry agency registry | ✓ Licensed / ✗ Invalid agency |
| Job Quota | Agency job order database | ✓ Quota available / ✗ Exceeded |
| Passport Validity | Immigration database | ✓ Valid / ✗ Expired or mismatch |
| Remittance Compliance | Bank / Central Bank API | ✓ Compliant / ⚠ Action required |
| Tax Status | Tax payment gateway | ✓ Paid / Pending payment |

### Remediation

If a check fails, worker receives clear instructions:
- Contact agency to update job order
- Link bank account for remittance verification
- Pay outstanding tax via portal payment module

---

## Pre-Departure Training (LMS)

### Purpose

နိုင်ငံခြားသို့ မထွက်ခွာမီ **မဖြစ်မနေ ပြီးမြောက်ရမည့် pre-departure training** ကို portal အတွင်း built-in LMS ဖြင့် ပေးသည်။

### Training Modules

| Module | Content Type | Requirement |
|--------|--------------|-------------|
| Worker Rights & Welfare | Video + quiz | Mandatory |
| Destination Country Laws | Video | Mandatory |
| Remittance & Financial Literacy | Video + quiz | Mandatory |
| Health & Safety Abroad | Video | Mandatory |
| Fraud Awareness (Broker Scams) | Video + quiz | Mandatory |

### LMS Features

- Progress tracking per module (% complete)
- Video playback with resume from last position
- Short assessment quiz after each module (passing score required)
- Certificate of completion generated upon passing all modules
- Training must be completed **before** payment step (or as configured by Ministry policy)
- Re-training required if OWIC renewal after expiry period

### Assessment Rules

- Minimum passing score: configurable (e.g., 70%)
- Maximum retry attempts: 3 (then cooldown period)
- Anti-skipping: cannot mark complete without watching minimum duration

---

## Digital Payment

### Payable Items

| Item | Description |
|------|-------------|
| **OWIC Processing Fee** | Card issuance administrative fee |
| **Income Tax** | Legally required tax compliance payment |
| **Welfare Fund** | Migrant worker welfare contribution |
| **Training Fee** | (If applicable) LMS module fees |

### Payment Gateways

| Gateway | Type |
|---------|------|
| KBZPay | Mobile wallet |
| WaveMoney | Mobile wallet |
| MPU | Card payment |
| OnePay | Payment aggregator |

### Payment Flow

1. System calculates total fees based on application type and destination
2. Worker reviews itemized breakdown
3. Selects payment method
4. Redirected to secure payment gateway (or embedded widget)
5. Payment confirmation webhook updates application status
6. Digital receipt generated (PDF + in-app)
7. Funds routed directly to **treasury accounts** (100% revenue transparency)

### Payment Status

| Status | Action |
|--------|--------|
| `Unpaid` | Payment module accessible |
| `Processing` | Awaiting gateway confirmation |
| `Paid` | Receipt available; proceed to issuance queue |
| `Failed` | Retry payment |
| `Refunded` | If application withdrawn per policy |

---

## Digital OWIC Pass

### Issuance Trigger

Ministry officer approval + all prerequisites complete (documents, training, payment, biometrics) ပြီးမြောက်ပါက system သည် **Digital OWIC Pass** ထုတ်ပေးသည်။

### Pass Contents

- Worker full name and photo
- Passport number
- OWIC ID (unique identifier)
- Destination country and employer/agency
- Issue date and expiry date
- **Cryptographically-signed QR code** (Ministry private key)
- Dynamic verification token (optional refresh for enhanced security)

### Delivery Options

| Option | Description |
|--------|-------------|
| **PDF Download** | Printable digital pass |
| **Digital Wallet** | Save to device wallet (Apple Wallet / Google Wallet compatible format) |
| **In-App View** | Always accessible from portal dashboard |

### QR Code Security

- Signed with Ministry's private key — any data tampering invalidates signature
- Scannable by immigration Mobile Verification App
- Linked to central database for real-time validity check
- Revocation support if pass cancelled or worker status changes

### Pass Management

- View active pass status (Valid / Expired / Revoked)
- Renewal application initiation before expiry
- Download history and re-download capability
- Report lost/compromised pass (triggers revocation + re-issue workflow)

---

## Notifications & Support

### Notification Channels

| Channel | Events |
|---------|--------|
| **In-App** | All status changes |
| **SMS** | Booking reminders, approval, payment confirmation |
| **Email** | Receipt, digital pass ready (if email provided) |

### Key Notification Events

- Application submitted successfully
- Document rejected — action required
- Biometric appointment reminder
- Training module incomplete reminder
- Payment successful / failed
- Application approved — digital pass ready
- Pass approaching expiry (30 / 7 days warning)

### Helpdesk Access (from Portal)

- Link to Viber support channel
- Link to Telegram support channel
- Click-to-call phone support
- FAQ section for common application questions

---

## Integrations

| External System | Integration Purpose |
|-----------------|---------------------|
| Ministry of Immigration | Passport validation at signup |
| National e-ID System | Identity login + biometric reuse |
| Recruitment Agency Dashboard | Job order linkage, agency verification status |
| Admin Review Console | Application submission → officer review queue |
| Central Bank / Commercial Banks | Remittance compliance display |
| Tax Payment Gateway | Online tax payment |
| Payment Gateways (KBZPay, WaveMoney, MPU, OnePay) | Fee collection |
| Mobile Verification App | Digital pass QR readable by immigration scanners |

---

## Business Rules

| Rule | Description |
|------|-------------|
| **One Active Application** | Worker may have only one active OWIC application at a time |
| **Identity Match** | Passport data must match National ID / registered identity |
| **Agency Required** | Application must be linked to a licensed agency job order |
| **Training Gate** | Cannot proceed to payment until all mandatory training modules passed |
| **Payment Gate** | Digital pass not issued until all fees paid |
| **Biometric Gate** | Biometric capture or e-ID reuse required before final approval |
| **Document Freshness** | Medical report must be within validity window (e.g., 3 months) |
| **Passport Validity** | Passport must have minimum remaining validity (e.g., 6 months) |
| **Processing SLA** | Target: 24–48 hours from complete submission to pass issuance |

---

## Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| **Availability** | 99.5% uptime |
| **Performance** | Page load < 3 seconds on 4G mobile |
| **Concurrency** | Support peak application periods (pre-departure seasons) |
| **Accessibility** | WCAG 2.1 AA compliance for public portal |
| **Data Privacy** | PII minimization; worker consent for data processing |
| **Audit** | All worker actions logged for compliance |
| **Offline** | Limited offline viewing of digital pass (cached); uploads require connectivity |

---

## Related Modules

- [Agency Employer Dashboard](../../agency-employer-dashboard/Readme/README.md) — Job order and applicant verification
- [Admin Review Console](../../admin-review-console/Readme/README.md) — Ministry approval workflow
- [Mobile Verification App](../../mobile-verification-app/Readme/README.md) — Airport/border QR scanning

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
