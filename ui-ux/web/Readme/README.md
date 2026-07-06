# UI/UX Design — Web

**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Platform:** Web (Responsive / Desktop)  
**Applications:** Citizen Portal, Agency Dashboard, Admin Review Console  
**Version:** 1.0

---

## Table of Contents

- [Overview](#overview)
- [Applications & Layout Strategy](#applications--layout-strategy)
- [Information Architecture](#information-architecture)
- [Screen Inventory](#screen-inventory)
- [User Flows](#user-flows)
- [Web Component Library](#web-component-library)
- [Responsive Breakpoints](#responsive-breakpoints)
- [Accessibility (Web)](#accessibility-web)
- [Wireframe Guidelines](#wireframe-guidelines)

---

## Overview

Web UI/UX သည် d-OWIC ၏ **၃ ခု** browser-based application ကို ဖုံးလွှမ်းသည်:

| Application | Layout | Primary Device |
|-------------|--------|----------------|
| **Citizen Portal** | Mobile-first responsive | Smartphone browser |
| **Agency Dashboard** | Desktop-first sidebar layout | Laptop / desktop |
| **Admin Review Console** | Desktop-first split-panel | Government desktop |

Shared design tokens: [UI/UX Overview](../../Readme/README.md)

**မြန်မာဘာသာ:** Citizen Portal ကို phone browser အတွက် mobile-first ဒီဇိုင်း; Agency နှင့် Admin ကို desktop workflow အတွက် optimize လုပ်ထားသည်။

---

## Applications & Layout Strategy

### Citizen Portal — Mobile-First Web

```
┌─────────────────────────┐
│  Header (logo, lang)    │
├─────────────────────────┤
│                         │
│  Main Content           │
│  (single column)        │
│                         │
├─────────────────────────┤
│  Bottom Nav (mobile)    │
│  Home | App | Pass | ?  │
└─────────────────────────┘
```

- Single column layout on `xs` / `sm`
- Bottom navigation on mobile (< 768px)
- Top navigation + sidebar on tablet/desktop (optional)
- Large touch targets (44px min)
- Camera capture for document upload

### Agency Dashboard — Desktop Sidebar

```
┌──────┬──────────────────────────────────┐
│ Side │  Top bar (agency name, user)     │
│ bar  ├──────────────────────────────────┤
│ Nav  │  Content area                    │
│      │  (tables, forms, charts)         │
│      │                                  │
└──────┴──────────────────────────────────┘
```

- Persistent left sidebar (collapsible on tablet)
- Data tables with sort, filter, pagination
- Modal dialogs for verification actions
- KPI cards on dashboard home

### Admin Console — Desktop Split-Panel

```
┌──────┬──────────────────────────────────┐
│ Side │  Review Queue / Dashboard        │
│ bar  ├──────────────┬───────────────────┤
│      │  Document    │  Checklist +      │
│      │  Viewer      │  Actions Panel    │
│      │  (60%)       │  (40%)            │
└──────┴──────────────┴───────────────────┘
```

- Split view for application review (critical UX)
- Document viewer with zoom + annotation
- Keyboard shortcuts for power users
- Dense data tables with priority indicators

---

## Information Architecture

```
Web Applications
├── Citizen Portal (/)
│   ├── /login, /signup
│   ├── /dashboard
│   ├── /application/*
│   ├── /documents
│   ├── /biometric
│   ├── /training
│   ├── /payment
│   ├── /pass
│   └── /help
├── Agency Dashboard (/agency)
│   ├── /dashboard
│   ├── /job-orders
│   ├── /applicants
│   ├── /quota
│   ├── /reports
│   └── /settings
└── Admin Console (/admin)
    ├── /dashboard
    ├── /queue
    ├── /applications/[id]/review
    ├── /agencies
    ├── /passes
    ├── /fraud
    ├── /audit-logs
    └── /config
```

---

## Screen Inventory

### Citizen Portal (Mobile Web)

| Screen ID | Screen Name | Key Elements |
|-----------|-------------|--------------|
| CP-01 | Landing / Login | National ID / Passport login, language toggle |
| CP-02 | Signup Wizard | Step indicator, identity verification |
| CP-03 | Dashboard | Progress bar, pending actions, notifications |
| CP-04 | Application Form | Agency select, job order link, destination |
| CP-05 | Document Upload | Checklist, camera capture, OCR preview |
| CP-06 | Biometric Booking | Calendar, center list, slot picker, QR check-in |
| CP-07 | Assessment Status | Check marks per verification item |
| CP-08 | Training Module List | Video thumbnails, progress % |
| CP-09 | Training Player | Video player, quiz overlay |
| CP-10 | Payment | Fee breakdown, gateway selector |
| CP-11 | Digital Pass | QR display, download PDF, wallet save |
| CP-12 | Application Timeline | Status history with timestamps |
| CP-13 | Help & FAQ | Viber/Telegram links, searchable FAQ |

### Agency Dashboard (Desktop Web)

| Screen ID | Screen Name | Key Elements |
|-----------|-------------|--------------|
| AG-01 | Agency Dashboard | KPI cards, pending verifications |
| AG-02 | Job Order List | Filter, create button, status badges |
| AG-03 | Job Order Form | Multi-step form, quota indicator |
| AG-04 | Applicant List | Data table, filters, export |
| AG-05 | Applicant Detail | Verification checklist, document viewer |
| AG-06 | Quota Dashboard | Charts by destination |
| AG-07 | License & Compliance | Expiry alerts, renewal form |
| AG-08 | Reports | Charts, date range picker, export |

### Admin Console (Desktop Web)

| Screen ID | Screen Name | Key Elements |
|-----------|-------------|--------------|
| AD-01 | Admin Dashboard | Volume charts, SLA alerts |
| AD-02 | Review Queue | Priority sort, assign, bulk actions |
| AD-03 | Application Review | Split view: docs + checklist + timeline |
| AD-04 | Document Viewer | Zoom, annotate, side-by-side OCR |
| AD-05 | Agency Management | License CRUD, quota allocation |
| AD-06 | Pass Registry | Search, revoke, re-issue |
| AD-07 | Fraud Investigation | Case detail, evidence panel |
| AD-08 | Audit Log Viewer | Filterable immutable log table |
| AD-09 | System Config | Fee tables, policy parameters |

---

## User Flows

### Flow 1 — Worker Application (Citizen Portal)

```
Login → Dashboard → New Application → Upload Documents → Submit
  → Status Tracking → Training → Payment → Digital Pass
```

**UX notes:**
- Progress stepper visible at all times
- Pending actions highlighted on dashboard
- Push/SMS notification deep-links to relevant screen

### Flow 2 — Agency Verification

```
Login → Applicant Queue → Applicant Detail → Checklist → Approve/Reject
```

**UX notes:**
- Queue sorted by SLA urgency (red badge for overdue)
- One-click document open from checklist
- Reject requires reason code selection

### Flow 3 — Ministry Review

```
Login → Work Queue → Split Review Screen → Approve/Reject
```

**UX notes:**
- OCR comparison panel side-by-side with document
- Fraud flags shown as banner at top
- Keyboard: `A` approve, `R` reject, `Tab` next document

### Web Error States

| Scenario | UI Treatment |
|----------|--------------|
| Document rejected | Red badge + inline comment + re-upload button |
| Payment failed | Toast error + retry CTA |
| Session expired | Modal redirect to login |
| Form validation | Inline field errors, scroll to first error |

---

## Web Component Library

### Shared Web Components

| Component | Variants | Used In |
|-----------|----------|---------|
| `Button` | primary, secondary, danger, ghost | All |
| `Input` | text, phone, NRC, passport masks | Citizen, Agency |
| `Select` | searchable, multi | All forms |
| `FileUpload` | drag-drop (desktop), camera (mobile web) | Citizen |
| `StatusBadge` | pending, approved, rejected | All |
| `ProgressStepper` | horizontal | Citizen wizard |
| `DataTable` | sort, filter, paginate | Agency, Admin |
| `DocumentViewer` | PDF, image, split-pane | Agency, Admin |
| `QRDisplay` | static | Citizen pass |
| `Modal` | confirm, form | All |
| `Timeline` | vertical | Citizen, Admin |
| `KPICard` | with trend | Agency, Admin dashboard |
| `Sidebar` | collapsible | Agency, Admin |
| `Toast` | success, warning, error | All |

### Citizen Portal Specific

- `ApplicationProgressCard` — dashboard hero with % complete
- `DocumentChecklistItem` — icon + status + upload/camera button
- `TrainingModuleCard` — thumbnail + lock state + progress ring
- `FeeBreakdownTable` — itemized payment rows
- `DigitalPassCard` — pass visual with QR + download actions
- `BottomNav` — mobile navigation bar

### Admin Specific

- `ReviewChecklistPanel` — officer approval checklist
- `OCRComparisonPanel` — extracted vs entered field diff
- `SplitReviewLayout` — document + action panel
- `AuditLogRow` — expandable immutable log entry
- `FraudFlagBanner` — top alert on flagged cases
- `PriorityQueueBadge` — flight date urgency indicator

---

## Responsive Breakpoints

| Name | Width | Target |
|------|-------|--------|
| `xs` | < 480px | Mobile phones — Citizen Portal primary |
| `sm` | 480–768px | Large phones |
| `md` | 768–1024px | Tablets — Agency sidebar collapses |
| `lg` | 1024–1440px | Laptops — Agency, Admin primary |
| `xl` | > 1440px | Large monitors — Admin review |

### Typography Scale (Web)

| Element | Mobile (xs) | Desktop (lg+) |
|---------|-------------|---------------|
| H1 | 24px | 32px |
| H2 | 20px | 24px |
| Body | 16px | 16px |
| Caption | 14px | 14px |
| Button | 16px bold | 16px bold |

### Citizen Portal Responsive Behavior

| Breakpoint | Navigation | Layout |
|------------|------------|--------|
| xs–sm | Bottom nav | Single column, full width cards |
| md+ | Top nav optional | Max-width container 720px centered |

---

## Accessibility (Web)

| Requirement | Implementation |
|-------------|----------------|
| Color contrast | 4.5:1 minimum (WCAG AA) |
| Touch targets | 44×44px on Citizen Portal |
| Keyboard navigation | Full tab order on Agency + Admin |
| Focus indicators | Visible 2px focus ring |
| Screen readers | ARIA labels, live regions for status updates |
| Error messages | Text + icon, not color alone |
| Video captions | Myanmar subtitles on training videos |
| Zoom | Support 200% without horizontal scroll |

---

## Wireframe Guidelines

### Fidelity by Phase

| Phase | Deliverable |
|-------|-------------|
| PoC (30 days) | Low-fi Citizen Portal happy path + Admin review split |
| Phase 1 | Mid-fi all screens + Figma component library |
| Phase 2+ | High-fi interactive prototypes |

### Web Deliverables Checklist

- [ ] Citizen Portal — all CP-01 to CP-13 wireframes (mobile)
- [ ] Agency Dashboard — all AG-01 to AG-08 wireframes (desktop)
- [ ] Admin Console — all AD-01 to AD-09 wireframes (desktop)
- [ ] Interactive prototype: Citizen application flow
- [ ] Interactive prototype: Admin split-screen review
- [ ] Responsive breakpoint specs for Citizen Portal
- [ ] Empty state illustrations for all list views
- [ ] Error state designs for payment and upload failures

---

## Related Documentation

- [UI/UX Overview](../../Readme/README.md)
- [UI/UX Mobile](../mobile/Readme/README.md)
- [Frontend Web](../../../frontend/web/Readme/README.md)
- [Citizen Portal](../../../core-modules/citizen-portal/Readme/README.md)
- [Agency Dashboard](../../../core-modules/agency-employer-dashboard/Readme/README.md)
- [Admin Console](../../../core-modules/admin-review-console/Readme/README.md)

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
