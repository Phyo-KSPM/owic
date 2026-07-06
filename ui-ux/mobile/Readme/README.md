# UI/UX Design — Mobile

**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Platform:** Mobile (Native App + PWA)  
**Applications:** Mobile Verification App, Citizen Portal PWA  
**Version:** 1.0

---

## Table of Contents

- [Overview](#overview)
- [Applications](#applications)
- [Design Principles (Mobile-Specific)](#design-principles-mobile-specific)
- [Information Architecture](#information-architecture)
- [Screen Inventory](#screen-inventory)
- [User Flows](#user-flows)
- [Mobile Component Library](#mobile-component-library)
- [Touch & Interaction Patterns](#touch--interaction-patterns)
- [Offline UX Patterns](#offline-ux-patterns)
- [Visual Design (Mobile)](#visual-design-mobile)
- [Accessibility (Mobile)](#accessibility-mobile)
- [Wireframe Guidelines](#wireframe-guidelines)

---

## Overview

Mobile UI/UX သည် **၂ ခု** application ကို ဖုံးလွှမ်းသည်:

| Application | Type | Users |
|-------------|------|-------|
| **Mobile Verification App** | Native Android (primary) | Immigration / border officers |
| **Citizen Portal PWA** | Installable mobile web | Migrant workers |

Shared design tokens: [UI/UX Overview](../../Readme/README.md)

**မြန်မာဘာသာ:** Immigration officers အတွက် native app — အပြင်ဘက်/လေဆိပ်တွင် မြင်ရလွယ်ပြီး scan လုပ်မြန်သော UI; အလုပ်သမားများအတွက် phone home screen မှ install လုပ်နိုင်သော PWA။

---

## Applications

### Mobile Verification App (Native)

**Context of use:** Airport departure gates, border checkpoints — bright lighting, time pressure, gloves possible.

```
┌─────────────────────────┐
│  ● REC    [Scan Mode]   │  ← minimal chrome
├─────────────────────────┤
│                         │
│     ┌─────────────┐     │
│     │  QR Frame   │     │  ← full-screen camera
│     │             │     │
│     └─────────────┘     │
│                         │
├─────────────────────────┤
│  [Torch]  [Manual]      │
└─────────────────────────┘
```

**Design priorities:**
- Scan-to-result < 2 seconds
- Large color-coded result (green/red/yellow)
- Works in direct sunlight (high contrast)
- One-handed operation
- Audio + haptic feedback

### Citizen Portal PWA (Mobile Web)

**Context of use:** Home, village, overseas — variable connectivity, basic smartphones.

```
┌─────────────────────────┐
│  d-OWIC        [မြန်မာ ▼]│
├─────────────────────────┤
│  Application Progress   │
│  ████████░░  80%        │
├─────────────────────────┤
│  Pending: Upload medical│
│  [Upload Now]           │
├─────────────────────────┤
│ 🏠  📋  🎫  ❓          │  ← bottom nav
└─────────────────────────┘
```

**Design priorities:**
- Installable to home screen
- Offline digital pass viewing
- Camera document capture
- Low bandwidth mode
- Simple Burmese-first copy

---

## Design Principles (Mobile-Specific)

| Principle | Verification App | Citizen PWA |
|-----------|------------------|---------------|
| **Speed** | Scan result instant, minimal taps | Fast load on 4G |
| **Clarity** | Color + icon + text (redundant encoding) | Plain language, big buttons |
| **Outdoor readability** | High contrast, anti-glare | Readable in sunlight |
| **Offline honesty** | Yellow states when uncertain | Show cached vs live status |
| **Error recovery** | Re-scan, manual fallback | Retry upload, save draft |
| **Security UX** | Screenshot block on results | Session timeout warning |

---

## Information Architecture

```
Mobile Applications
├── Verification App
│   ├── Login (MFA)
│   ├── Home → Scanner
│   ├── Result → Actions
│   ├── Scan History
│   ├── Sync Status
│   └── Shift Summary
└── Citizen PWA
    ├── Install prompt
    ├── Login / Signup
    ├── Dashboard
    ├── Application flow
    ├── Documents (camera)
    ├── Training
    ├── Payment
    ├── Digital Pass (offline cache)
    └── Help
```

---

## Screen Inventory

### Mobile Verification App

| Screen ID | Screen Name | Key Elements |
|-----------|-------------|--------------|
| MV-01 | Officer Login | MFA, device binding notice |
| MV-02 | Scanner | Full-screen camera, QR frame overlay, torch |
| MV-03 | Verification Result | Large color banner, worker photo, OWIC ID |
| MV-04 | Pass Detail | Masked passport, destination, validity dates |
| MV-05 | Action Panel | Confirm Departure / Deny / Flag — large buttons |
| MV-06 | Scan History | Shift log list with result icons |
| MV-07 | Sync Status | Last sync time, pending uploads, manual refresh |
| MV-08 | Shift Summary | Total scans, valid, denied, flagged counts |
| MV-09 | High-Volume Mode | Continuous scan, audio feedback, counter |

### Citizen Portal PWA (Mobile)

| Screen ID | Screen Name | Key Elements |
|-----------|-------------|--------------|
| PWA-01 | Install Banner | "Add to Home Screen" prompt |
| PWA-02 | Offline Pass | Cached pass with "last updated" timestamp |
| PWA-03 | Camera Upload | Native camera UI for documents |
| PWA-04 | Low Bandwidth | Reduced images, text-only mode toggle |
| PWA-05 | Session Warning | "Session expiring" modal before timeout |

*Other Citizen screens (CP-01 to CP-13) follow [Web UI/UX](../web/Readme/README.md) mobile breakpoints.*

---

## User Flows

### Flow 1 — Airport Verification (Happy Path)

```
Officer Login → Scanner → Scan QR → VALID (green)
  → Photo Match Check → Confirm Departure → Logged
```

**Timing target:** < 5 seconds total officer interaction

### Flow 2 — Offline Verification

```
Scan QR → Signature Valid → Revocation Check (cache)
  → OFFLINE_CACHED (yellow) → Officer Photo ID Check
  → Confirm with Caution / Deny
```

### Flow 3 — Forged Pass

```
Scan QR → Signature Invalid → FORGED (red) + alarm
  → Deny Departure → Flag for Investigation
```

### Flow 4 — Worker PWA Install & Pass

```
Visit portal → Login → Complete application → Pass issued
  → Install PWA prompt → Add to Home Screen
  → Open from home → View pass offline at airport
```

---

## Mobile Component Library

### Verification App Components

| Component | Description |
|-----------|-------------|
| `QRScanner` | Full-screen camera with animated scan frame |
| `ResultBanner` | Full-width color block: green/red/orange/yellow |
| `PassDetailCard` | Worker photo, name, destination, dates |
| `ActionButtonGroup` | Large stacked CTAs (min 56px height) |
| `ScanHistoryItem` | Row: time, OWIC ID, result icon |
| `SyncStatusBar` | Top banner when cache stale |
| `OfflineBadge` | Yellow pill: "Offline Mode" |
| `ShiftSummaryCard` | End-of-shift statistics grid |
| `TorchToggle` | Camera flash on/off |
| `ContinuousScanCounter` | Live count in high-volume mode |

### Citizen PWA Components

| Component | Description |
|-----------|-------------|
| `BottomNav` | 4-tab navigation (Home, Application, Pass, Help) |
| `InstallPrompt` | Beforeinstallprompt UI |
| `OfflinePassCard` | Pass with offline indicator + sync time |
| `CameraCapture` | Custom camera overlay for documents |
| `UploadProgress` | Linear progress with cancel |
| `LowBandwidthToggle` | Settings switch for data saver |
| `BiometricSlotPicker` | Mobile calendar + time chips |
| `GatewaySelector` | KBZPay / WaveMoney / MPU large tiles |

### Result Banner Spec (Verification App)

| Result | Background | Icon | Sound |
|--------|------------|------|-------|
| VALID | `#2E7D32` | ✓ checkmark | Short beep |
| EXPIRED | `#F57C00` | ⏱ clock | Double beep |
| REVOKED | `#C62828` | ✕ cross | Alarm tone |
| FORGED | `#C62828` | ⚠ shield | Alarm tone |
| OFFLINE_CACHED | `#F9A825` | ☁ cloud | Single beep |
| OFFLINE_UNKNOWN | `#F9A825` | ? question | Single beep |

---

## Touch & Interaction Patterns

| Pattern | Specification |
|---------|---------------|
| Minimum touch target | 44×44px (PWA), 56×56px (Verification actions) |
| Tap debounce | 300ms on destructive actions (Deny, Revoke) |
| Swipe | Scan history row swipe to view detail |
| Pull to refresh | Sync status screen |
| Haptic feedback | On scan success/failure (Verification App) |
| Long press | Not used (avoid hidden actions for officers) |

### Scanner Interaction

1. Camera opens immediately on screen load
2. Auto-detect QR — no tap required
3. Vibration on successful read
4. 2-second cooldown before same QR re-scan
5. Torch button bottom-left (thumb reachable)

---

## Offline UX Patterns

### Verification App

| State | UI |
|-------|-----|
| Online | No banner |
| Offline | Persistent yellow top bar: "Offline — cached data" |
| Cache stale (>1hr) | Orange bar: "Sync recommended" |
| Sync in progress | Spinner in sync screen |
| Pending logs | Badge count on sync icon |

### Citizen PWA

| Feature | Offline Behavior |
|---------|------------------|
| Digital pass | Available from cache with timestamp |
| Application status | Last known state + "offline" label |
| Upload documents | Disabled with explanation |
| Payment | Disabled — link saved for online |
| Training video | Not available offline (Phase 1) |

**Rule:** Never show stale data as current without indicator.

---

## Visual Design (Mobile)

### Verification App — Outdoor Readability

| Element | Spec |
|---------|------|
| Result text | 32px bold minimum |
| Worker name | 24px |
| Background | Solid colors (no gradients that reduce contrast) |
| Scan frame | 2px white border + corner brackets |
| Dark mode | Not used (outdoor glare) — light text on dark result banners only |

### PWA — Performance Visual

- Skeleton loaders instead of spinners
- Optimized images (WebP, lazy load)
- System font fallback if web font slow
- Maximum content width 100% on small screens

---

## Accessibility (Mobile)

| Requirement | Verification App | Citizen PWA |
|-------------|------------------|-------------|
| Color + text | Result always shows text label + color | Status badges with icon + text |
| Screen reader | Announce scan result aloud | ARIA live regions for status |
| Font scaling | Support system font size | Support up to 200% |
| Motion | Reduce motion option for animations | Respect prefers-reduced-motion |
| Captions | N/A | Training video Myanmar captions |

---

## Wireframe Guidelines

### Mobile Deliverables Checklist

- [ ] Verification App — MV-01 to MV-09 wireframes
- [ ] Result screen — all 6 result states (VALID, EXPIRED, REVOKED, FORGED, OFFLINE_CACHED, OFFLINE_UNKNOWN)
- [ ] Scanner — portrait + landscape (tablet) layouts
- [ ] High-volume mode flow
- [ ] PWA install prompt and offline pass screens
- [ ] Camera upload flow for documents
- [ ] Interactive prototype: scan → VALID → confirm
- [ ] Sunlight readability test on physical device
- [ ] One-handed thumb reach test for officer actions
- [ ] Usability test: 2 immigration officers, 5 workers (PWA)

### Device Test Matrix

| Device | App | Priority |
|--------|-----|----------|
| Ruggedized Android tablet | Verification | High |
| Mid-range Android phone | PWA + Verification | High |
| Low-end Android (2GB RAM) | PWA | High |
| iOS (optional) | Verification | Low (Phase 2) |

---

## Related Documentation

- [UI/UX Overview](../../Readme/README.md)
- [UI/UX Web](../web/Readme/README.md)
- [Frontend Mobile](../../../frontend/mobile/Readme/README.md)
- [Mobile Verification App Module](../../../core-modules/mobile-verification-app/Readme/README.md)
- [Citizen Portal](../../../core-modules/citizen-portal/Readme/README.md)

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
