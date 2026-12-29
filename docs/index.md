# Correu segur

«Hola, soc en Pau. A partir d'avui, paga en aquest altre compte.» El remitent diu `pau@empresa.lab`. És ell? Com ho saps? CFGS ASIX, perfil professional en ciberseguretat. Curs 2026-27.

!!! abstract "En 1 minut"
    Al correu, el remitent l'escriu qui envia, i pot posar-hi el que vulgui. SPF, DKIM i DMARC permeten comprovar-ho. Però no aturen tots els enganys: un domini que **s'assembla** al teu ho passa tot. Aquest curs ensenya les dues meitats.

## La sorpresa del curs

Al [lab 1](labs/lab1.md) hi ha vuit missatges. Mira aquests dos:

| Missatge | SPF | DKIM | DMARC | Què és |
| --- | --- | --- | --- | --- |
| 4 · «Rebaixes» | pass | none | **fail** | Un butlletí **legítim** que la mateixa empresa bloqueja |
| 7 · «Factura pendent» | pass | pass | **pass** | Una **estafa** des d'`empresa-lab.example` |

«Tot verd» no vol dir de fiar, i «vermell» no vol dir atac.

## Ruta d'aprenentatge

| Bloc | Lliçó | Aprendràs a… | Temps |
| --- | --- | --- | --- |
| 1 · Entendre-ho | [L0 · Com viatja un correu](l0-viatge.md) | Llegir capçaleres | 60 min |
| | [L1 · SPF](l1-spf.md) | Dir quins servidors envien en nom teu | 60 min |
| | [L2 · DKIM](l2-dkim.md) | Signar i canviar claus | 60 min |
| | [L3 · DMARC](l3-dmarc.md) | Lligar-ho amb el remitent visible | 75 min |
| 2 · Protegir-ho | [L4 · Xifrar pel camí](l4-xifrar.md) | TLS, MTA-STS i DANE | 45 min |
| | [L5 · De p=none a p=reject](l5-desplegar.md) | Fer-ho sense perdre correu bo | 60 min |
| 3 · Les persones | [L6 · Phishing, avui](l6-phishing.md) | Els enganys que passen els filtres | 60 min |
| | [L7 · El fals directiu](l7-frau.md) | Aturar una transferència | 45 min |
| 4 · Laboratoris | [Lab 1 · Vuit missatges](labs/lab1.md) | Avaluar-los un a un | 90 min |
| | [Lab 2 · La zona heretada](labs/lab2.md) | Trobar vuit problemes al DNS | 75 min |
| | [Lab 3 · Triatge](labs/lab3.md) | Decidir què es fa amb cada avís | 60 min |

Unes **11 hores**. Curs curt, de 5 hores: L0, L3, L6, L7 i lab 1.

## Què necessites

Un Linux amb Python. **No s'envia cap correu ni es consulta cap DNS real**: missatges i zona són fitxers inventats, i les signatures són de debò.

```bash
sudo apt install python3-dkim python3-cryptography
git clone https://github.com/diegogonzalez48/Correu-Segur && cd Correu-Segur
```

El servidor de correu (Postfix, Dovecot, Rspamd) es munta a 0375 A5 i es bastiona a C037 A7.

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Persones, empreses i missatges són inventats.
