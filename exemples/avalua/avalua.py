#!/usr/bin/env python3
"""Avalua missatges .eml contra una zona.  Ús: avalua.py zona.txt missatge.eml ...   (cal python3-dkim)"""
import pathlib, sys
from correu import Zona, avalua

if len(sys.argv) < 3:
    sys.exit(__doc__)
zona = Zona(sys.argv[1])
for f in sys.argv[2:]:
    r = avalua(zona, pathlib.Path(f).read_bytes())
    si = {True: 'alineat', False: 'no alineat'}
    print(f"{pathlib.Path(f).name}\n  From visible   {r['from']}\n  SPF            {r['spf']} per a {r['sobre']} des de {r['ip']} ({si[r['spf_alineat']]})"
          f"\n  DKIM           {r['dkim']} ({si[r['dkim_alineat']]})\n  DMARC          {r['dmarc']} -> {r['politica']}\n")
