# Lab 1 · Vuit missatges

**90 minuts, en parelles.** Vuit correus han arribat a `laia@client.example`. Set diuen ser d'`empresa.lab`. Quins passen, quins no, i quins són **de fiar**?

## Preparació

```bash
python3 exemples/lab1/genera.py cas1
cat cas1/zona.txt
```

La zona és el DNS d'aquest món. Els `.eml` porten a dalt `Return-Path` (sobre) i `Received` (adreça d'origen).

## Part A · A mà (45 min)

Per als missatges 1, 2, 3 i 4, **sense l'avaluador**:

1. Domini del sobre i domini del `From`.
2. Adreça IP d'origen. L'SPF d'aquell domini la permet?
3. Hi ha `DKIM-Signature`? Quin `d=`?
4. Alguna de les dues està alineada?
5. Què diu la política?

## Part B · Amb l'avaluador (20 min)

```bash
python3 exemples/avalua/avalua.py cas1/zona.txt cas1/*.eml
```

Has encertat els quatre primers? Fes ara els altres quatre.

## Part C · El que importa (25 min)

| | DMARC | És legítim? | Què faries com a **empresa.lab**? | Què faries com a **client.example**? |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| … | | | | |

??? success "Solució"
    | | SPF | DKIM | DMARC | Què és |
    | --- | --- | --- | --- | --- |
    | 1 | pass | pass | pass | En Pau, normal |
    | 2 | fail | none | **quarantine** | Suplantació directa. L'atura |
    | 3 | pass, no alineat | pass, alineat | pass | Butlletí ben configurat: el proveïdor signa amb `d=empresa.lab` |
    | 4 | pass, no alineat | none | **quarantine** | Butlletí **legítim mal configurat**. `empresa.lab` ha de fer-lo signar amb DKIM |
    | 5 | fail | pass, alineat | pass | Reenviat. DKIM el salva |
    | 6 | pass, no alineat | fail | **quarantine** | Llista que ha canviat l'assumpte. És d'en Pau, i cau |
    | 7 | pass | pass | **pass** | **Estafa** des d'`empresa-lab.example`. Tot està en regla, per a un altre domini |
    | 8 | none | none | **reject** | Subdomini inventat. L'atura `np=reject` |

    El 7 no el pot aturar `empresa.lab` amb DNS. Pot denunciar el domini i avisar els clients. `client.example` el pot aturar amb el procediment de la [L7](../l7-frau.md).

## Repte

Canvia **només la zona** perquè el missatge 4 sigui acceptat. Es pot fer sense obrir un forat?

??? success "Resposta"
    Es pot «fer passar» amb `p=none`, però obre la porta al 2. La solució bona no és a la zona: és que el proveïdor signi, o que faci servir un sobre d'un subdomini vostre que estigui alineat.

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| Part A justificada amb les línies de la zona | 40 % |
| Distingeix «passa» de «és de fiar» (4, 6 i 7) | 40 % |
| Accions concretes per a cada banda | 20 % |
