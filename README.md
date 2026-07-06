# d-OWIC — Digital Overseas Worker Identification Card System

**Digitizing Myanmar's Overseas Worker Identification Card (OWIC) System**

| | |
|---|---|
| **Prepared for** | Ministry of Labour, Republic of the Union of Myanmar |
| **Prepared by** | Legend Myanmar Technology |
| **Document date** | July 3, 2026 |
| **Version** | 1.0 |

---

## Table of Contents

- [Project Overview](#project-overview)
- [Background & Problem Statement](#background--problem-statement)
- [Project Goals](#project-goals)
- [Current Challenges vs Digital Solutions](#current-challenges-vs-digital-solutions)
- [System Architecture](#system-architecture)
- [Project Structure](#project-structure)
- [Core Modules](#core-modules)
- [Digital OWIC User Journey](#digital-owic-user-journey)
- [Security, Fraud Prevention & Data Privacy](#security-fraud-prevention--data-privacy)
- [External Integrations](#external-integrations)
- [Payment Methods](#payment-methods)
- [Implementation Roadmap](#implementation-roadmap)
- [Key Benefits & Strategic Impact](#key-benefits--strategic-impact)
- [Proof of Concept (PoC) Recommendation](#proof-of-concept-poc-recommendation)
- [Support Channels](#support-channels)
- [Conclusion](#conclusion)

---

## Project Overview

Myanmar's Ministry of Labour currently manages the **Overseas Worker Identification Card (OWIC)** process through traditional, partially manual, and centralized physical channels. While the system is essential for protecting migrant workers' welfare, it suffers from:

- Processing delays
- Long queues at Ministry offices
- Lack of transparent application tracking
- Excessive physical documentation requirements

This project proposes the **Digital OWIC System (d-OWIC)** — a comprehensive, secure, and modern digital platform that transitions the entire OWIC lifecycle into a secure online portal:

```
Application → Verification → Tax/Remittance Compliance → Digital Card Issuance
```

**မြန်မာဘာသာ အကျဉ်းချုပ်:**  
နိုင်ငံခြားသို့ အလုပ်သွားမည့် အလုပ်သမားများအတွက် OWIC ကတ်ထုတ်ပေးသည့် လုပ်ငန်းစဉ်ကို လက်ဖြင့်လုပ်ဆောင်မှု၊ ရုံးတင်ရောက်မှု၊ စာရွက်စာတမ်းများစွာ လိုအပ်သည့် စနစ်မှ **အွန်လိုင်း ဒစ်ဂျစ်တယ် ပလက်ဖောင်း** သို့ ပြောင်းလဲရန် တင်ပြထားသော project ဖြစ်သည်။ အလုပ်သမားများသည် နေရာမရွေး လျှောက်ထားနိုင်ပြီး၊ အခွန်နှင့် ငွေလွှဲ စစ်ဆေးမှုကို ဘဏ်စနစ်နှင့် ချိတ်ဆက်ပြီး၊ physical smart card အစား **QR ပါ ဒစ်ဂျစ်တယ် pass** ထုတ်ပေးမည် ဖြစ်သည်။

---

## Background & Problem Statement

OWIC သည် နိုင်ငံခြားသို့ အလုပ်သွားမည့် မြန်မာနိုင်ငံသား အလုပ်သမားများ၏ လုံခြုံရေးနှင့် ကောင်းကျိုးအတွက် အရေးကြီးသော စနစ်တစ်ခု ဖြစ်သော်လည်း လက်ရှိ လုပ်ငန်းစဉ်တွင် အောက်ပါ ပြဿနာများ ရှိနေသည်:

| ပြဿနာ | အကျိုးသက်ရောက်မှု |
|--------|-------------------|
| ရန်ကုန်/နေပြည်တော် ရုံးသို့ ကိုယ်တိုင်ရောက်ရှိရမည် | ခရီးစရိတ်၊ နေထိုင်စရိတ် များပြား |
| လက်ဖြင့်စာရွက်စစ်ဆေးမှု | အပတ်များစွာ ကြာမြင့်ပြီး လေယာဉ်လွှဲမှု ဖြစ်နိုင် |
| အခွန်နှင့် ငွေလွှဲ စာရွက်လက်မှတ် လက်ဖြင့်တင်ပြမှု | အချိန်ကုန်၊ အမှားဖြစ်နိုင်ခြေ များ |
| အတုအယောင် စာရွက်နှင့် broker များ | လိမ်လည်မှု၊ အလုပ်သမား ထိခိုက်မှု |
| Biometric စင်တာ လူထူထပ် | ရှုပ်ထွေးမှု၊ ဝန်ဆောင်မှု နှေးကွေး |

d-OWIC သည် ဤ ပြဿနာများအားလုံးကို ဒစ်ဂျစ်တယ် နည်းလမ်းဖြင့် ဖြေရှင်းရန် ရည်ရွယ်သည်။

---

## Project Goals

### 1. Zero-Queue Processing
အလုပ်သမားများသည် နေရာမရွေး (မြန်မာနိုင်ငံတွင်း သို့မဟုတ် နိုင်ငံခြားမှ) **အွန်လိုင်မှ လျှောက်ထားနိုင်** ပြီး စာရွက်များကို remote upload လုပ်နိုင်သည်။

### 2. Remittance & Tax Integration
Central Bank နှင့် ကုမ္ပဏီဘဏ်များ၏ API များနှင့် ချိတ်ဆက်၍ **အခွန်ပေးချေမှု** နှင့် **တရားဝင် ငွေလွှဲမှု** ကို အလိုအလျောက် စစ်ဆေးနိုင်သည်။

### 3. Digital Pass Verification
Physical smart card အစား **cryptographically-signed digital pass** (dynamic QR verification ပါ) ထုတ်ပေးပြီး လေဆိပ်/နယ်စပ် immigration မှ scan ဖြင့် အတည်ပြုနိုင်သည်။

### 4. Enhanced Fraud Prevention
G2G (Government-to-Government) integration နှင့် ဗဟိုဒေတာဘေ့စ်ချိတ်ဆက်မှုဖြင့် **အတုအယောင် စာရွက်နှင့် broker များ** ကို လျော့ချသည်။

---

## Current Challenges vs Digital Solutions

| Area | Current Challenge | d-OWIC Digital Solution |
|------|-------------------|-------------------------|
| **Accessibility** | Migrant workers must travel to centralized Ministry offices in Yangon or Naypyidaw, incurring high travel and lodging costs | **Cloud-Based Portal & App** — accessible from anywhere via mobile web browsers |
| **Processing Time** | Manual reviews of passports, job orders, and visa paperwork take weeks, leading to delays and missed flights | **Automated Workflows** — OCR scanning for passports and digital verification pipelines that auto-check agency legitimacy |
| **Tax & Remittance** | Manual submission of bank books, transaction receipts, and physical tax receipts to prove compliance | **Banking Integration** — real-time lookup of official foreign exchange remittances and automated tax payment gateways |
| **Fraud Risk** | Counterfeit agency letters, fake medical checks, and forged physical cards | **Blockchain-signed / Secure QR Code** — instantly verifiable cryptographic signatures on digital passes linked to the central database |
| **Congestion** | Biometrics collection centers are overcrowded | **Smart Booking Engine** — users book specific time slots for biometrics or use pre-existing National e-ID biometrics |

---

## System Architecture

d-OWIC ecosystem သည် အောက်ပါ အစိတ်အပိုင်း **၄ ခု** ပါဝင်သည်:

```
┌─────────────────────────────────────────────────────────────────┐
│                        d-OWIC Ecosystem                          │
├─────────────────┬─────────────────┬─────────────────────────────┤
│  Citizen Portal │ Agency/Employer │   Admin Review Console      │
│                 │    Dashboard    │                             │
│  Registration   │  Job orders     │  Review & approval          │
│  Doc upload     │  Applicant      │  Audit logging              │
│  Tracking       │  verification   │  Ministry officer tools     │
├─────────────────┴─────────────────┴─────────────────────────────┤
│              Mobile Verification App (Immigration)               │
│         Offline-capable QR scanning at airports & borders        │
└─────────────────────────────────────────────────────────────────┘
```

---

## Project Structure

```
OWIC/
├── README.md                          # Project overview (this file)
├── OWIC Project.pdf                   # Original proposal
│
├── core-modules/                      # Core module specifications
│   ├── citizen-portal/Readme/README.md
│   ├── agency-employer-dashboard/Readme/README.md
│   ├── admin-review-console/Readme/README.md
│   └── mobile-verification-app/Readme/README.md
│
├── ui-ux/
│   ├── Readme/README.md               # UI/UX overview & shared design system
│   ├── web/Readme/README.md           # Web UI/UX (Citizen, Agency, Admin)
│   ├── mobile/Readme/README.md        # Mobile UI/UX (Verification App, PWA)
│   └── presentation/                  # UI/UX slide decks (.html + .pptx)
│
├── frontend/
│   ├── web/Readme/README.md           # Web apps (Citizen, Agency, Admin)
│   └── mobile/Readme/README.md        # Mobile Verification App + PWA
│
├── backend/Readme/README.md           # API, services, integrations
├── database/Readme/README.md          # ER design, tables, migrations
└── business-logic/Readme/README.md    # Workflows, rules, state machines
```

---

## Core Modules

အသေးစိတ် functional specification များကို `core-modules/` folder တွင် module တစ်ခုချင်းစီ သီးခြား folder ဖြင့် ထားရှိသည်:

| Module | Documentation |
|--------|---------------|
| **Citizen Portal** (အလုပ်သမား Portal) | [core-modules/citizen-portal/Readme/README.md](./core-modules/citizen-portal/Readme/README.md) |
| **Agency / Employer Dashboard** (အေဂျင်စီ Portal) | [core-modules/agency-employer-dashboard/Readme/README.md](./core-modules/agency-employer-dashboard/Readme/README.md) |
| **Admin Review Console** (ဝန်ထမ်း Console) | [core-modules/admin-review-console/Readme/README.md](./core-modules/admin-review-console/Readme/README.md) |
| **Mobile Verification App** (စစ်ဆေးရေး App) | [core-modules/mobile-verification-app/Readme/README.md](./core-modules/mobile-verification-app/Readme/README.md) |

### Technical Documentation

| Area | Documentation |
|------|---------------|
| **UI/UX — Overview** | [ui-ux/Readme/README.md](./ui-ux/Readme/README.md) |
| **UI/UX — Web** | [ui-ux/web/Readme/README.md](./ui-ux/web/Readme/README.md) |
| **UI/UX — Mobile** | [ui-ux/mobile/Readme/README.md](./ui-ux/mobile/Readme/README.md) |
| **Frontend — Web** | [frontend/web/Readme/README.md](./frontend/web/Readme/README.md) |
| **Frontend — Mobile** | [frontend/mobile/Readme/README.md](./frontend/mobile/Readme/README.md) |
| **Backend** | [backend/Readme/README.md](./backend/Readme/README.md) |
| **Database Design** | [database/Readme/README.md](./database/Readme/README.md) |
| **Business Logic** | [business-logic/Readme/README.md](./business-logic/Readme/README.md) |

### Summary

| Module | Key Functions |
|--------|---------------|
| Citizen Portal | Registration, documents, tracking, biometrics, LMS, payment, digital pass |
| Agency Dashboard | Job orders, applicant verification, license & quota compliance |
| Admin Console | Ministry review, approval, audit logs, RBAC, reporting |
| Mobile Verification App | QR scan, offline verify, airport/border deployment |

---

## Digital OWIC User Journey

End-to-end လုပ်ငန်းစဉ် **၆ ချက်**:

```
┌──────────────┐    ┌──────────────┐    ┌──────────────────┐
│  1. Signup & │───▶│  2. Document │───▶│  3. Digital      │
│  Biometric   │    │  Upload      │    │  Assessment      │
│  Booking     │    │  (OCR)       │    │  (Auto-verify)   │
└──────────────┘    └──────────────┘    └──────────────────┘
                                                  │
┌──────────────┐    ┌──────────────┐    ┌──────────▼───────┐
│  6. Instant  │◀───│  5. Secure   │◀───│  4. Online Pre-  │
│  Issuance    │    │  Payment     │    │  Departure       │
│  (Digital    │    │              │    │  Training (LMS)  │
│  Pass)       │    │              │    │                  │
└──────────────┘    └──────────────┘    └──────────────────┘
```

### Step 1 — Portal Signup & Biometric Booking
- National digital ID သို့မဟုတ် Passport ဖြင့် login
- Passport Database နှင့် ချက်ချင်း အတည်ပြုမှု
- Biometric စင်တာအတွက် အချိန်ရွေးချယ်မှု (Smart Booking)

### Step 2 — Document Upload
- Contract, visa, medical reports တင်သွင်းခြင်း
- OCR ဖြင့် passport နှင့် visa အချက်အလက် အလိုအလျောက် ဖတ်ယူခြင်း

### Step 3 — Digital Assessment (Verification & Integration Engines)
- Agency licensing အတည်ပြုမှု
- Job quota စစ်ဆေးမှု
- Salary remittance — local bank integration ဖြင့် အလိုအလျောက် စစ်ဆေးမှု

### Step 4 — Online Pre-Departure Training
- မဖြစ်မနေ ကြည့်ရမည့် video modules
- Built-in LMS ဖြင့် assessment ပြီးမြောက်မှု

### Step 5 — Secure Digital Payment
- Fees, taxes, welfare funds ကို အွန်လိုင်မှ ပေးချေမှု
- Supported gateways: **KBZPay**, **WaveMoney**, **MPU**, **OnePay**

### Step 6 — Instant Issuance (Digital Pass)
- Cryptographically-signed **Digital OWIC Pass** (QR code ပါ)
- PDF download သို့မဟုတ် digital wallet သို့ သိမ်းဆည်းနိုင်
- Processing time: **၂၄–၄၈ နာရီ** (လက်ရှိ အပတ်များစွာမှ လျော့ချ)

---

## Security, Fraud Prevention & Data Privacy

| Layer | Implementation |
|-------|----------------|
| **Public-Key Cryptography** | QR code ကို Ministry private key ဖြင့် sign လုပ်ထား၍ data ပြင်ဆင်ပါက signature မမှန်တော့ — အတုဖန်တီးမှု မဖြစ်နိုင် |
| **Data Encryption** | PII နှင့် biometric data — **AES-256** at rest, **TLS 1.3** in transit |
| **RBAC** | Ministry officer တစ်ဦးချင်းစီ၏ review, approve, access လုပ်ဆောင်ချက်များကို strict audit log ဖြင့် မှတ်တမ်းတင် |
| **Interoperability** | Standard **RESTful APIs** — Immigration, Foreign Affairs, Central Bank နှင့် ချိတ်ဆက်နိုင် |

---

## External Integrations

| Organization / System | Purpose |
|-----------------------|---------|
| **Central Bank of Myanmar** | Official foreign exchange remittance verification |
| **Commercial Banks (Local)** | Real-time remittance lookup, tax payment |
| **Ministry of Immigration** | Passport validation database |
| **Ministry of Foreign Affairs** | Interoperability via RESTful APIs |
| **National e-ID System** | Pre-existing biometrics reuse |
| **Recruitment Agencies** | Agency licensing and job quota verification |

---

## Payment Methods

| Gateway | Type |
|---------|------|
| KBZPay | Mobile payment |
| WaveMoney | Mobile payment |
| MPU | Card payment |
| OnePay | Payment gateway |

Fees, taxes, and welfare funds အားလုံး treasury accounts သို့ တိုက်ရိုက် ဝင်ရောက်မှု (100% revenue transparency) ရည်ရွယ်။

---

## Implementation Roadmap

### Phase 1 — Core Portal Development (Months 1–3)
- Worker registration portal တည်ဆောက်ခြင်း
- Agency portal တည်ဆောက်ခြင်း
- Admin console တည်ဆောက်ခြင်း
- Data structures နှင့် cloud hosting environment သတ်မှတ်ခြင်း
  - Local government cloud သို့မဟုတ် secure private hosting

### Phase 2 — System Integrations & Biometrics (Months 4–5)
- Central Bank / Local Bank APIs နှင့် remittance tracking ချိတ်ဆက်မှု
- Ministry of Immigration passport validation database ချိတ်ဆက်မှု
- Immigration scanning app ကိုြည်ပြည်ဆိုင်ရာ လေဆိပ်များ (Yangon, Mandalay) တွင် deploy

### Phase 3 — Pilot & Nationwide Launch (Month 6)
- Recruitment agency အဓိက **၂–၃ ခု** ဖြင့် pilot phase စတင်ခြင်း
- Feedback ပေါင်းစပ်ခြင်း
- Ministry staff training
- Nationwide rollout
- Helpdesk channels ဖွင့်လှစ်ခြင်း

```
Month 1    Month 2    Month 3    Month 4    Month 5    Month 6
|---------- Phase 1 ----------|-- Phase 2 --|-- Phase 3 --|
  Portal      Portal         Integrations    Pilot → Launch
  Dev         Dev + Host     + Biometrics
```

---

## Key Benefits & Strategic Impact

### For the Ministry of Labour (အလုပ်သမ္မန့် ဝန်ထမ်းများ)

| Benefit | Impact |
|---------|--------|
| **Administrative Efficiency** | Paper storage နှင့် processing workload **၈၀% အထိ** လျော့ချ |
| **Revenue Transparency** | Online payments ဖြင့် fees, welfare funds, taxes အားလုံး treasury သို့ တိုက်ရိုက် |
| **Remittance Monitoring** | တရားဝင် remittance rates ကို real-time စစ်ဆေး — အမျိုးသား ငွေကြေး တည်ငြိမ်မှု |
| **No Paper Congestion** | ရုံးတွဲလျော့ — public relations ပိုကောင်း |

### For Migrant Workers (အလုပ်သမားများ)

| Benefit | Impact |
|---------|--------|
| **Cost Savings** | ခရီးစရိတ်၊ agency convenience fees၊ နေထိုင်စရိတ် များစွာ လျော့ |
| **Speed** | Processing **အပတ်များစွာမှ ၂၄–၄၈ နာရီ** သို့ လျော့ချ |
| **Security** | Broker မလိုဘဲ government တိုက်ရိုက် ချန်နယ် — လိမ်လည်မှု လျော့ |

---

## Proof of Concept (PoC) Recommendation

Technical feasibility ပြသရန် **Proof of Concept (PoC)** phase စတင်ရန် အကြံပြုထားသည်:

| PoC Scope | Timeline |
|-----------|----------|
| Registration workflow working prototype | **30 days** |
| Airport scanning verification app prototype | **30 days** |

PoC တွင် ပြသရမည့် အဓိက လုပ်ဆောင်ချက်များ:
- Worker signup + document upload flow
- OCR passport parsing (basic)
- Digital pass generation with signed QR code
- Immigration officer mobile app — QR scan & offline verification

---

## Support Channels

Nationwide launch ပြီးနောက် အလုပ်သမားများ အတွက် helpdesk:

- **Viber**
- **Telegram**
- **Phone**

---

## Conclusion

OWIC လုပ်ငန်းစဉ်ကို secure, modern digital infrastructure သို့ ပြောင်းလဲခြင်းသည် Ministry of Labour အတွက် **high-yield investment** တစ်ခု ဖြစ်သည်။ ၎င်းသည်:

- Long-standing administrative bottlenecks ဖြေရှင်းခြင်း
- State revenue visibility တိုးမြှင့်ခြင်း
- Vulnerable migrant workers ကာကွယ်ခြင်း
- Myanmar migration management ကို international digital standards နှင့် ကိုက်ညီစေခြင်း

ရည်ရွယ်ချက်များ အားလုံးကို အောင်မြင်စေရန် phased implementation ဖြင့် active departures မရပ်တန့်ဘဲ လုပ်ငန်းစဉ် ပြောင်းလဲသွားမည် ဖြစ်သည်။

---

## Project Documents

| Path | Description |
|------|-------------|
| `OWIC Project.pdf` | Full project proposal (v1.0, July 3, 2026) |
| `core-modules/*/Readme/README.md` | Core module functional specifications (4 modules) |
| `ui-ux/presentation/UI-UX-Presentation.html` | UI/UX slide presentation (browser) |
| `ui-ux/presentation/UI-UX-Presentation.pptx` | UI/UX slide presentation (PowerPoint) |
| `ui-ux/Readme/README.md` | UI/UX overview & shared design system |
| `ui-ux/web/Readme/README.md` | Web UI/UX — Citizen Portal, Agency, Admin |
| `ui-ux/mobile/Readme/README.md` | Mobile UI/UX — Verification App, PWA |
| `frontend/web/Readme/README.md` | Web frontend — Citizen Portal, Agency, Admin |
| `frontend/mobile/Readme/README.md` | Mobile Verification App + Citizen PWA |
| `backend/Readme/README.md` | Backend architecture, API endpoints, services |
| `database/Readme/README.md` | Database schema, ER diagram, indexes |
| `business-logic/Readme/README.md` | State machines, validation rules, workflows |

---

## Repository Status

> **Current status:** Planning / Proposal phase  
> Implementation has not yet started. This repository contains the project proposal and documentation.

---

*Prepared by Legend Myanmar Technology — July 2026*
