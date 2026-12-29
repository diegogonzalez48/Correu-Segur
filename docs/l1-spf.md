# L1 · SPF: qui pot enviar

!!! abstract "En 1 minut"
    Una llista, al DNS, de les adreces que poden enviar correu amb el teu domini **al sobre**.

## El registre

```text
empresa.lab  TXT  "v=spf1 mx include:_spf.butlletins.example -all"
```

Es llegeix d'esquerra a dreta i s'atura al primer que encaixa:

| Terme | Vol dir |
| --- | --- |
| `mx` | Els servidors que reben el correu també en poden enviar |
| `ip4:192.0.2.0/24` | Aquest rang |
| `include:…` | El que digui la llista d'aquest proveïdor |
| `-all` | **La resta, no** (*fail*) |
| `~all` | La resta, sospitosa (*softfail*) |
| `+all` | Tothom. **Mai** |

## Les quatre trampes

1. **Només n'hi pot haver un.** Dos registres SPF donen `permerror`: com si no en tinguessis cap.
2. **Màxim 10 consultes.** Cada `include`, `a`, `mx` i `redirect` en gasta una, i els de dins també compten. A les proves, deu `include` van bé i amb onze el resultat és `permerror`.
3. **Els reenviaments el trenquen.** Si la Laia reenvia el correu a un altre compte, arriba des del servidor de la Laia, que no és a la teva llista.
4. **Mira el sobre, no el paper.** Un estafador amb el **seu** domini al sobre i el **teu** al `From:` treu un `pass` perfecte.

!!! danger "🔒 Un include és donar la clau de casa"
    Autoritzes **tots els clients** d'aquell proveïdor a passar el teu SPF, si el proveïdor no ho controla. Treu els que ja no facis servir.

## Dominis que no envien correu

També s'han de protegir. Els estafadors els busquen:

```text
empresa-vella.example         TXT  "v=spf1 -all"
_dmarc.empresa-vella.example  TXT  "v=DMARC1; p=reject"
```

## Prova-ho

```bash
dig +short TXT gencat.cat | grep spf1
```

Quants `include` hi veus? Segueix-ne un.

## Comprova què has après

??? question "L'SPF dona pass. Pots confiar en el From?"
    No. Només saps que el servidor pot enviar pel domini del **sobre**. Falta saber si és el mateix domini que veu la persona: això ho fa DMARC.

??? question "Has d'afegir un proveïdor nou i ja tens 9 consultes. Què fas?"
    Treure els que sobren, substituir un `include` propi per adreces fixes o fer servir un subdomini per a aquell proveïdor (`noticies.empresa.lab`), que té el seu propi límit.
