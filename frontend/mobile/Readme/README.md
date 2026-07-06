# Frontend — Mobile Application

**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Scope:** Mobile Verification App (native) + Citizen Portal PWA  
**Version:** 1.0

---

## Table of Contents

- [Overview](#overview)
- [Applications](#applications)
- [Recommended Tech Stack](#recommended-tech-stack)
- [Mobile Verification App](#mobile-verification-app)
- [Citizen Portal PWA](#citizen-portal-pwa)
- [Project Structure](#project-structure)
- [Offline Architecture](#offline-architecture)
- [QR Scanning Implementation](#qr-scanning-implementation)
- [Security](#security)
- [Device Management (MDM)](#device-management-mdm)
- [Build & Deployment](#build--deployment)
- [Testing Strategy](#testing-strategy)

---

## Overview

Mobile frontend သည် **၂ ခု** ပါဝင်သည်:

| App | Type | Primary Users |
|-----|------|---------------|
| **Mobile Verification App** | Native (Android primary) | Immigration / border officers |
| **Citizen Portal PWA** | Progressive Web App | Migrant workers on mobile |

**မြန်မာဘာသာ:** Immigration officers အတွက် native app (offline + camera performance); အလုပ်သမားများအတွက် browser မှ install လုပ်နိုင်သော PWA။

---

## Applications

### Mobile Verification App

- QR code scanning at airports and borders
- Cryptographic signature verification (offline-capable)
- Pass validity check against central registry
- Scan logging and sync
- MDM-managed government devices

### Citizen Portal PWA

- Subset of Citizen Portal optimized for mobile web
- Installable to home screen
- Offline viewing of digital OWIC pass (cached)
- Camera access for document upload
- Push notifications (Phase 2)

---

## Recommended Tech Stack

### Mobile Verification App

| Layer | Technology | Rationale |
|-------|------------|-----------|
| Framework | **React Native** or **Flutter** | Cross-platform; RN if team knows React |
| Language | TypeScript / Dart | Type safety |
| QR Scanner | `react-native-vision-camera` + ML Kit | Fast, reliable scanning |
| Crypto | `react-native-quick-crypto` / native module | Signature verification |
| Local DB | **WatermelonDB** or **SQLite (SQLCipher)** | Offline cache |
| State | Zustand / Riverpod | Lightweight |
| Navigation | React Navigation | Standard |
| MDM | Samsung Knox / Microsoft Intune SDK | Device management |

### Citizen Portal PWA

| Layer | Technology |
|-------|------------|
| Base | Next.js PWA (shared with web Citizen Portal) |
| Service Worker | Workbox |
| Offline storage | IndexedDB (pass cache) |
| Camera | `navigator.mediaDevices.getUserMedia` |
| Push | Web Push API (Phase 2) |

---

## Mobile Verification App

### Screen Map

```
Login → Home (Scan CTA) → Scanner → Result → Action
                              ↓
                         Scan History
                         Sync Status
                         Shift Summary
```

### Core Screens

| Screen | Implementation Notes |
|--------|---------------------|
| **Login** | Username/password + MFA; device ID sent to backend |
| **Scanner** | Full-screen camera; QR frame overlay; torch toggle |
| **Result** | Large color banner (green/red/yellow); haptic feedback |
| **Pass Detail** | Worker photo, masked passport, destination |
| **Actions** | Confirm Departure / Deny / Flag — large touch buttons |
| **History** | FlatList of shift scans with result icons |
| **Sync** | Last sync timestamp, pending upload count, manual refresh |

### Scan Flow (Technical)

```typescript
// Pseudocode
async function onQRScanned(payload: string) {
  const parsed = parseQRPayload(payload);
  const sigValid = verifySignature(parsed, ministryPublicKey); // offline OK

  if (!sigValid) return showResult('FORGED');

  if (isExpired(parsed.expiryDate)) return showResult('EXPIRED');

  const revoked = await checkRevocationList(parsed.owicId); // cache first
  if (revoked) return showResult('REVOKED');

  if (isOnline()) {
    const online = await api.verifyOnline(parsed.owicId);
    if (!online.found) return showResult('NOT_FOUND');
    return showResult('VALID', online.details);
  }

  return showResult('OFFLINE_CACHED', parsed);
}
```

### Performance Targets

| Metric | Target |
|--------|--------|
| Scan to result | < 2 seconds |
| Camera startup | < 1 second |
| Offline verify | < 500ms (crypto + cache) |
| Battery (8hr shift) | Continuous use supported |

### High-Volume Mode

- Continuous scanning without tap between scans
- Audio: success beep / failure alarm
- Optional hardware scanner integration (Phase 3)

---

## Citizen Portal PWA

### PWA Manifest

```json
{
  "name": "d-OWIC Citizen Portal",
  "short_name": "d-OWIC",
  "start_url": "/dashboard",
  "display": "standalone",
  "background_color": "#1B4F8A",
  "theme_color": "#1B4F8A",
  "lang": "my",
  "icons": [{ "src": "/icons/icon-512.png", "sizes": "512x512" }]
}
```

### Offline Capabilities

| Feature | Offline Support |
|---------|-----------------|
| View digital pass | Yes (cached in IndexedDB) |
| View application status | Last cached state |
| Upload documents | No — queue for when online (Phase 2) |
| Payment | No |
| Training videos | Download for offline (Phase 2) |

### Service Worker Strategy

| Resource | Strategy |
|----------|----------|
| App shell | CacheFirst |
| API calls | NetworkFirst with fallback |
| Digital pass | CacheFirst (user-specific) |
| Static assets | StaleWhileRevalidate |

### Mobile-Specific UX

- Bottom navigation: Home, Application, Pass, Help
- Camera capture for document upload (rear camera default)
- Large touch targets (44px minimum)
- Myanmar font optimization for low-end devices
- Low-bandwidth mode: reduced images, no auto-play video

---

## Project Structure

### React Native Verification App

```
mobile-verification/
├── src/
│   ├── screens/
│   │   ├── LoginScreen.tsx
│   │   ├── ScannerScreen.tsx
│   │   ├── ResultScreen.tsx
│   │   ├── HistoryScreen.tsx
│   │   └── SyncScreen.tsx
│   ├── components/
│   │   ├── QRScanner.tsx
│   │   ├── ResultBanner.tsx
│   │   └── PassDetailCard.tsx
│   ├── services/
│   │   ├── api.ts
│   │   ├── crypto.ts
│   │   ├── sync.ts
│   │   └── database.ts
│   ├── store/
│   ├── hooks/
│   └── utils/
├── android/
├── ios/                    # Optional Phase 2
└── app.json
```

---

## Offline Architecture

```
┌─────────────────────────────────────────┐
│           Mobile Verification App        │
├─────────────────────────────────────────┤
│  Scanner UI                              │
├──────────────┬──────────────────────────┤
│ Crypto Layer │ Local DB (SQLCipher)      │
│ (public key) │ - revocations             │
│              │ - pass snapshot delta     │
│              │ - pending scan logs       │
├──────────────┴──────────────────────────┤
│  Sync Engine (background task)           │
│  - every 15 min when online              │
│  - on app launch                         │
│  - on officer logout                     │
└─────────────────────────────────────────┘
```

### Sync Endpoints

| Endpoint | Direction | Data |
|----------|-----------|------|
| `GET /sync/revocations` | Server → App | Revocation list |
| `GET /sync/registry-delta` | Server → App | Pass cache updates |
| `GET /keys/public` | Server → App | Ministry public keys |
| `POST /scan/log` | App → Server | Batch scan events |

### Conflict Handling

- Scan logs queued locally if offline → batch upload on reconnect
- Duplicate log detection on server (idempotency key per scan)
- Cache stale indicator shown to officer if sync > 1 hour old

---

## QR Scanning Implementation

### QR Payload Format

```json
{
  "v": 1,
  "owic_id": "OWIC-2026-00012345",
  "name": "MA HLA",
  "passport_hash": "sha256:abc...",
  "destination": "TH",
  "issue_date": "2026-07-01",
  "expiry_date": "2028-07-01",
  "sig": "base64_ed25519_signature..."
}
```

### Scanner UX

- Auto-focus on QR detection
- Vibration on successful read
- Debounce duplicate scans (2 second cooldown per same OWIC ID)
- Manual entry fallback for damaged QR (supervisor PIN required)

### Anti-Spoofing

- Detect screen-displayed QR (brightness/glare training for officers)
- Dynamic token refresh on Citizen Portal (optional enhanced security)
- Photo comparison prompt after VALID result

---

## Security

| Control | Implementation |
|---------|----------------|
| Root/jailbreak detection | Block app launch |
| Certificate pinning | All API calls |
| Encrypted storage | SQLCipher for local DB |
| Screenshot block | FLAG_SECURE on result screen (Android) |
| Session timeout | 15 minutes |
| Device binding | device_id registered at provisioning |
| Biometric login | Officer fingerprint (optional) |
| Remote wipe | MDM command |

---

## Device Management (MDM)

### Provisioning Flow

1. IT admin enrolls device in MDM (Knox / Intune)
2. Verification app installed via managed deployment
3. Device registered to location (RGN-AIRPORT-01)
4. Initial sync: public keys + revocation list + pass cache
5. Officer account created and bound to device

### MDM Policies

- Disable USB debugging
- Enforce screen lock
- Remote wipe on device loss
- App version enforcement (minimum version check on login)
- Geofence optional for border posts

---

## Build & Deployment

### Android

| Build Type | Usage |
|------------|-------|
| Debug | Development with staging API |
| Release | Signed APK/AAB for MDM distribution |
| Not Play Store | Government internal distribution only |

### Release Checklist

- [ ] ProGuard/R8 obfuscation enabled
- [ ] Certificate pinning keys updated
- [ ] Public key bundle included
- [ ] Offline cache schema migration tested
- [ ] Performance test on target rugged devices
- [ ] Officer UAT at airport (pilot)

### Citizen PWA Deployment

- Deployed alongside Citizen Portal web (same Next.js build)
- Service worker registered on first visit
- "Add to Home Screen" prompt after login

---

## Testing Strategy

| Level | Tool | Focus |
|-------|------|-------|
| Unit | Jest | Crypto, payload parsing, date checks |
| Integration | Detox / Maestro | Scan flow, login, sync |
| Device | Physical Android tablets | Camera, glare, battery |
| Offline | Airplane mode tests | 48hr offline operation |
| Security | Penetration test | Root bypass, MITM, storage |

### Critical Test Cases

1. Valid QR → green VALID in < 2s
2. Tampered QR → FORGED immediately
3. Revoked pass → REVOKED (online and offline cache)
4. Offline 24hr → sync restores updated revocations
5. Scan log uploads after reconnect
6. PWA pass viewable offline after initial load

---

## Related Documentation

- [UI/UX Overview](../../ui-ux/Readme/README.md)
- [UI/UX Mobile](../../ui-ux/mobile/Readme/README.md)
- [Frontend Web](../web/Readme/README.md)
- [Backend](../../backend/Readme/README.md)
- [Mobile Verification App Module](../../core-modules/mobile-verification-app/Readme/README.md)
- [Business Logic](../../business-logic/Readme/README.md)

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
