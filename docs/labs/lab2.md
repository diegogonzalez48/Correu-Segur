# Lab 2 · La zona heretada

**75 minuts.** Entres a treballar a `botiga.example`. Qui portava el DNS ha plegat i diu que «el correu està protegit, hi ha SPF, DKIM i DMARC». Hi ha **vuit problemes**.

```text
--8<-- "exemples/lab2/zona-heretada.txt"
```

## Part A · Troba'ls (30 min)

Sense eines. Per a cadascun: què és, què pot fer un estafador gràcies a això i com de greu és.

??? tip "Pista"
    Dos a l'SPF, dos al DKIM, tres al DMARC i un que no hi és.

## Part B · Arregla-la (30 min)

Copia la zona, corregeix-la i comprova-la:

```bash
cp exemples/lab2/zona-heretada.txt meva.txt
python3 exemples/avalua/revisa.py meva.txt botiga.example
```

L'objectiu és `0 avisos`. Però compte: **en quin ordre** ho faries en un domini de debò, amb clients esperant factures?

## Part C · L'ordre (15 min)

??? success "Els vuit problemes"
    | Codi | Problema | Què permet |
    | --- | --- | --- |
    | SPF-DOBLE | Dos registres SPF | `permerror`: és com no tenir-ne |
    | SPF-TOTHOM | `+all` | Autoritza tot internet |
    | DKIM-CURTA | Selector `2019`, 1024 bits | Clau massa curta i de fa set anys |
    | DKIM-PROVES | Selector `nou` amb `t=y` | El receptor l'ha de tractar com a no signat |
    | DMARC-NONE | `p=none` | No s'atura res |
    | DMARC-VELL | `pct=50` | Ja no existeix; algú es pensa que fa alguna cosa |
    | DMARC-FORA | `analitza.example` no ho ha autoritzat | **No arriba cap informe** |
    | MTASTS-NO | No hi ha MTA-STS | El xifratge és opcional |

??? success "Un ordre raonable"
    1. **Avui**: un sol SPF, sense `+all`. Deixa'l en `~all` mentre mires. Treure `t=y`. Afegir `np=reject`.
    2. **Avui**: arreglar els informes. Sense això vas a cegues.
    3. **Setmanes 1–5**: llegir-los i arreglar qui falli.
    4. Clau DKIM nova de 2048; després, buidar la `2019`.
    5. `p=quarantine` i, si convé, `p=reject`.
    6. MTA-STS en proves.

    `exemples/lab2/zona-bona.txt` ensenya el final. Anar-hi de cop trencaria tot el que no estigui a l'inventari.

!!! note "Per al docent"
    `revisa.py` és una ajuda per aprendre, no una auditoria completa: només busca aquests problemes i pocs més.
