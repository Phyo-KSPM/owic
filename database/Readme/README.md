# Database Design

**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**DBMS:** PostgreSQL 15+  
**Version:** 1.0

---

## Table of Contents

- [Overview](#overview)
- [Design Principles](#design-principles)
- [Entity Relationship Diagram](#entity-relationship-diagram)
- [Core Tables](#core-tables)
- [Supporting Tables](#supporting-tables)
- [Indexes](#indexes)
- [Enums & Status Values](#enums--status-values)
- [Data Security](#data-security)
- [Migration Strategy](#migration-strategy)
- [Sample Queries](#sample-queries)

---

## Overview

d-OWIC database သည် အောက်ပါ domain များကို သိမ်းဆည်းသည်:

- Workers (အလုပ်သမားများ)
- Applications (OWIC လျှောက်လွှာများ)
- Agencies & Job Orders
- Documents & OCR results
- Payments & Fees
- Training (LMS) progress
- Digital Passes & Revocations
- Ministry users & Audit logs
- Biometric bookings
- Mobile scan logs

**မြန်မာဘာသာ:** OWIC လျှောက်လွှာ တစ်ခုလုံး၏ lifecycle နှင့် audit trail အားလုံးကို relational model ဖြင့် စနစ်တကျ သိမ်းဆည်းသည်။

---

## Design Principles

| Principle | Implementation |
|-----------|----------------|
| Normalization | 3NF for transactional data |
| Audit trail | Separate immutable `audit_logs` table |
| Soft delete | `deleted_at` on sensitive entities |
| UUIDs | Primary keys as UUID v4 |
| Timestamps | `created_at`, `updated_at` on all tables |
| Status history | `application_status_history` for timeline |
| PII isolation | Encrypted columns for passport, NRC |
| Multi-tenancy | `agency_id` scoping for agency data |

---

## Entity Relationship Diagram

```
┌─────────────┐       ┌──────────────────┐       ┌─────────────┐
│   workers   │──1:N──│   applications   │──N:1──│  agencies   │
└─────────────┘       └────────┬─────────┘       └──────┬──────┘
                               │                        │
                    ┌──────────┼──────────┐              │1:N
                    │          │          │         ┌────▼────┐
              ┌─────▼───┐ ┌───▼────┐ ┌───▼───┐    │job_orders│
              │documents│ │payments│ │training│    └─────────┘
              └─────────┘ └────────┘ │progress│
                    │                └────────┘
              ┌─────▼─────┐    ┌─────────────┐
              │ocr_results│    │  owic_passes │
              └───────────┘    └──────┬──────┘
                                      │
                               ┌──────▼──────┐
                               │scan_logs    │
                               └─────────────┘

┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│ admin_users │    │ audit_logs   │    │biometric_   │
│             │    │ (immutable)  │    │bookings     │
└─────────────┘    └──────────────┘    └─────────────┘
```

---

## Core Tables

### `workers`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | Worker ID |
| `nrc` | VARCHAR(50) ENCRYPTED | National Registration Card |
| `passport_number` | VARCHAR(20) ENCRYPTED | Passport number |
| `full_name` | VARCHAR(200) | Legal name |
| `full_name_mm` | VARCHAR(200) | Myanmar name |
| `date_of_birth` | DATE | DOB |
| `gender` | ENUM | male, female, other |
| `phone` | VARCHAR(20) | Mobile (OTP) |
| `email` | VARCHAR(100) NULL | Optional email |
| `address` | TEXT | Residential address |
| `photo_url` | VARCHAR(500) | Profile photo path |
| `national_eid_linked` | BOOLEAN | e-ID biometrics linked |
| `status` | ENUM | active, suspended, deleted |
| `created_at` | TIMESTAMPTZ | |
| `updated_at` | TIMESTAMPTZ | |

### `applications`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | Application ID |
| `reference_no` | VARCHAR(20) UNIQUE | APP-2026-00012345 |
| `worker_id` | UUID FK → workers | Applicant |
| `agency_id` | UUID FK → agencies | Linked agency |
| `job_order_id` | UUID FK → job_orders | Linked job order |
| `destination_country` | CHAR(2) | ISO country code |
| `application_type` | ENUM | new, renewal |
| `status` | ENUM | See status enum below |
| `submitted_at` | TIMESTAMPTZ NULL | Submission timestamp |
| `agency_verified_at` | TIMESTAMPTZ NULL | |
| `agency_verified_by` | UUID NULL | Agency officer |
| `ministry_approved_at` | TIMESTAMPTZ NULL | |
| `ministry_approved_by` | UUID FK → admin_users NULL | |
| `assigned_officer_id` | UUID FK → admin_users NULL | |
| `flight_date` | DATE NULL | For priority queue |
| `rejection_reason_code` | VARCHAR(50) NULL | |
| `rejection_note` | TEXT NULL | |
| `created_at` | TIMESTAMPTZ | |
| `updated_at` | TIMESTAMPTZ | |

### `agencies`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `license_number` | VARCHAR(50) UNIQUE | Ministry license |
| `name` | VARCHAR(200) | Registered name |
| `license_expiry` | DATE | |
| `status` | ENUM | pending, active, suspended, revoked |
| `contact_phone` | VARCHAR(20) | |
| `contact_email` | VARCHAR(100) | |
| `address` | TEXT | |
| `compliance_score` | DECIMAL(5,2) | 0-100 |
| `total_quota` | INT | Agency-wide quota |
| `created_at` | TIMESTAMPTZ | |
| `updated_at` | TIMESTAMPTZ | |

### `job_orders`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `reference_no` | VARCHAR(20) UNIQUE | JO-2026-001234 |
| `agency_id` | UUID FK → agencies | |
| `destination_country` | CHAR(2) | |
| `employer_name` | VARCHAR(200) | |
| `job_title` | VARCHAR(100) | |
| `job_category` | VARCHAR(50) | |
| `positions_total` | INT | Quota slots |
| `positions_filled` | INT DEFAULT 0 | |
| `positions_pending` | INT DEFAULT 0 | Reserved in pipeline |
| `salary_amount` | DECIMAL(12,2) | |
| `salary_currency` | CHAR(3) | |
| `contract_duration_months` | INT | |
| `status` | ENUM | draft, published, active, closed, expired |
| `valid_from` | DATE | |
| `valid_until` | DATE | |
| `created_at` | TIMESTAMPTZ | |
| `updated_at` | TIMESTAMPTZ | |

### `documents`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `application_id` | UUID FK → applications | |
| `document_type` | ENUM | passport, contract, visa, medical, agency_letter, remittance |
| `file_path` | VARCHAR(500) | Object storage key |
| `file_name` | VARCHAR(200) | Original filename |
| `file_size` | INT | Bytes |
| `mime_type` | VARCHAR(50) | |
| `version` | INT DEFAULT 1 | Re-upload increments |
| `status` | ENUM | pending, uploaded, auto_verified, rejected, approved |
| `rejection_note` | TEXT NULL | |
| `uploaded_by` | UUID | Worker or agency user |
| `reviewed_by` | UUID NULL | Officer who reviewed |
| `virus_scan_status` | ENUM | pending, clean, infected |
| `created_at` | TIMESTAMPTZ | |

### `ocr_results`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `document_id` | UUID FK → documents UNIQUE | |
| `extracted_data` | JSONB | Parsed fields |
| `confidence_scores` | JSONB | Per-field confidence |
| `worker_confirmed` | BOOLEAN DEFAULT false | |
| `confirmed_at` | TIMESTAMPTZ NULL | |
| `processed_at` | TIMESTAMPTZ | |

### `owic_passes`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `owic_id` | VARCHAR(20) UNIQUE | OWIC-2026-00012345 |
| `application_id` | UUID FK → applications UNIQUE | |
| `worker_id` | UUID FK → workers | |
| `passport_hash` | VARCHAR(64) | SHA-256 hash |
| `destination_country` | CHAR(2) | |
| `agency_id` | UUID FK → agencies | |
| `employer_name` | VARCHAR(200) | |
| `issue_date` | DATE | |
| `expiry_date` | DATE | |
| `qr_payload` | JSONB | Signed QR data |
| `signature` | TEXT | Cryptographic signature |
| `pdf_path` | VARCHAR(500) | Generated PDF |
| `status` | ENUM | valid, expired, revoked, suspended |
| `revoked_at` | TIMESTAMPTZ NULL | |
| `revoked_by` | UUID NULL | |
| `revocation_reason` | TEXT NULL | |
| `issued_at` | TIMESTAMPTZ | |
| `created_at` | TIMESTAMPTZ | |

---

## Supporting Tables

### `agency_users`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `agency_id` | UUID FK | |
| `email` | VARCHAR(100) UNIQUE | |
| `password_hash` | VARCHAR(200) | |
| `full_name` | VARCHAR(100) | |
| `role` | ENUM | admin, officer, viewer |
| `mfa_enabled` | BOOLEAN | |
| `status` | ENUM | active, inactive |
| `last_login_at` | TIMESTAMPTZ | |

### `admin_users`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `employee_id` | VARCHAR(20) UNIQUE | |
| `email` | VARCHAR(100) UNIQUE | |
| `password_hash` | VARCHAR(200) | |
| `full_name` | VARCHAR(100) | |
| `role` | ENUM | sysadmin, director, review_officer, compliance, fraud, helpdesk, auditor |
| `mfa_enabled` | BOOLEAN DEFAULT true | |
| `status` | ENUM | active, inactive |
| `department` | VARCHAR(100) | |

### `payments`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `application_id` | UUID FK | |
| `amount_total` | DECIMAL(12,2) | |
| `currency` | CHAR(3) DEFAULT 'MMK' | |
| `fee_breakdown` | JSONB | Itemized fees |
| `gateway` | ENUM | kbzpay, wavemoney, mpu, onepay |
| `gateway_transaction_id` | VARCHAR(100) | |
| `status` | ENUM | pending, processing, paid, failed, refunded |
| `paid_at` | TIMESTAMPTZ NULL | |
| `receipt_path` | VARCHAR(500) NULL | |
| `idempotency_key` | VARCHAR(100) UNIQUE | |

### `training_modules` & `training_progress`

```sql
-- training_modules
id, title, title_mm, description, video_url, duration_minutes,
quiz_questions JSONB, passing_score, is_mandatory, sort_order, status

-- training_progress
id, application_id FK, module_id FK, watch_progress_pct,
quiz_score, quiz_attempts, status (not_started, in_progress, passed, failed),
completed_at
```

### `biometric_centers` & `biometric_bookings`

```sql
-- biometric_centers
id, name, address, city, capacity_per_slot, status

-- biometric_bookings
id, application_id FK, center_id FK, slot_date, slot_time,
status (booked, completed, cancelled, no_show), check_in_qr, booked_at
```

### `verification_results`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `application_id` | UUID FK | |
| `check_type` | ENUM | agency_license, job_quota, passport, remittance, tax |
| `status` | ENUM | pass, fail, warning, pending |
| `details` | JSONB | API response summary |
| `checked_at` | TIMESTAMPTZ | |

### `application_status_history`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `application_id` | UUID FK | |
| `from_status` | VARCHAR(50) NULL | |
| `to_status` | VARCHAR(50) | |
| `changed_by` | UUID NULL | User who triggered |
| `changed_by_type` | ENUM | worker, agency, system, admin |
| `note` | TEXT NULL | |
| `created_at` | TIMESTAMPTZ | |

### `audit_logs` (Append-Only)

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `actor_id` | UUID | Who performed action |
| `actor_type` | ENUM | worker, agency_user, admin_user, system |
| `actor_role` | VARCHAR(50) | |
| `action` | VARCHAR(100) | e.g. application.approve |
| `resource_type` | VARCHAR(50) | e.g. application, document, pass |
| `resource_id` | UUID | |
| `before_state` | JSONB NULL | |
| `after_state` | JSONB NULL | |
| `ip_address` | INET | |
| `user_agent` | TEXT | |
| `justification` | TEXT NULL | Override reason |
| `created_at` | TIMESTAMPTZ | Immutable |

### `scan_logs`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `owic_id` | VARCHAR(20) | |
| `officer_id` | UUID FK → admin_users | |
| `device_id` | VARCHAR(100) | |
| `location_code` | VARCHAR(50) | RGN-AIRPORT-01 |
| `result` | ENUM | valid, expired, revoked, forged, not_found, offline_cached |
| `verification_mode` | ENUM | online, offline |
| `action_taken` | ENUM | confirmed, denied, flagged |
| `denial_reason_code` | VARCHAR(50) NULL | |
| `note` | TEXT NULL | |
| `scanned_at` | TIMESTAMPTZ | |
| `synced_at` | TIMESTAMPTZ NULL | |

### `agency_quota_allocations`

| Column | Type | Description |
|--------|------|-------------|
| `id` | UUID PK | |
| `agency_id` | UUID FK | |
| `destination_country` | CHAR(2) | |
| `quota_limit` | INT | |
| `quota_used` | INT DEFAULT 0 | |
| `period_start` | DATE | |
| `period_end` | DATE | |

### `system_config`

| Column | Type | Description |
|--------|------|-------------|
| `key` | VARCHAR(100) PK | e.g. fee.processing.thailand |
| `value` | JSONB | Config value |
| `description` | TEXT | |
| `updated_by` | UUID | |
| `updated_at` | TIMESTAMPTZ | |

---

## Indexes

| Table | Index | Purpose |
|-------|-------|---------|
| `applications` | `(worker_id, status)` | Worker's active application |
| `applications` | `(agency_id, status)` | Agency applicant queue |
| `applications` | `(status, submitted_at)` | Admin review queue |
| `applications` | `(assigned_officer_id, status)` | Officer workload |
| `applications` | `reference_no` UNIQUE | Public lookup |
| `job_orders` | `(agency_id, status)` | Agency job order list |
| `documents` | `(application_id, document_type)` | Document checklist |
| `owic_passes` | `owic_id` UNIQUE | QR lookup |
| `owic_passes` | `(status, expiry_date)` | Expiry batch jobs |
| `audit_logs` | `(actor_id, created_at)` | Officer audit query |
| `audit_logs` | `(resource_type, resource_id)` | Resource history |
| `scan_logs` | `(owic_id, scanned_at)` | Duplicate scan detection |
| `scan_logs` | `(officer_id, scanned_at)` | Shift reports |

---

## Enums & Status Values

### Application Status State Machine

```
draft
  → submitted
  → agency_verification
  → agency_approved | agency_rejected
  → ministry_review
  → assessment_running
  → training_required
  → payment_pending
  → approved
  → pass_issued
  → rejected | withdrawn (terminal)
```

| Status | Description |
|--------|-------------|
| `draft` | Worker editing |
| `submitted` | Awaiting agency |
| `agency_verification` | Agency reviewing |
| `agency_approved` | Forwarded to Ministry |
| `agency_rejected` | Returned to worker |
| `ministry_review` | Officer reviewing |
| `assessment_running` | Auto-checks in progress |
| `training_required` | LMS incomplete |
| `payment_pending` | Awaiting payment |
| `approved` | Ready for pass issuance |
| `pass_issued` | Complete |
| `rejected` | Terminal — denied |
| `withdrawn` | Terminal — worker withdrew |

---

## Data Security

| Measure | Implementation |
|---------|----------------|
| PII encryption | `pgcrypto` or application-level AES for passport, NRC |
| Row-level security | Agency users see only `agency_id` scoped rows |
| Audit immutability | `audit_logs` — INSERT only, no UPDATE/DELETE |
| Backup | Daily full + WAL archiving |
| Retention | Per Ministry policy — archive after N years |
| Masking | Views with masked passport for agency role |

---

## Migration Strategy

| Phase | Action |
|-------|--------|
| PoC | Core tables: workers, applications, documents, passes |
| Phase 1 | Full schema + agency + admin + payments |
| Phase 2 | scan_logs, verification_results, integration staging tables |
| Phase 3 | Analytics views, reporting materialized views |

### Tooling

- **Prisma Migrate** or **Flyway** for version-controlled migrations
- Seed data for dev: test agencies, officers, training modules
- No production data in dev/staging

---

## Sample Queries

### Admin Review Queue

```sql
SELECT a.reference_no, w.full_name, a.destination_country,
       a.submitted_at, a.status
FROM applications a
JOIN workers w ON w.id = a.worker_id
WHERE a.status = 'ministry_review'
ORDER BY a.flight_date ASC NULLS LAST, a.submitted_at ASC
LIMIT 50;
```

### Agency Quota Utilization

```sql
SELECT destination_country,
       quota_limit, quota_used,
       ROUND(quota_used::numeric / quota_limit * 100, 1) AS utilization_pct
FROM agency_quota_allocations
WHERE agency_id = $1 AND period_end >= CURRENT_DATE;
```

### Pass Revocation List (Mobile Sync)

```sql
SELECT owic_id, revoked_at, revocation_reason
FROM owic_passes
WHERE status = 'revoked'
  AND revoked_at > $last_sync_timestamp;
```

---

## Related Documentation

- [Backend API](../backend/Readme/README.md)
- [Business Logic](../business-logic/Readme/README.md)
- [Core Modules](../../core-modules/)

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
