# UI/UX Design — Overview

**System:** d-OWIC — Digital Overseas Worker Identification Card System  
**Document Type:** UI/UX Design Guide (Index)  
**Version:** 1.0

---

## Table of Contents

- [Overview](#overview)
- [Platform Documentation](#platform-documentation)
- [Shared Design Principles](#shared-design-principles)
- [User Personas](#user-personas)
- [Shared Design System](#shared-design-system)
- [Localization](#localization)
- [Deliverables Checklist](#deliverables-checklist)

---

## Overview

d-OWIC UI/UX သည် **Web** နှင့် **Mobile** နှစ်ခု platform အလိုက် ခွဲထားသည်:

| Platform | Scope | Primary Users |
|----------|-------|---------------|
| **Web** | Citizen Portal (mobile-web), Agency Dashboard, Admin Console | Workers, agency staff, Ministry officers |
| **Mobile** | Mobile Verification App (native), Citizen Portal PWA patterns | Immigration officers, workers on phone |

**မြန်မာဘာသာ:** Web နှင့် Mobile အတွက် သီးခြား UI/UX specification — shared design system ကို ဤ file တွင်၊ platform-specific အသေးစိတ်ကို အောက်ပါ folder များတွင် ထားရှိသည်။

---

## Platform Documentation

| Platform | Documentation | Contents |
|----------|---------------|----------|
| **Presentation (HTML)** | [ui-ux/presentation/UI-UX-Presentation.html](../presentation/UI-UX-Presentation.html) | Browser slide deck — present with F11 |
| **Presentation (PPT)** | [ui-ux/presentation/UI-UX-Presentation.pptx](../presentation/UI-UX-Presentation.pptx) | PowerPoint — Ministry/stakeholder meetings |
| **Web** | [ui-ux/web/Readme/README.md](../web/Readme/README.md) | Citizen Portal, Agency Dashboard, Admin Console — screens, flows, components |
| **Mobile** | [ui-ux/mobile/Readme/README.md](../mobile/Readme/README.md) | Verification App, PWA mobile patterns — scanner UI, touch, offline |

---

## Shared Design Principles

| Principle | Description |
|-----------|-------------|
| **Trust & Authority** | Government service — professional, clean, official visual tone |
| **Simplicity** | Low digital literacy users အတွက် ရိုးရှင်းသော navigation |
| **Transparency** | Application status နှင့် next steps ကို အမြဲမြင်ရ |
| **Inclusive** | မြန်မာဘာသာ primary, WCAG 2.1 AA |
| **Error Prevention** | Form validation, clear labels, confirmation dialogs |

---

## User Personas

### Persona 1 — Ma Hla (Migrant Worker) → Web Mobile + PWA

| Attribute | Detail |
|-----------|--------|
| Device | Android smartphone |
| Platform | Citizen Portal (mobile web / PWA) |
| Goal | Apply OWIC from home without traveling to Yangon |

### Persona 2 — U Kyaw (Agency Officer) → Web Desktop

| Attribute | Detail |
|-----------|--------|
| Device | Desktop + laptop |
| Platform | Agency Dashboard |
| Goal | Verify applicants, manage job orders |

### Persona 3 — Daw Su (Ministry Officer) → Web Desktop

| Attribute | Detail |
|-----------|--------|
| Device | Desktop (government issued) |
| Platform | Admin Console |
| Goal | Review applications with full audit trail |

### Persona 4 — Officer Min (Immigration Officer) → Mobile Native

| Attribute | Detail |
|-----------|--------|
| Device | Ruggedized Android tablet |
| Platform | Mobile Verification App |
| Goal | Scan QR and verify worker in < 2 seconds |

---

## Shared Design System

အောက်ပါ tokens များကို Web နှင့် Mobile နှစ်ခုလုံးတွင် အသုံးပြုသည်။ Platform-specific extensions ကို respective README တွင် ဖော်ပြထားသည်။

### Color Palette

| Token | Hex | Usage |
|-------|-----|-------|
| `primary` | `#1B4F8A` | Ministry brand, primary buttons, headers |
| `primary-dark` | `#0F3460` | Navigation bar, footer |
| `secondary` | `#C9A227` | Accents, badges (Myanmar gold tone) |
| `success` | `#2E7D32` | Valid pass, approved status |
| `warning` | `#F57C00` | Pending action, offline mode |
| `error` | `#C62828` | Rejected, forged, revoked |
| `neutral-50` | `#FAFAFA` | Page background |
| `neutral-900` | `#212121` | Body text |
| `surface` | `#FFFFFF` | Cards, modals |

### Typography

| Element | Font | Notes |
|---------|------|-------|
| Headings | Pyidaungsu / Noto Sans Myanmar | Web sizes in [web doc](../web/Readme/README.md) |
| Body | Noto Sans Myanmar | Minimum 16px on mobile |
| Buttons | Noto Sans Myanmar Bold | Min height 44px touch target |

### Spacing Scale

`4px` base unit — 4, 8, 12, 16, 24, 32, 48, 64

---

## Localization

| Aspect | Detail |
|--------|--------|
| Primary language | Myanmar (မြန်မာ) |
| Secondary language | English |
| Date format | DD/MM/YYYY |
| Currency | MMK (Kyat) with thousand separators |
| Phone format | +95 9XXXXXXXX |
| NRC format | Masked input with township validation |

---

## Deliverables Checklist

### Shared

- [ ] Figma design system library (colors, typography, shared components)
- [ ] User persona validation sessions
- [ ] Accessibility review checklist (WCAG 2.1 AA)
- [ ] Usability test plan

### Web — see [web/Readme/README.md](../web/Readme/README.md)

- [ ] Citizen Portal wireframes (mobile-web)
- [ ] Agency Dashboard wireframes (desktop)
- [ ] Admin Console wireframes (desktop)
- [ ] Interactive prototypes for review split-screen

### Mobile — see [mobile/Readme/README.md](../mobile/Readme/README.md)

- [ ] Verification App scanner prototype
- [ ] Result screen states (VALID / FORGED / OFFLINE)
- [ ] PWA install and offline pass view flows

---

## Related Documentation

- [UI/UX Web](../web/Readme/README.md)
- [UI/UX Mobile](../mobile/Readme/README.md)
- [Frontend Web](../../frontend/web/Readme/README.md)
- [Frontend Mobile](../../frontend/mobile/Readme/README.md)

---

*Part of d-OWIC — Legend Myanmar Technology, July 2026*
