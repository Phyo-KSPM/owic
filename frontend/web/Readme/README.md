# Frontend — Web Application

**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Scope:** Citizen Portal, Agency Dashboard, Admin Review Console (Web)  
**Version:** 1.0

---

## Table of Contents

- [Overview](#overview)
- [Recommended Tech Stack](#recommended-tech-stack)
- [Project Structure](#project-structure)
- [Applications](#applications)
- [Routing & Pages](#routing--pages)
- [State Management](#state-management)
- [API Integration](#api-integration)
- [Authentication](#authentication)
- [Key Features Implementation](#key-features-implementation)
- [Build & Deployment](#build--deployment)
- [Testing Strategy](#testing-strategy)

---

## Overview

Web frontend သည် d-OWIC ၏ **၃ ခု** user-facing web application ပါဝင်သည်:

| App | Users | Priority |
|-----|-------|----------|
| **Citizen Portal** | Migrant workers | Mobile-first PWA |
| **Agency Dashboard** | Recruitment agencies | Desktop-first |
| **Admin Console** | Ministry officers | Desktop-first |

**မြန်မာဘာသာ:** Citizen Portal ကို phone browser မှ အသုံးပြုရန် mobile-first ဒီဇိုင်း; Agency နှင့် Admin ကို desktop workflow အတွက် optimize လုပ်ထားသည်။

---

## Recommended Tech Stack

| Layer | Technology | Rationale |
|-------|------------|-----------|
| Framework | **Next.js 14+** (App Router) | SSR, routing, API routes, PWA support |
| Language | **TypeScript** | Type safety for government system |
| UI Library | **React 18+** | Component ecosystem |
| Styling | **Tailwind CSS** + design tokens | Rapid UI, consistent spacing |
| Component Kit | **shadcn/ui** or custom | Accessible primitives |
| Forms | **React Hook Form** + **Zod** | Validation schemas |
| Data Fetching | **TanStack Query** | Caching, refetch, optimistic updates |
| Tables | **TanStack Table** | Admin/agency data grids |
| Charts | **Recharts** | Dashboard analytics |
| PDF Viewer | **react-pdf** | Document review |
| i18n | **next-intl** | Myanmar + English |
| PWA | **next-pwa** | Citizen Portal offline pass view |

### Monorepo Option (Recommended)

```
frontend/
├── apps/
│   ├── citizen-portal/     # Next.js app
│   ├── agency-dashboard/   # Next.js app
│   └── admin-console/      # Next.js app
├── packages/
│   ├── ui/                 # Shared components
│   ├── api-client/         # Typed API SDK
│   ├── types/              # Shared TypeScript types
│   └── utils/              # Shared utilities
└── package.json            # Turborepo / pnpm workspaces
```

---

## Project Structure

### Citizen Portal (`apps/citizen-portal`)

```
src/
├── app/                    # Next.js App Router
│   ├── (auth)/
│   │   ├── login/
│   │   └── signup/
│   ├── (portal)/
│   │   ├── dashboard/
│   │   ├── application/
│   │   │   ├── new/
│   │   │   └── [id]/
│   │   ├── documents/
│   │   ├── biometric/
│   │   ├── training/
│   │   ├── payment/
│   │   └── pass/
│   ├── help/
│   └── layout.tsx
├── components/
│   ├── ui/                 # Base components
│   ├── forms/
│   ├── documents/
│   ├── training/
│   └── pass/
├── hooks/
├── lib/
│   ├── api.ts
│   └── auth.ts
├── stores/
└── types/
```

### Agency Dashboard (`apps/agency-dashboard`)

```
src/app/
├── dashboard/
├── job-orders/
│   ├── page.tsx
│   ├── new/
│   └── [id]/
├── applicants/
│   ├── page.tsx
│   └── [id]/verify/
├── quota/
├── reports/
└── settings/
```

### Admin Console (`apps/admin-console`)

```
src/app/
├── dashboard/
├── queue/
├── applications/[id]/review/
├── agencies/
├── passes/
├── fraud/
├── audit-logs/
├── reports/
└── config/
```

---

## Applications

### 1. Citizen Portal

| Feature | Frontend Responsibility |
|---------|------------------------|
| Signup/Login | OTP flow, passport/NRC input masks |
| Application wizard | Multi-step form with progress stepper |
| Document upload | Drag-drop, camera API, upload progress |
| OCR preview | Display parsed fields for user confirmation |
| Biometric booking | Calendar component, slot picker |
| LMS | Video player (HLS), quiz component |
| Payment | Gateway redirect / embedded widget |
| Digital pass | QR render, PDF download, wallet deep link |
| Notifications | Toast + notification center |

### 2. Agency Dashboard

| Feature | Frontend Responsibility |
|---------|------------------------|
| Job order CRUD | Form wizards, validation |
| Applicant table | Filterable data grid, export CSV |
| Verification UI | Checklist form, document side panel |
| Quota charts | Bar/pie charts by destination |
| Agency letter | Preview generated PDF |

### 3. Admin Console

| Feature | Frontend Responsibility |
|---------|------------------------|
| Review queue | Sortable priority list, bulk select |
| Split review screen | Document viewer + checklist + timeline |
| OCR comparison | Side-by-side diff view |
| Pass registry | Search, revoke modal with confirmation |
| Audit logs | Immutable log table with filters |
| System config | Admin forms for fees, SLA, modules |

---

## Routing & Pages

### Citizen Portal Routes

| Route | Page | Auth |
|-------|------|------|
| `/login` | Login | Public |
| `/signup` | Registration wizard | Public |
| `/dashboard` | Worker dashboard | Protected |
| `/application/new` | New application | Protected |
| `/application/[id]` | Application detail | Protected |
| `/documents` | Document manager | Protected |
| `/biometric/book` | Booking calendar | Protected |
| `/training` | LMS module list | Protected |
| `/training/[moduleId]` | Video + quiz | Protected |
| `/payment` | Payment checkout | Protected |
| `/pass` | Digital OWIC pass | Protected |
| `/help` | FAQ & support | Public |

### Agency Dashboard Routes

| Route | Page | Auth |
|-------|------|------|
| `/dashboard` | Agency home | Agency |
| `/job-orders` | Job order list | Agency |
| `/job-orders/new` | Create job order | Agency Admin |
| `/applicants` | Applicant queue | Agency |
| `/applicants/[id]` | Verify applicant | Agency Officer |
| `/quota` | Quota dashboard | Agency |
| `/reports` | Reports | Agency |

### Admin Console Routes

| Route | Page | Auth |
|-------|------|------|
| `/dashboard` | Ministry overview | Admin |
| `/queue` | Review work queue | Officer |
| `/applications/[id]/review` | Full review screen | Officer |
| `/agencies` | Agency management | Compliance |
| `/passes` | Pass registry | Admin |
| `/fraud` | Fraud cases | Fraud Officer |
| `/audit-logs` | Audit viewer | Auditor |
| `/config` | System settings | Sysadmin |

---

## State Management

| State Type | Solution | Examples |
|------------|----------|----------|
| Server state | TanStack Query | Applications, documents, queue |
| Auth state | Context + httpOnly cookie | User session, roles |
| Form state | React Hook Form | Wizards, verification forms |
| UI state | Zustand (lightweight) | Sidebar open, modal state |
| Offline cache | Service Worker + IndexedDB | Digital pass view (Citizen) |

### Query Key Convention

```typescript
['applications', applicationId]
['applications', applicationId, 'documents']
['job-orders', { agencyId, status }]
['review-queue', { priority, officerId }]
['pass', owicId]
```

---

## API Integration

### API Client Pattern

```typescript
// packages/api-client/src/applications.ts
export const applicationsApi = {
  getById: (id: string) => client.get<Application>(`/applications/${id}`),
  submit: (id: string) => client.post(`/applications/${id}/submit`),
  uploadDocument: (id: string, file: File, type: DocType) =>
    client.upload(`/applications/${id}/documents`, { file, type }),
};
```

### Error Handling

| HTTP Code | UI Behavior |
|-----------|-------------|
| 400 | Show field-level validation errors |
| 401 | Redirect to login |
| 403 | Show "access denied" page |
| 404 | Not found state |
| 409 | Conflict toast (e.g., quota exceeded) |
| 500 | Generic error + retry button |

### Real-Time Updates (Optional Phase 2)

- WebSocket or SSE for application status changes
- Admin queue live refresh
- Notification push to Citizen Portal dashboard

---

## Authentication

| App | Method |
|-----|--------|
| Citizen Portal | Passport/NRC + OTP; National e-ID OAuth (future) |
| Agency Dashboard | License number + email/password + MFA |
| Admin Console | Government SSO / email + password + MFA (required) |

### Token Strategy

- Access token: short-lived JWT in memory
- Refresh token: httpOnly secure cookie
- Role claims: `worker`, `agency_officer`, `agency_admin`, `review_officer`, `admin`, `auditor`

### Route Guards

```typescript
// Middleware example
if (route.startsWith('/admin') && !hasRole('review_officer')) {
  redirect('/unauthorized');
}
```

---

## Key Features Implementation

### Document Upload

1. Client-side validation (type, size)
2. Presigned URL from backend → direct upload to object storage
3. Progress bar via XMLHttpRequest / fetch upload events
4. Poll OCR status → display extracted fields
5. User confirms → save to application

### OCR Confirmation UI

```
┌─────────────────────────────────────┐
│ Passport OCR Results                │
├──────────────┬──────────────────────┤
│ Field        │ Extracted Value  ✎   │
│ Name         │ MA HLA               │
│ Passport No  │ MB1234567            │
│ Expiry       │ 15/08/2030           │
├──────────────┴──────────────────────┤
│ [Confirm]  [Edit Manually]          │
└─────────────────────────────────────┘
```

### Digital Pass Display

- Render QR with `qrcode.react` or canvas
- Ministry-signed payload from API (never client-generated)
- PDF download via blob URL
- Apple/Google Wallet — backend generates `.pkpass` / JWT link

### Admin Document Review

- Split pane: left = document viewer, right = checklist + actions
- PDF.js for in-browser rendering
- Annotation layer (canvas overlay) for officer marks
- Keyboard shortcuts: `A` approve doc, `R` reject, `→` next doc

---

## Build & Deployment

| Environment | URL Pattern | Hosting |
|-------------|-------------|---------|
| Development | `localhost:3000/3001/3002` | Local |
| Staging | `staging-*.d-owic.gov.mm` | Government cloud |
| Production | `portal.d-owic.gov.mm`, `agency.*`, `admin.*` | Government cloud / private |

### CI/CD Pipeline

```
Lint → Type Check → Unit Tests → Build → E2E (staging) → Deploy
```

### Environment Variables

```env
NEXT_PUBLIC_API_URL=
NEXT_PUBLIC_CITIZEN_URL=
NEXT_PUBLIC_PAYMENT_KBZ_KEY=
NEXT_PUBLIC_SENTRY_DSN=
```

---

## Testing Strategy

| Level | Tool | Coverage Target |
|-------|------|-----------------|
| Unit | Vitest + Testing Library | Components, hooks, utils |
| Integration | MSW (mock API) | Form flows, API client |
| E2E | Playwright | Critical paths per app |
| Visual | Chromatic (optional) | Design system regression |
| Accessibility | axe-core | WCAG AA on all pages |

### Critical E2E Paths

1. Citizen: signup → upload docs → submit application
2. Agency: verify applicant → approve
3. Admin: review application → approve → pass issued
4. Citizen: complete training → pay → view digital pass

---

## Related Documentation

- [UI/UX Overview](../../ui-ux/Readme/README.md)
- [UI/UX Web](../../ui-ux/web/Readme/README.md)
- [Frontend Mobile](../mobile/Readme/README.md)
- [Backend](../../backend/Readme/README.md)
- [Business Logic](../../business-logic/Readme/README.md)

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
