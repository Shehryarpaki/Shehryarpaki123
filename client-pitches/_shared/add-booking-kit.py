#!/usr/bin/env python3
"""Insert (or refresh) the booking kit in a site.

usage: add-booking-kit.py <site-dir> <config.json>

config.json = the kit config (see booking-kit.md) plus three extra keys used only here:
  "_before": exact text of the tag the section goes in front of, e.g. '<section class="sec paper" id="order"'
  "_style":  CSS custom properties for the section, e.g. "--qz-bg:#f3ecdc;--qz-accent:#2e1d14;..."
  "_class":  optional extra class names for the section
Running it again replaces the earlier section, config and kit.
"""
import json, re, sys, pathlib

site, cfgp = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
kit = (pathlib.Path(__file__).parent / 'booking-kit.html').read_text()
cfg = json.loads(cfgp.read_text())
before, style, klass = cfg.pop('_before'), cfg.pop('_style', ''), cfg.pop('_class', '')
idx = site / 'index.html'
s = idx.read_text()

# remove an earlier install
s = re.sub(r'<section data-qz[^>]*></section>\n?', '', s)
s = re.sub(r'<script type="application/json" id="qz-config">.*?</script>\n?', '', s, flags=re.S)
s = re.sub(r'<!-- ==== BOOKING KIT v1.*?<!-- ==== /BOOKING KIT ==== -->\n?', '', s, flags=re.S)

if s.count(before) != 1:
    sys.exit(f'anchor found {s.count(before)} times in {idx}: {before!r}')
sec = f'<section data-qz id="plan" class="{klass}" style="{style.replace(chr(34), "&quot;")}" aria-label="Plan and price your order"></section>\n'
s = s.replace(before, sec + before, 1)
cj = json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')
tail = f'<script type="application/json" id="qz-config">{cj}</script>\n{kit}\n'
i = s.rindex('</body>')
s = s[:i] + tail + s[i:]
idx.write_text(s)
print('ok', idx, len(s))
