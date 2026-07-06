"""Generate d-OWIC UI/UX PowerPoint presentation."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

PRIMARY = RGBColor(0x1B, 0x4F, 0x8A)
PRIMARY_DARK = RGBColor(0x0F, 0x34, 0x60)
SECONDARY = RGBColor(0xC9, 0xA2, 0x27)
SUCCESS = RGBColor(0x2E, 0x7D, 0x32)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x21, 0x21, 0x21)
GRAY = RGBColor(0x61, 0x61, 0x61)


def set_slide_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_title_slide(prs, title, subtitle, footer=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, PRIMARY_DARK)
    box = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(8.4), Inches(1.2))
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    box2 = slide.shapes.add_textbox(Inches(0.8), Inches(3.5), Inches(8.4), Inches(0.8))
    tf2 = box2.text_frame
    p2 = tf2.paragraphs[0]
    p2.text = subtitle
    p2.font.size = Pt(20)
    p2.font.color.rgb = SECONDARY
    p2.alignment = PP_ALIGN.CENTER

    if footer:
        box3 = slide.shapes.add_textbox(Inches(0.8), Inches(5.5), Inches(8.4), Inches(0.5))
        tf3 = box3.text_frame
        p3 = tf3.paragraphs[0]
        p3.text = footer
        p3.font.size = Pt(14)
        p3.font.color.rgb = RGBColor(0xBB, 0xCC, 0xDD)
        p3.alignment = PP_ALIGN.CENTER


def add_content_slide(prs, title, bullets, note=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.4), Inches(9), Inches(0.8))
    tp = title_box.text_frame.paragraphs[0]
    tp.text = title
    tp.font.size = Pt(28)
    tp.font.bold = True
    tp.font.color.rgb = PRIMARY_DARK

    line = slide.shapes.add_shape(1, Inches(0.6), Inches(1.15), Inches(1.2), Inches(0.05))
    line.fill.solid()
    line.fill.fore_color.rgb = SECONDARY
    line.line.fill.background()

    body = slide.shapes.add_textbox(Inches(0.7), Inches(1.4), Inches(8.8), Inches(4.8))
    tf = body.text_frame
    tf.word_wrap = True
    for i, item in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.size = Pt(18)
        p.font.color.rgb = DARK
        p.space_after = Pt(10)
        p.level = 0

    if note:
        nb = slide.shapes.add_textbox(Inches(0.7), Inches(5.8), Inches(8.8), Inches(0.8))
        np = nb.text_frame.paragraphs[0]
        np.text = note
        np.font.size = Pt(14)
        np.font.italic = True
        np.font.color.rgb = PRIMARY


def add_two_column_slide(prs, title, left_title, left_items, right_title, right_items):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.4), Inches(9), Inches(0.8))
    tp = title_box.text_frame.paragraphs[0]
    tp.text = title
    tp.font.size = Pt(28)
    tp.font.bold = True
    tp.font.color.rgb = PRIMARY_DARK

    for col, (ctitle, citems, x) in enumerate([
        (left_title, left_items, 0.6),
        (right_title, right_items, 5.1),
    ]):
        hbox = slide.shapes.add_textbox(Inches(x), Inches(1.3), Inches(4.2), Inches(0.5))
        hp = hbox.text_frame.paragraphs[0]
        hp.text = ctitle
        hp.font.size = Pt(20)
        hp.font.bold = True
        hp.font.color.rgb = PRIMARY

        bbox = slide.shapes.add_textbox(Inches(x), Inches(1.9), Inches(4.2), Inches(4.5))
        tf = bbox.text_frame
        for i, item in enumerate(citems):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(16)
            p.font.color.rgb = DARK
            p.space_after = Pt(8)


def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    add_title_slide(
        prs,
        "d-OWIC UI / UX Design",
        "ဒစ်ဂျစ်တယ် OWIC စနစ် — အသုံးပြုသူ အတွေ့အကြုံ ဒီဇိုင်း",
        "Legend Myanmar Technology · July 2026",
    )

    add_content_slide(prs, "အကြောင်းအရာများ / Agenda", [
        "UI/UX ဆိုတာ ဘာလဲ? ဘာကြောင့် အရေးကြီးလဲ?",
        "d-OWIC မှာ ဘယ်သူတွေ သုံးမလဲ? (4 Personas)",
        "Web vs Mobile — Platform ခွဲထားပုံ",
        "ဒီဇိုင်း စည်းမျဉ်း ၅ ခု",
        "အရောင် စနစ် (Design System)",
        "Web Applications — Citizen, Agency, Admin",
        "Mobile Applications — Verification App, PWA",
        "User Flow နှင့် နောက်ထပ် လုပ်ဆောင်ရမည့်အရာများ",
    ])

    add_two_column_slide(
        prs,
        "UI / UX ဆိုတာ ဘာလဲ?",
        "UI — User Interface (မျက်လုံးဖြင့် မြင်ရသော အပိုင်း)",
        [
            "အရောင်၊ ခလုတ်၊ မျက်နှာပြင်",
            "ဥပမာ: လျှောက်လွှာ တင်ရန် ခလုတ်",
            "အစိမ်းရောင် = အောင်မြင်",
        ],
        "UX — User Experience (အသုံးပြုရတာ လွယ်ကူမှု)",
        [
            "ဘယ်အဆင့်မှာ ဘာလုပ်ရမလဲ သိရှိနိုင်",
            "ဥပမာ: ရန်ကုန်မလာ၊ ဖုန်းကနေ လျှောက်ထား",
            "Broker မလို — Government တိုက်ရိုက်",
        ],
    )

    add_content_slide(
        prs,
        "လက်ရှိ ပြဿနာ → UI/UX ဖြေရှင်းချက်",
        [
            "ရုံးတက်ရမည် → ဖုန်းကနေ နေရာမရွေး လျှောက်ထားနိုင်",
            "အခြေအနေ မသိ → Dashboard တွင် Progress Bar",
            "စာရွက် ရှုပ်ထွေး → Camera upload + OCR",
            "အတုအယောင် ကတ် → QR Scan ဖြင့် ချက်ချင်း အတည်ပြု",
            "ရုံးတွဲ လူထူထပ် → Biometric အချိန် ရွေးချယ်မှု",
        ],
        note="ရလဒ်: အပတ်များစွာ → ၂၄–၄၈ နာရီ · ခရီးစရိတ် လျော့ · Broker မလို",
    )

    add_two_column_slide(
        prs,
        "Platform နှစ်ခု — Web & Mobile",
        "WEB (Browser)",
        [
            "Citizen Portal — အလုပ်သမား (ဖုန်း)",
            "Agency Dashboard — အေဂျင်စီ (Computer)",
            "Admin Console — ဝန်ထမ်း (Computer)",
        ],
        "MOBILE (App / PWA)",
        [
            "Verification App — လေဆိပ်/နယ်စပ်",
            "Citizen PWA — Home Screen Install",
            "Offline Digital Pass ကြည့်နိုင်",
        ],
    )

    add_content_slide(prs, "ဘယ်သူတွေ သုံးမလဲ? — 4 Personas", [
        "မာလာ (အလုပ်သမား) — Android ဖုန်း → Citizen Portal / PWA",
        "ဦးကျော် (အေဂျင်စီ) — Computer → Agency Dashboard",
        "ဒေါ်စု (ဝန်ထမ်း) — Desktop → Admin Console",
        "ဦးမင်း (လေဆိပ်အရာရှိ) — Tablet → Verification App",
    ])

    add_content_slide(prs, "ဒီဇိုင်း စည်းမျဉ်း ၅ ခု", [
        "1. ယုံကြည်မှု (Trust) — အစိုးရဝန်ဆောင်မှု၊ တရားဝင် ပုံစံ",
        "2. ရိုးရှင်းမှု (Simplicity) — Digital မကျွမ်းကျင်သူများလည်း နားလိုင်",
        "3. ပွင့်လင်းမြင်သာမှု (Transparency) — နောက်တစ်ဆင့် ဘာလုပ်ရမလဲ ပြသည်",
        "4. အားလုံးပါဝင်နိုင် (Inclusive) — မြန်မာဘာသာ အဓိက",
        "5. အမှားကာကွယ်မှု — မှန်ကန်မှ သာ Submit လုပ်နိုင်",
    ])

    add_content_slide(prs, "အရောင် စနစ် — Color Palette", [
        "Primary #1B4F8A — ခလုတ်၊ ခေါင်းစီး (Ministry Blue)",
        "Secondary #C9A227 — အလှဆင် (Myanmar Gold)",
        "Success #2E7D32 — အောင်မြင် / VALID (အစိမ်း)",
        "Warning #F57C00 — စောင့်ဆိုင်း / Offline (လိမ္မော်)",
        "Error #C62828 — ငြင်းပယ် / FORGED (အနီ)",
        "အရောင်တစ်ခုတည်းဖြင့် မဆုံးဖြတ် — စာသား + icon ပါဝင်သည်",
    ])

    add_content_slide(prs, "WEB — Citizen Portal (အလုပ်သမား)", [
        "Mobile-first — ဖုန်း browser အတွက် ဒီဇိုင်း",
        "Dashboard: လျှောက်လွှာ Progress Bar + Pending Actions",
        "စာရွက်: Camera ဖြင့် တိုက်ရိုက် upload",
        "အောက်ခြေ Navigation: Home | Application | Pass | Help",
        "မြန်မာဘာသာ အဓိက · ခလုတ် 44px (လက်ချောင်းနဲ့ နှိပ်လွယ်)",
    ], note="ရန်ကုန် ရုံးမတက် — အိမ်ကနေ လျှောက်ထားနိုင်")

    add_two_column_slide(
        prs,
        "WEB — Agency & Admin",
        "Agency Dashboard",
        [
            "Computer/Desktop ဒီဇိုင်း",
            "Sidebar + Data Table",
            "Job Order စီမံခန့်ခွဲမှု",
            "လျှောက်ထားသူ Verify/Reject",
            "Quota Dashboard",
        ],
        "Admin Console",
        [
            "Split Screen Review",
            "စာရွက် Viewer (60%) + Checklist (40%)",
            "OCR နှိုင်းယှဉ်ကြည့်နိုင်",
            "Approve / Reject / Audit Log",
            "Fraud Investigation",
        ],
    )

    add_two_column_slide(
        prs,
        "MOBILE Applications",
        "Verification App (Native)",
        [
            "လေဆိပ်/နယ်စပ် အရာရှိ",
            "QR Scan → ၂ စက္ကန့်အတွင်း ရလဒ်",
            "VALID=အစိမ်း / FORGED=အနီ / OFFLINE=လိမ္မော်",
            "Offline လည်း အလုပ်လုပ်",
            "အပြင်ဘက် နေရောင်ခြည် တွင် မြင်ရလွယ်",
        ],
        "Citizen PWA",
        [
            "Home Screen မှ Install",
            "Digital Pass Offline ကြည့်နိုင်",
            "Internet နှေးတဲ့နေရာမှာလည်း သုံး",
            "Camera ဖြင့် စာရွက် တင်နိုင်",
        ],
    )

    add_content_slide(prs, "အလုပ်သမား — User Flow", [
        "Login → စာရွက်တင်မည် → Submit",
        "→ အေဂျင်စီ စစ်ဆေး → ဝန်ထမ်း စစ်ဆေး",
        "→ Training ပြီးမြောက် → ငွေပေးချေမှု",
        "→ Digital OWIC Pass ထုတ်ပေးခြင်း ✓",
    ], note="Physical Smart Card မလို · QR ပါ Digital Pass")

    add_content_slide(prs, "လေဆိပ် — Verification Flow", [
        "Officer Login → QR Scan → VALID (အစိမ်း)",
        "→ ဓာတ်ပုံ တိုက်စစ် → ထွက်ခွာခွင့်ပြု ✓",
        "စုစုပေါင်း < ၅ စက္ကန့်",
        "FORGED ဖြစ်ပါက — ငြင်းပယ် + Fraud Alert",
    ])

    add_content_slide(prs, "အားလုံးအတွက် ဒီဇိုင်း — Accessibility", [
        "မြန်မာဘာသာ အဓိက ဘာသာစကား",
        "ခလုတ်များ အနည်းဆုံး 44px",
        "အရောင် + စာသား + icon — သုံးမျိုးဖြင့် ပြသည်",
        "Training ဗီဒီယို — မြန်မာ စာတန်းထိုး",
        "WCAG 2.1 AA စံနှုန်း လိုက်နာ",
    ])

    add_content_slide(prs, "UI/UX လုပ်ဆောင်မည့် အဆင့်များ", [
        "Phase 1 (PoC ၃၀ ရက်): Wireframes + Citizen Portal prototype + Scanner prototype",
        "Phase 2 (Development): Figma Component Library + High-fi Prototypes + Usability Test",
        "Phase 3 (Launch): Officer Training + Airport Pilot + Nationwide Rollout",
    ])

    add_content_slide(prs, "အကျဉ်းချုပ်", [
        "✓ ၄ မျိုး သုံးစွဲသူ — အလုပ်သမား၊ အေဂျင်စီ၊ ဝန်ထမ်း၊ လေဆိပ်အရာရှိ",
        "✓ ၂ Platform — Web (၃ app) + Mobile (၂ app)",
        "✓ ရိုးရှင်း၊ ယုံကြည်ရ၊ မြန်မာဘာသာ အဓိက",
        "✓ ရန်ကုန် မတက် — ဖုန်းကနေ OWIC ရယူနိုင်",
        "✓ QR Scan — လေဆိပ်တွင် ချက်ချင်း အတည်ပြု",
    ])

    add_title_slide(prs, "ကျေးဇူးတင်ပါသည်", "မေးခွန်းများ ရှိပါသလား?", "d-OWIC · Legend Myanmar Technology · 2026")

    out = __file__.replace("generate_pptx.py", "UI-UX-Presentation.pptx")
    prs.save(out)
    print(f"Saved: {out}")


if __name__ == "__main__":
    main()
