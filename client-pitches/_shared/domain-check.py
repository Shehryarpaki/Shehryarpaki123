#!/usr/bin/env python3
"""Usage: domain-check.py name1.com name2.pk ...
.com/.net: asks the official Verisign registry (definitive).
.pk / .com.pk: asks the official PKNIC lookup (definitive)."""
import sys, urllib.request, urllib.error, urllib.parse
for d in sys.argv[1:]:
    d=d.lower().strip(); tld=d.rsplit('.',1)[-1]
    try:
        if tld in ('com','net'):
            try: urllib.request.urlopen(f'https://rdap.verisign.com/{tld}/v1/domain/{d}',timeout=15); print(f'{d}: TAKEN')
            except urllib.error.HTTPError as e: print(f'{d}: FREE' if e.code==404 else f'{d}: unknown (HTTP {e.code})')
        elif tld=='pk':
            s=urllib.request.urlopen('https://pk6.pknic.net.pk/pk5/lookup.PK?name='+urllib.parse.quote(d),timeout=20).read().decode('utf8','ignore')
            print(f'{d}: FREE' if 'not registered' in s else f'{d}: TAKEN' if 'is Registered' in s else f'{d}: unknown')
        else: print(f'{d}: unknown (no registry check for .{tld})')
    except Exception as e: print(f'{d}: unknown ({e.__class__.__name__})')
