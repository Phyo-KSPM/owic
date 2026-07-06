# Backend Architecture & API Specification

**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Version:** 1.0

---

## Table of Contents

- [Overview](#overview)
- [Architecture Pattern](#architecture-pattern)
- [Recommended Tech Stack](#recommended-tech-stack)
- [Service Modules](#service-modules)
- [API Design](#api-design)
- [Authentication & Authorization](#authentication--authorization)
- [Core API Endpoints](#core-api-endpoints)
- [External Integrations](#external-integrations)
- [Background Jobs & Queues](#background-jobs--queues)
- [File Storage](#file-storage)
- [Security](#security)
- [Deployment](#deployment)
- [Project Structure](#project-structure)

---

## Overview

Backend သည် d-OWIC ecosystem ၏ **ဗဟို လုပ်ငန်းမှု engine** ဖြစ်ပြီး —

- RESTful API ဖြင့် frontend/mobile apps နှင့် ချိတ်ဆက်
- Application workflow orchestration
- Document processing (OCR, virus scan)
- Payment webhook handling
- Digital pass generation & cryptographic signing
- External G2G integrations (Immigration, Central Bank, Banks)
- Audit logging

**မြန်မာဘာသာ:** အလုပ်သမား လျှောက်လွှာမှ digital pass ထုတ်ပေးသည်အထိ business workflow အားလုံးကို server-side တွင် စီမံခန့်ခွဲသည်။

---

## Architecture Pattern

### Phase 1 — Modular Monolith (Recommended for PoC & Phase 1)

```
┌─────────────────────────────────────────────────────────┐
│                    API Gateway / Load Balancer             │
└────────────────────────────┬────────────────────────────┘
                             │
┌────────────────────────────▼────────────────────────────┐
│                  d-OWIC Backend (Monolith)               │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ │
│  │ Auth     │ │ App      │ │ Document │ │ Payment  │ │
│  │ Module   │ │ Workflow │ │ Service  │ │ Service  │ │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ │
│  │ Agency   │ │ Verify   │ │ Pass     │ │ Notify   │ │
│  │ Module   │ │ Engine   │ │ Service  │ │ Service  │ │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ │
└────────────────────────────┬────────────────────────────┘
         │              │              │
    PostgreSQL      Redis          S3/MinIO
```

### Phase 2+ — Extractable Services

High-load modules ကို ခွဲထုတ်နိုင်သည်:
- Verification Engine (async workers)
- Document/OCR Service
- Notification Service
- Pass Signing Service (HSM isolated)

---

## Recommended Tech Stack

| Layer | Technology | Rationale |
|-------|------------|-----------|
| Runtime | **Node.js 20 LTS** | Team familiarity, async I/O |
| Framework | **NestJS** | Modular structure, DI, guards, OpenAPI |
| Language | **TypeScript** | Type safety |
| ORM | **Prisma** or **TypeORM** | Migrations, type-safe queries |
| Database | **PostgreSQL 15+** | ACID, JSON support, government standard |
| Cache | **Redis** | Sessions, queues, rate limiting |
| Queue | **BullMQ** (Redis) | Async jobs |
| Object Storage | **MinIO** / S3-compatible | Document files |
| Search | **PostgreSQL FTS** (Phase 1) | Application search |
| API Docs | **Swagger / OpenAPI 3** | Inter-ministry integration |
| Logging | **Winston** + structured JSON | Audit compliance |
| Monitoring | **Prometheus** + **Grafana** | Ops dashboard |

---

## Service Modules

| Module | Responsibility |
|--------|----------------|
| **AuthService** | Login, OTP, MFA, JWT, RBAC |
| **WorkerService** | Worker profiles, registration |
| **ApplicationService** | OWIC application CRUD, state machine |
| **DocumentService** | Upload, OCR trigger, virus scan, versioning |
| **AgencyService** | Agency accounts, job orders, quota |
| **VerificationService** | Automated checks (agency, passport, remittance) |
| **TrainingService** | LMS modules, progress, quiz scoring |
| **PaymentService** | Fee calculation, gateway integration, webhooks |
| **PassService** | OWIC pass generation, QR signing, revocation |
| **BiometricService** | Booking slots, center management, e-ID link |
| **ReviewService** | Ministry queue, approve/reject, assignment |
| **AuditService** | Immutable audit log writer |
| **NotificationService** | SMS, email, in-app notifications |
| **SyncService** | Mobile app offline cache, revocation sync |
| **IntegrationService** | Immigration, Central Bank, Bank APIs |
| **ReportService** | Analytics, scheduled reports |
| **ConfigService** | System parameters, fee tables |

---

## API Design

### Conventions

| Aspect | Standard |
|--------|----------|
| Base URL | `https://api.d-owic.gov.mm/v1` |
| Format | JSON |
| Auth | `Authorization: Bearer <jwt>` |
| Pagination | `?page=1&limit=20` → `{ data, meta: { total, page } }` |
| Errors | RFC 7807 Problem Details |
| Idempotency | `Idempotency-Key` header for payments |
| Versioning | URL path `/v1` |

### Standard Response

```json
{
  "success": true,
  "data": { },
  "meta": { "page": 1, "total": 100 }
}
```

### Error Response

```json
{
  "success": false,
  "error": {
    "code": "QUOTA_EXCEEDED",
    "message": "Job order quota is full",
    "details": { "jobOrderId": "JO-2026-001234" }
  }
}
```

---

## Authentication & Authorization

### JWT Claims

```json
{
  "sub": "user-uuid",
  "role": "worker | agency_officer | review_officer | admin",
  "agencyId": "optional",
  "permissions": ["applications:read", "applications:approve"]
}
```

### Guards (NestJS)

| Guard | Usage |
|-------|-------|
| `JwtAuthGuard` | All protected routes |
| `RolesGuard` | Role-based access |
| `AgencyIsolationGuard` | Agency can only access own data |
| `AuditGuard` | Log PII access automatically |

---

## Core API Endpoints

### Auth

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/worker/otp/request` | Request OTP for worker login |
| POST | `/auth/worker/otp/verify` | Verify OTP, return JWT |
| POST | `/auth/agency/login` | Agency staff login |
| POST | `/auth/admin/login` | Ministry officer login + MFA |
| POST | `/auth/refresh` | Refresh access token |
| POST | `/auth/logout` | Invalidate session |

### Workers & Applications

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workers/register` | Register worker account |
| GET | `/workers/me` | Current worker profile |
| POST | `/applications` | Create application draft |
| GET | `/applications/:id` | Get application detail |
| PATCH | `/applications/:id` | Update application |
| POST | `/applications/:id/submit` | Submit for agency review |
| GET | `/applications/:id/timeline` | Status history |
| POST | `/applications/:id/withdraw` | Withdraw application |

### Documents

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/applications/:id/documents/presign` | Get upload presigned URL |
| POST | `/applications/:id/documents` | Register uploaded document |
| GET | `/applications/:id/documents` | List documents |
| GET | `/documents/:id` | Get document metadata |
| GET | `/documents/:id/download` | Presigned download URL |
| POST | `/documents/:id/confirm-ocr` | Worker confirms OCR data |

### Agency

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/agency/job-orders` | List job orders |
| POST | `/agency/job-orders` | Create job order |
| PATCH | `/agency/job-orders/:id` | Update job order |
| POST | `/agency/job-orders/:id/publish` | Publish job order |
| GET | `/agency/applicants` | Applicant queue |
| POST | `/agency/applicants/:id/verify` | Approve/reject applicant |
| GET | `/agency/quota` | Quota dashboard data |

### Admin / Review

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/admin/queue` | Review work queue |
| GET | `/admin/applications/:id` | Full application for review |
| POST | `/admin/applications/:id/review` | Approve/reject/resubmit |
| GET | `/admin/agencies` | Agency management |
| PATCH | `/admin/agencies/:id/license` | Update license status |
| GET | `/admin/passes` | Pass registry search |
| POST | `/admin/passes/:id/revoke` | Revoke pass |
| GET | `/admin/audit-logs` | Audit log query |

### Training (LMS)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/training/modules` | List modules for worker |
| GET | `/training/modules/:id` | Module detail + video URL |
| POST | `/training/modules/:id/progress` | Update watch progress |
| POST | `/training/modules/:id/quiz` | Submit quiz answers |

### Payment

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/payments/calculate/:applicationId` | Fee breakdown |
| POST | `/payments/initiate` | Start payment session |
| POST | `/payments/webhook/kbzpay` | KBZPay callback |
| POST | `/payments/webhook/wavemoney` | WaveMoney callback |
| GET | `/payments/:id/receipt` | Payment receipt |

### Digital Pass

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/passes/me` | Worker's active pass |
| GET | `/passes/:owicId` | Pass detail |
| GET | `/passes/:owicId/pdf` | Download PDF |
| GET | `/passes/:owicId/wallet` | Wallet format file |

### Mobile Verification (Officer App)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/verify/online` | Real-time pass verification |
| GET | `/sync/revocations` | Revocation list delta |
| GET | `/sync/registry-delta` | Pass cache delta |
| GET | `/keys/public` | Ministry public keys |
| POST | `/scan/log` | Upload scan events (batch) |

### Biometric Booking

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/biometric/centers` | List centers |
| GET | `/biometric/centers/:id/slots` | Available slots |
| POST | `/biometric/bookings` | Create booking |
| PATCH | `/biometric/bookings/:id` | Reschedule/cancel |

---

## External Integrations

| System | Protocol | Purpose |
|--------|----------|---------|
| Ministry of Immigration | REST / SOAP (G2G) | Passport validation |
| Central Bank of Myanmar | REST API | Remittance verification |
| Commercial Banks | REST API | Remittance lookup, tax |
| National e-ID | OAuth 2.0 / REST | Identity + biometrics |
| KBZPay / WaveMoney / MPU / OnePay | REST + Webhooks | Payments |
| SMS Gateway | HTTP API | OTP, notifications |
| OCR Service | Internal / AWS Textract | Passport parsing |
| HSM (Hardware Security Module) | PKCS#11 | Private key signing for QR |

### Integration Adapter Pattern

```typescript
interface PassportValidator {
  validate(passportNumber: string, name: string): Promise<ValidationResult>;
}

class ImmigrationPassportAdapter implements PassportValidator { ... }
class MockPassportAdapter implements PassportValidator { ... } // dev/test
```

---

## Background Jobs & Queues

| Job | Trigger | Action |
|-----|---------|--------|
| `ocr.process` | Document uploaded | Run OCR, save extracted fields |
| `verify.run` | Application submitted | Run verification engine checks |
| `notify.send` | Status change | SMS/email/in-app notification |
| `pass.generate` | Application approved | Generate pass, sign QR, store PDF |
| `pass.revoke.sync` | Pass revoked | Push to mobile sync cache |
| `payment.reconcile` | Daily cron | Match gateway vs treasury |
| `report.generate` | Scheduled | Build Ministry reports |
| `sla.check` | Hourly cron | Flag overdue applications |

### Queue Priorities

1. `critical` — pass revocation sync, payment webhooks
2. `high` — OCR, verification engine
3. `normal` — notifications, reports
4. `low` — analytics aggregation

---

## File Storage

| Bucket | Content | Access |
|--------|---------|--------|
| `documents` | Uploaded worker documents | Presigned URLs, encrypted |
| `passes` | Generated PDF passes | Worker download only |
| `agency-letters` | System-generated letters | Agency + admin |
| `training` | Video files | CDN + signed URLs |
| `reports` | Generated reports | Admin only |

### Document Processing Pipeline

```
Upload → Virus Scan → Store → OCR Queue → Extract Fields
  → Auto-Verify Rules → Update Document Status
```

---

## Security

| Layer | Implementation |
|-------|----------------|
| Transport | TLS 1.3 only |
| Data at rest | AES-256 (DB + object storage) |
| PII | Field-level encryption for passport, NRC |
| Signing | HSM for Ministry private key (never in app code) |
| Rate limiting | Redis — 100 req/min per IP (public), per user (auth) |
| Input validation | class-validator + Zod DTOs |
| SQL injection | Parameterized queries (ORM) |
| CORS | Whitelist frontend domains only |
| Secrets | Vault / environment injection — never in repo |

---

## Deployment

### Infrastructure (Government Cloud)

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Load       │────►│  API Server │────►│  PostgreSQL │
│  Balancer   │     │  (×2 HA)    │     │  (Primary + │
└─────────────┘     └──────┬──────┘     │   Replica)  │
                           │            └─────────────┘
                    ┌──────▼──────┐     ┌─────────────┐
                    │  Worker     │────►│  Redis      │
                    │  Processes  │     └─────────────┘
                    └─────────────┘     ┌─────────────┐
                           │            │  MinIO      │
                           └───────────►│  (Storage)  │
                                        └─────────────┘
```

### Environment Variables

```env
DATABASE_URL=
REDIS_URL=
S3_ENDPOINT=
JWT_SECRET=
HSM_SLOT_ID=
IMMIGRATION_API_URL=
CENTRAL_BANK_API_URL=
SMS_API_KEY=
```

### Health Checks

- `GET /health` — liveness
- `GET /health/ready` — DB, Redis, S3 connectivity

---

## Project Structure

```
backend/
├── src/
│   ├── main.ts
│   ├── app.module.ts
│   ├── modules/
│   │   ├── auth/
│   │   ├── workers/
│   │   ├── applications/
│   │   ├── documents/
│   │   ├── agency/
│   │   ├── admin/
│   │   ├── training/
│   │   ├── payments/
│   │   ├── passes/
│   │   ├── biometric/
│   │   ├── verification/
│   │   ├── notifications/
│   │   ├── sync/
│   │   ├── integrations/
│   │   └── audit/
│   ├── common/
│   │   ├── guards/
│   │   ├── decorators/
│   │   ├── filters/
│   │   └── interceptors/
│   └── config/
├── prisma/
│   ├── schema.prisma
│   └── migrations/
├── test/
├── docker-compose.yml
└── package.json
```

---

## Related Documentation

- [Database Design](../../database/Readme/README.md)
- [Business Logic](../../business-logic/Readme/README.md)
- [Frontend Web](../../frontend/web/Readme/README.md)
- [Frontend Mobile](../../frontend/mobile/Readme/README.md)

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
