# L5 · De p=none a p=reject

!!! abstract "En 1 minut"
    Publicar `p=reject` el primer dia fa desaparèixer factures. El camí és: observar, arreglar, endurir. Unes setmanes, no una tarda.

## El calendari

| Setmana | Què fas | Registre |
| --- | --- | --- |
| 0 | Inventari: **qui envia** amb el teu domini? | — |
| 1 | Observar | `p=none; np=reject; rua=…` |
| 2–5 | Llegir informes i arreglar cada font | — |
| 6 | Assajar | `p=quarantine; t=y; …` |
| 8 | Aplicar | `p=quarantine; np=reject; rua=…` |
| 12 | Si no hi ha persones escrivint a llistes | `p=reject; …` |

Abans, el pas intermedi es feia amb `pct=25`. Ja no existeix: ara és `t=y`.

## L'inventari

Pregunta a cada departament, no només a informàtica:

- [ ] Servidor de correu i núvol (Microsoft 365, Google)
- [ ] Butlletins i màrqueting
- [ ] Facturació i nòmines
- [ ] Botiga i formularis del web
- [ ] Tiquets i atenció al client
- [ ] Impressores, SAI, còpies, monitoratge

Per a cadascun: pot **signar amb DKIM amb el nostre domini**? Si no pot, dona-li un subdomini propi.

!!! tip "Subdominis per a serveis"
    `noticies.empresa.lab` per al butlletí. Si el proveïdor té un problema o cau en una llista negra, el correu de les persones no en pateix.

## Llegir un informe

Cada fila diu: aquesta adreça ha enviat tants missatges amb el teu domini, i ha passat o no.

| Veus | Segurament és | Fes |
| --- | --- | --- |
| Moltes files d'un proveïdor teu, DKIM no alineat | Falta configurar-lo | Demana la clau i publica-la |
| Adreces de tot el món, pocs missatges cadascuna | Suplantadors | Res: és el que atures |
| SPF fail i DKIM pass | Reenviaments | Res |
| Una adreça teva que no coneixes | Un servidor oblidat, **o compromès** | Investiga-ho avui |

Els informes porten adreces IP i dominis: si els envies a una eina externa, tingues-ho en compte al registre de tractaments.

## Comprovar

```bash
python3 exemples/avalua/revisa.py exemples/lab2/zona-bona.txt botiga.example
```

I amb un domini real: envia un missatge a un compte teu d'un altre proveïdor i mira `Authentication-Results`.

## Comprova què has après

??? question "Direcció vol p=reject demà perquè els han suplantat. Què proposes?"
    `np=reject` avui, que no té risc, i `p=quarantine` tan bon punt l'inventari estigui fet, prioritzant facturació. I avisar els clients: DMARC no atura el domini que s'assembla.

??? question "Per què és millor quarantine que reject si la gent participa en llistes?"
    Perquè moltes llistes canvien el missatge i trenquen la signatura. Amb `quarantine` el correu arriba, encara que sigui a brossa.
