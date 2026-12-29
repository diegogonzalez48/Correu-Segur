#!/usr/bin/env python3
"""Revisa els registres de correu d'un domini dins d'una zona.  Ús: revisa.py zona.txt domini"""
import base64, re, sys
from correu import Zona, etiquetes, spf


def revisa(zona, domini):
    av = []
    regs = [t for t in zona.busca(domini, 'TXT') if t.lower().startswith('v=spf1')]
    if not regs:
        av.append(('SPF-NO', 'No hi ha SPF'))
    if len(regs) > 1:
        av.append(('SPF-DOBLE', f'{len(regs)} registres SPF: el resultat és permerror i no val cap'))
    for r in regs:
        if re.search(r'(^|\s)\+?all\b', r):
            av.append(('SPF-TOTHOM', '«+all» autoritza tothom a enviar en nom teu'))
        elif not re.search(r'[~-]all\b|redirect=', r):
            av.append(('SPF-OBERT', "L'SPF no acaba amb -all ni ~all"))
    if len(regs) == 1 and spf(zona, '192.0.2.255', domini)[1] > 10:
        av.append(('SPF-10', 'Més de 10 consultes DNS: permerror'))
    d = [t for t in zona.busca('_dmarc.' + domini, 'TXT') if t.lower().startswith('v=dmarc1')]
    if len(d) != 1:
        av.append(('DMARC-NO', 'No hi ha DMARC, o n\'hi ha més d\'un'))
    else:
        e = etiquetes(d[0])
        if e.get('p', 'none') == 'none':
            av.append(('DMARC-NONE', 'p=none només observa: no atura cap suplantació'))
        for v in ('pct', 'rf', 'ri'):
            if v in e:
                av.append(('DMARC-VELL', f'«{v}=» ja no existeix a l\'RFC 9989'))
        if 'rua' not in e:
            av.append(('DMARC-CEC', 'Sense rua= no rebràs informes'))
        for a in e.get('rua', '').split(','):
            fora = a.rpartition('@')[2].strip()
            if fora and fora != domini and not fora.endswith('.' + domini) and not zona.busca(f'{domini}._report._dmarc.{fora}', 'TXT'):
                av.append(('DMARC-FORA', f'{fora} no ha autoritzat rebre els teus informes: no els rebrà'))
    for (nom, tipus), valors in zona.r.items():
        if tipus == 'TXT' and nom.endswith('._domainkey.' + domini):
            p = etiquetes(valors[0]).get('p', '')
            sel = nom.split('.')[0]
            if p and etiquetes(valors[0]).get('k', 'rsa') == 'rsa' and len(base64.b64decode(p)) < 200:
                av.append(('DKIM-CURTA', f'Selector {sel}: clau RSA de 1024 bits o menys'))
            if 'y' in etiquetes(valors[0]).get('t', '').split(':'):
                av.append(('DKIM-PROVES', f'Selector {sel}: marcat en proves (t=y)'))
    if not zona.busca('_mta-sts.' + domini, 'TXT'):
        av.append(('MTASTS-NO', 'Sense MTA-STS: el xifratge entre servidors es pot forçar a caure'))
    return av


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    trobats = revisa(Zona(sys.argv[1]), sys.argv[2])
    for codi, text in trobats:
        print(f'{codi:<12} {text}')
    print(f'{len(trobats)} avisos')
    sys.exit(bool(trobats))
