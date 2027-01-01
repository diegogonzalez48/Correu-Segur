"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def remitents():
    d = Dibuix("sobre-i-paper", 430, "Un correu té dos remitents",
        "El sobre porta MAIL FROM i el fan servir els servidors. El paper de dins porta From i és el que veu la persona. SPF comprova el del sobre. Només DMARC exigeix que coincideixin.")
    d.caixa(28, 72, 400, 232, TARONJA_C, TARONJA, 10, 2); d._(f'<path d="M28 82L228 170L428 82" fill="none" stroke="{TARONJA}" stroke-width="2"/>'); d.text(44, 290, "El sobre", 16, TARONJA, "start", 700)
    d.caixa(92, 142, 272, 122, FONS, BLAU, 6, 2); d.text(108, 166, "El paper", 15, BLAU, "start", 700); d.text(108, 192, "From: Empresa", 13, anc="start", mono=True); d.text(108, 211, "<noticies@empresa.lab>", 13, anc="start", mono=True); d.text(108, 240, "Subject: Butlletí de febrer", 13, anc="start", mono=True)
    for y, t, s, e, c in ((74, "MAIL FROM: rebot@butlletins.example", "el fan servir els servidors, per tornar errors", "SPF el comprova", "o"), (152, "From: noticies@empresa.lab", "és l'únic que veu la persona", "ningú el comprova, si no hi ha DMARC", "b")):
        d.caixa(452, y, 320, 68, C[c][1], C[c][0], 8, 1.7); d.text(464, y + 23, t, 12.5, C[c][0], "start", 700, True); d.text(464, y + 42, s, 13, anc="start"); d.text(464, y + 60, e, 13, C[c][0], "start", 700)
    d.caixa(452, 236, 320, 68, TEAL_C, TEAL, 8, 1.7); d.text(464, 260, "DMARC", 16, TEAL, "start", 700); d.text(464, 284, "exigeix que el domini sigui el mateix", 14, anc="start")
    d.nota(320, "Que siguin diferents és normal: butlletins, llistes, programes de facturació.", "Les capçaleres es llegeixen de baix a dalt: cada servidor hi posa el seu «Received» a sobre.", "Només et pots refiar del que ha escrit el teu servidor: la resta la pot haver inventat qui escriu.")
    return d


def correu():
    d = Dibuix("spf-dkim-dmarc", 440, "Tres preguntes abans d'acceptar un correu",
        "SPF comprova si el servidor pot enviar en nom del domini. DKIM comprova que el missatge és signat i sencer. DMARC exigeix que almenys un dels dos coincideixi amb el domini que veu la persona i diu què fer si no.")
    for x, t, q, a, b, c in ((150, "SPF", "D'on ve?", "la IP és a la llista", "del domini tècnic?", "b"), (400, "DKIM", "Està sencer?", "la signatura és bona", "amb la clau del DNS?", "l")): d.caixa(x - 112, 64, 224, 122, C[c][1], C[c][0], 9, 1.8); d.text(x, 90, t, 18, C[c][0], pes=700); d.text(x, 114, q, 15, pes=700); d.text(x, 138, a, 14); d.text(x, 158, b, 14); d.linia([(x, 188), (x, 216)], C[c][0], 3, fletxa=True)
    d.caixa(38, 220, 474, 92, TARONJA_C, TARONJA, 9, 1.8); d.text(275, 246, "DMARC · Coincideix amb el que es veu?", 17, TARONJA, pes=700); d.text(275, 272, "N'hi ha prou que SPF o DKIM passi", 14); d.text(275, 293, "i que sigui el mateix domini del remitent visible", 14)
    d.linia([(514, 244), (566, 176)], TEAL, 3, fletxa=True); d.linia([(514, 288), (566, 288)], VERMELL, 3, fletxa=True); d.bloc(670, 148, 200, 62, "Sí: s'entrega", c="t", ple=True)
    d.caixa(570, 220, 200, 104, VERMELL_C, VERMELL, 9, 1.8); d.text(670, 243, "No: el que digui p=", 14, VERMELL, pes=700)
    for i, (p, s) in enumerate((("none", "només informa"), ("quarantine", "brossa"), ("reject", "es rebutja"))): d.text(582, 266 + i * 20, p, 13, anc="start", pes=700, mono=True); d.text(762, 266 + i * 20, s, 13, SUAU, "end")
    d.nota(340, "Un atacant pot tenir SPF correcte… del seu propi domini. Només DMARC mira el que veu la persona.", "Comença per p=none, llegeix els informes i puja-ho quan tots els enviaments legítims passin.", "Cap dels tres no diu si el contingut és cert.")
    return d


desa(remitents, correu)
