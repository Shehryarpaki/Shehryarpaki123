# Booking kit ("Plan & price it" section)

This is a drop-in section that every brand site gets. It's one self-contained block: no React, no build step, and no CDN.

| Piece | Library it comes from | What it does |
|---|---|---|
| Category tabs | Watermelon UI, Fluid Tabs | spring pill slides between tabs, label blur-pulses |
| Quantity steppers | Watermelon UI, Pop Stepper | number pops, tilts and flashes on +/- |
| Cost donut | Apache ECharts 6 (custom pie-only build, Apache-2.0) | live breakdown by category or item |
| Total | React Bits, Count Up | eased count to the new total |
| Receipt | Kokonut UI, Receipt Printer | prints line by line, drag it down to tear it off, auto-reprints after changes |
| Send button | Kokonut UI, Slide to Confirm | slide to open WhatsApp with the whole order typed out |
| Tap sparks | React Bits, Click Spark | small sparks on buttons |

Performance: ECharts (about 400 KB) sits in the page as plain text. It's only run once the section is on screen and scrolling has paused, so it never stutters a scroll. Budget phone (6x CPU throttle) holds 58 fps.

## Install / update a site

```
python3 _shared/add-booking-kit.py <site-dir> <config.json>
```

It's safe to re-run: the old section, config and kit get replaced. Configs for every site are kept in `_shared/booking-configs/`.

## Config

```json
{
  "_before": "<section id=\"contact\"",
  "_style": "--qz-bg:#..;--qz-ink:#..;--qz-muted:#..;--qz-line:..;--qz-card:#..;--qz-accent:#..;--qz-accent-ink:#..;--qz-paper:#..;--qz-display:'Font',serif",
  "kicker": "...", "title": "...", "sub": "...",
  "merchant": "Brand", "merchantSub": "Area · Lahore", "whatsapp": "923001234567", "currency": "Rs",
  "chartBy": "tab | item",
  "tabs": [ { "label": "Mains", "items": [ { "name": "Chicken karahi", "price": 1800, "unit": "per kg", "qty": 1, "step": 1, "min": 0, "max": 20 } ] } ],
  "note": "Sample prices for this concept. The final quote comes on WhatsApp.",
  "waIntro": "optional", "slideLabel": "optional", "thanks": "optional receipt footer"
}
```

`_before` is the exact opening text of the tag the section sits in front of. `_style` holds the theme vars. Neither ends up in the page config.

The readable source (without the ECharts blob) is `booking-kit.src.html`. To rebuild `booking-kit.html` from it, put the ECharts bundle into the `/*ECHARTS*/` placeholder.
