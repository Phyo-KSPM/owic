# Mobile Verification App

**Module:** Mobile Verification App (လေဆိပ်/နယ်စပ် စစ်ဆေးရေး App)  
**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Primary Users:** Airport immigration officials, border control officers

---

## Table of Contents

- [Module Purpose](#module-purpose)
- [Target Users & Deployment](#target-users--deployment)
- [Functional Scope](#functional-scope)
- [QR Code Scanning & Verification](#qr-code-scanning--verification)
- [Offline Verification Mode](#offline-verification-mode)
- [Verification Results & Actions](#verification-results--actions)
- [Pass Details Display](#pass-details-display)
- [Sync & Data Management](#sync--data-management)
- [Security & Device Management](#security--device-management)
- [Fraud Detection at Point of Check](#fraud-detection-at-point-of-check)
- [Operational Workflow](#operational-workflow)
- [Integrations](#integrations)
- [Business Rules](#business-rules)
- [Non-Functional Requirements](#non-functional-requirements)
- [Deployment Plan](#deployment-plan)

---

## Module Purpose

Mobile Verification App သည် **လေဆိပ်နှင့် နယ်စပ် immigration ဝန်ထမ်းများ** အတွက် အလုပ်သမား၏ **Digital OWIC Pass** ကို QR code scan ဖြင့် အတည်ပြုရန် ရည်ရွယ်သော mobile application ဖြစ်သည်။

Physical smart card အစား —

- Cryptographically-signed QR code ကို scan ဖြင့် ချက်ချင်း အတည်ပြု
- Central database နှင့် ချိတ်ဆက်၍ pass validity စစ်ဆေး
- **Offline-capable** — အင်တာနက် မရှိသော နယ်စပ်ဒေသများတွင်လည်း အလုပ်လုပ်နိုင်
- အတုအယောင် OWIC card လိမ်လည်မှု ကာကွယ်ရေး

**မြန်မာဘာသာ အကျဉ်းချုပ်:** ထွက်ခွာမည့် အလုပ်သမားတွင် တရားဝင် OWIC ရှိ/မရှိ ချက်ချင်း စစ်ဆေးနိုင်ရန် immigration officer များ လက်ကိုင်ဆောင်သော app ဖြစ်သည်။

---

## Target Users & Deployment

### User Roles

| Role | Permissions |
|------|-------------|
| **Immigration Officer** | Scan QR, view pass details, record verification |
| **Border Control Officer** | Same as immigration officer |
| **Supervisor** | View shift logs, override flags, device management |
| **App Administrator** | Device provisioning, key sync, app updates |

### Deployment Locations

| Phase | Location | Timeline |
|-------|----------|----------|
| **Phase 2 (Pilot)** | Yangon International Airport | Months 4–5 |
| **Phase 2 (Pilot)** | Mandalay International Airport | Months 4–5 |
| **Phase 3+** | Land border checkpoints | Nationwide rollout |
| **Future** | Additional international airports | Expansion |

### Device Requirements

| Requirement | Specification |
|-------------|---------------|
| Platform | Android (primary), iOS (optional) |
| Camera | Rear camera with autofocus for QR scanning |
| Connectivity | Wi-Fi / 4G (offline mode when unavailable) |
| Storage | Minimum 500MB for offline revocation list |
| Security | Device encryption, screen lock, MDM enrollment |

---

## Functional Scope

```
┌────────────────────────────────────────────────────────────────┐
│              Mobile Verification App                            │
├──────────────┬──────────────┬──────────────┬───────────────────┤
│  QR Scanner  │  Signature   │  Offline     │  Pass Details     │
│              │  Verify      │  Cache       │  Display          │
├──────────────┼──────────────┼──────────────┼───────────────────┤
│  Scan Log    │  Alert/Flag  │  Sync Engine │  Device Mgmt      │
└──────────────┴──────────────┴──────────────┴───────────────────┘
```

| Feature | Summary |
|---------|---------|
| QR Scanning | Fast camera-based QR code capture |
| Cryptographic Verification | Validate Ministry private key signature |
| Online Lookup | Real-time central database check |
| Offline Mode | Verify against cached pass registry |
| Pass Display | Worker photo, name, destination, validity |
| Scan Logging | Audit trail of every scan event |

---

## QR Code Scanning & Verification

### Scan Flow

```
Officer Opens App → Authenticates → Scan QR on Worker's Digital Pass
        ↓
Parse QR Payload (OWIC ID, worker data hash, signature, timestamp)
        ↓
Verify Cryptographic Signature (Ministry public key on device)
        ↓
Check Revocation List (local cache + online if available)
        ↓
Display Result: VALID / INVALID / EXPIRED / REVOKED / OFFLINE-CACHED
        ↓
Log Scan Event → Sync to Central Server
```

### QR Payload Structure

| Field | Description |
|-------|-------------|
| `owic_id` | Unique OWIC identifier |
| `passport_hash` | Hashed passport number (not plaintext) |
| `worker_name` | Display name |
| `destination` | Employment destination country |
| `issue_date` | Pass issuance date |
| `expiry_date` | Pass expiration date |
| `signature` | Ministry private key signature over payload |
| `token` | Optional dynamic verification token (time-limited) |

### Signature Verification

1. App holds Ministry **public key** (distributed via secure provisioning)
2. Signature over QR payload verified locally — **no network required for crypto check**
3. Any tampered data → signature invalid → **FORGED** result immediately
4. Public key rotation supported via app update / sync

### Verification Speed Target

- Scan to result display: **< 2 seconds**
- Supports continuous scanning mode for high-throughput departure gates

---

## Offline Verification Mode

### Why Offline Matters

လေဆိပ်နှင့် နယ်စပ် အချို့ဒေသများတွင် network coverage မတည်ငြိမ်နိုင်သဖြင့် offline verification အရေးကြီးသည်။

### Offline Architecture

```
┌─────────────────┐         ┌──────────────────────┐
│  Mobile App     │◄───────►│  Local Cache DB      │
│                 │         │  - Public keys       │
│                 │         │  - Revocation list   │
│                 │         │  - Recent valid passes│
└────────┬────────┘         └──────────────────────┘
         │ Sync when online
         ▼
┌─────────────────┐
│  d-OWIC Central │
│  Server         │
└─────────────────┘
```

### Offline Capabilities

| Capability | Offline Behavior |
|------------|------------------|
| **Signature Verify** | Fully offline — uses cached public key |
| **Revocation Check** | Against locally cached revocation list (periodic sync) |
| **Pass Details** | Display data embedded in signed QR payload |
| **Expiry Check** | Offline date comparison |
| **New Issuance Lookup** | Not available offline — shows "Online verification recommended" |

### Offline Limitations & Indicators

| Scenario | App Behavior |
|----------|--------------|
| Pass issued after last sync | `OFFLINE_UNKNOWN` — officer may use secondary ID check |
| Revoked after last sync | May show VALID until sync — mitigated by frequent sync |
| Network restored | Auto-sync pending scan logs and refresh cache |

### Sync Schedule

- **Automatic sync:** Every 15 minutes when online
- **Manual sync:** Officer-triggered refresh button
- **On app launch:** Full cache refresh if online
- **Revocation list:** Priority sync — target latency < 5 minutes from Admin revocation

---

## Verification Results & Actions

### Result States

| Result | Color | Meaning | Officer Action |
|--------|-------|---------|----------------|
| **VALID** | Green | Pass authentic, not expired, not revoked | Allow departure |
| **EXPIRED** | Orange | Pass past expiry date | Deny — refer to Ministry |
| **REVOKED** | Red | Pass revoked by Ministry | Deny — detain per protocol |
| **FORGED** | Red | Signature invalid or data tampered | Deny — fraud alert |
| **NOT_FOUND** | Red | OWIC ID not in registry (online check) | Deny — investigate |
| **OFFLINE_CACHED** | Yellow | Valid per offline cache; online not confirmed | Proceed with caution / secondary check |
| **OFFLINE_UNKNOWN** | Yellow | Cannot confirm — issued after cache date | Secondary ID verification required |

### Officer Actions After Scan

| Action | Description |
|--------|-------------|
| **Confirm Departure** | Log successful verification — worker cleared |
| **Deny Departure** | Log denial with reason code |
| **Flag for Investigation** | Escalate to supervisor / fraud team |
| **Secondary ID Check** | Record manual passport verification |
| **Add Note** | Free-text officer observation |
| **Re-scan** | Scan again if QR damaged or unclear |

### Denial Reason Codes

| Code | Reason |
|------|--------|
| `EXPIRED_PASS` | OWIC pass expired |
| `REVOKED_PASS` | Pass revoked |
| `FORGED_PASS` | Invalid signature |
| `IDENTITY_MISMATCH` | Photo/identity does not match worker |
| `NOT_IN_REGISTRY` | Pass not found in central database |
| `OFFLINE_UNCONFIRMED` | Could not verify online |
| `OTHER` | Officer free-text required |

---

## Pass Details Display

### Information Shown to Officer (Post-Scan)

| Field | Source |
|-------|--------|
| Worker Photo | QR payload / central database |
| Full Name | QR payload |
| OWIC ID | QR payload |
| Passport Number (partial) | Masked: ****1234 |
| Destination Country | QR payload |
| Employer / Agency | Central database (online) or cached |
| Issue Date | QR payload |
| Expiry Date | QR payload |
| Pass Status | Valid / Expired / Revoked |
| Verification Timestamp | App-generated |
| Verification Mode | Online / Offline |

### Privacy Controls

- Full passport number not displayed by default (masked)
- Officer can request full detail with supervisor PIN (logged)
- Screen auto-lock after 30 seconds of inactivity
- Screenshot prevention on verification result screen

---

## Sync & Data Management

### Data Synced to Device

| Dataset | Update Frequency | Size Estimate |
|---------|------------------|---------------|
| Ministry public keys | On app update + daily | < 1 KB |
| Revocation list | Every 15 min (online) | Variable |
| Recent pass registry snapshot | Daily full + incremental | Up to 500 MB |
| Officer account credentials | On login | Minimal |
| App configuration | On sync | < 10 KB |

### Data Synced from Device to Server

| Data | Purpose |
|------|---------|
| Scan logs | Audit and analytics |
| Denial records | Compliance reporting |
| Fraud flags | Investigation queue |
| Device health metrics | MDM monitoring |
| Sync status | Cache freshness tracking |

### Cache Management

- Automatic purge of expired passes from local cache
- Storage limit enforcement — oldest entries purged first
- Cache integrity checksum on each sync

---

## Security & Device Management

### App Security

| Control | Implementation |
|---------|----------------|
| **Officer Authentication** | Username + password + MFA (or biometric) |
| **Session Timeout** | 15 minutes inactivity |
| **Device Binding** | App tied to provisioned device ID |
| **Certificate Pinning** | Prevent MITM on API calls |
| **Root/Jailbreak Detection** | App refuses to run on compromised devices |
| **Encrypted Local Storage** | SQLite/SQLCipher for cache |
| **Remote Wipe** | MDM can wipe app data if device lost |

### Key Management

- Ministry public key distributed via secure provisioning channel
- Key rotation: new key pushed before old key expires
- Compromised device: remote deactivation via MDM

### Scan Audit Trail

Every scan logged with:
```
Timestamp | Officer ID | Device ID | Location | OWIC ID | Result
| Verification Mode (online/offline) | Action Taken | GPS (if enabled)
```

---

## Fraud Detection at Point of Check

### Real-Time Fraud Indicators

| Indicator | Detection |
|-----------|-----------|
| **Invalid Signature** | Cryptographic failure — immediate FORGED |
| **Revoked Pass** | In revocation list |
| **Duplicate Scan** | Same OWIC scanned at different location within impossible timeframe |
| **Expired Pass** | Date check |
| **Photo Mismatch** | Officer manual flag |
| **Screen Display (not real pass)** | Officer training — check for screen glare patterns |

### Alert Escalation

- FORGED or REVOKED result → optional automatic alert to Admin Console
- Supervisor notification for flagged cases
- Daily fraud summary report to Ministry

---

## Operational Workflow

### Typical Airport Departure Check

```
1. Worker presents Digital OWIC Pass (phone screen or printed PDF)
2. Officer opens Mobile Verification App
3. Officer scans QR code
4. App displays VALID (green) within 2 seconds
5. Officer visually confirms photo matches worker
6. Officer taps "Confirm Departure"
7. Scan logged — worker proceeds to boarding
```

### High-Volume Mode

- Continuous scan mode — no tap required between scans
- Audio feedback: beep on VALID, alarm on INVALID
- Queue counter on supervisor dashboard

### Shift Management

- Officer logs in at shift start
- Shift summary: total scans, valid, denied, flagged
- Officer logs out — session closed, sync forced

---

## Integrations

| System / Module | Integration |
|-----------------|-------------|
| **Admin Review Console** | Pass registry, revocation propagation |
| **Citizen Portal** | Source of issued digital passes |
| **d-OWIC API Server** | Online verification, sync endpoints |
| **MDM Platform** | Device provisioning, remote wipe, updates |
| **Immigration Systems** | (Future) Cross-reference with departure records |

### API Endpoints (Conceptual)

| Endpoint | Purpose |
|----------|---------|
| `POST /verify/online` | Real-time pass lookup |
| `GET /sync/revocations` | Download revocation list |
| `GET /sync/registry-delta` | Incremental pass cache update |
| `POST /scan/log` | Upload scan events |
| `GET /keys/public` | Ministry public key distribution |

---

## Business Rules

| Rule | Description |
|------|-------------|
| **Signature Required** | Pass without valid signature always FORGED |
| **Revocation Priority** | Revoked pass always denied regardless of expiry |
| **Offline Fallback** | Offline VALID requires officer photo ID cross-check |
| **No Officer Bypass** | Cannot manually mark VALID without successful scan |
| **Log Mandatory** | Every scan must be logged — no silent verification |
| **Device Provisioning** | Only MDM-provisioned devices can run app |
| **Location Binding** | Device registered to specific airport/border post |
| **Shift Accountability** | All scans attributed to logged-in officer |

---

## Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| **Scan Speed** | < 2 seconds scan to result |
| **Offline Cache** | Support 48+ hours offline operation |
| **Battery** | Full shift (8 hours) on single charge with scanning |
| **Durability** | Operate in outdoor border conditions (sunlight-readable) |
| **Availability** | App functional 99.9% (offline mode as fallback) |
| **Sync Latency** | Revocation effective on devices within 5 minutes |
| **Concurrency** | 50+ simultaneous scanners per airport |

---

## Deployment Plan

### Phase 2 — Pilot (Months 4–5)

| Task | Detail |
|------|--------|
| Device procurement | Ruggedized Android tablets/phones |
| MDM enrollment | All devices registered and secured |
| Officer training | 2-day training per location |
| Public key provisioning | Initial key distribution |
| Cache seeding | Full pass registry download |
| Parallel operation | Run alongside legacy physical card check during pilot |
| Go-live | Yangon + Mandalay international airports |

### Phase 3 — Nationwide (Month 6+)

- Expand to land border checkpoints
- Additional airport deployment
- Legacy physical card phase-out timeline (policy decision)
- 24/7 helpdesk for officer technical support

### Training Curriculum

1. App installation and login
2. QR scanning best practices
3. Interpreting verification results
4. Offline mode limitations
5. Fraud indicators and escalation
6. Privacy and data handling
7. Device care and reporting loss/theft

---

## Related Modules

- [Citizen Portal](../../citizen-portal/Readme/README.md) — Source of digital passes presented for scanning
- [Admin Review Console](../../admin-review-console/Readme/README.md) — Pass issuance and revocation control
- [Agency Employer Dashboard](../../agency-employer-dashboard/Readme/README.md) — Upstream verification pipeline

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
