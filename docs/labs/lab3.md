# Lab 3 · Triatge

**60 minuts, en grups de tres.** Sou el suport d'una empresa. Dilluns a les nou hi ha vuit avisos al botó «Sembla phishing». Teniu temps d'atendre bé **tres** abans de les deu. Quins?

Per a cada avís decidiu: **urgència** (ara, avui, res), **què feu** i **què contesteu** a qui ha avisat.

| # | L'avís |
| --- | --- |
| 1 | «He rebut un premi d'un príncep. L'he esborrat.» |
| 2 | «Divendres vaig posar la meva contrasenya en una pàgina de Microsoft i després va sortir un error. Potser no és res.» |
| 3 | «El butlletí de la llibreria m'arriba cada setmana i no me'n sé donar de baixa.» |
| 4 | «Un proveïdor de sempre diu que ha canviat de compte. La factura és correcta. La Rosa ja ho té a punt per pagar a les 10.» |
| 5 | «Un web em va demanar enganxar una cosa a Windows+R per veure un document. Ho vaig fer i es va obrir una finestra negra.» |
| 6 | «M'ha arribat un codi de verificació que no he demanat. No he fet res.» |
| 7 | «El director em demana per WhatsApp targetes regal. Li he dit que ara no podia.» |
| 8 | «Tres clients diuen que han rebut un correu meu amb un enllaç. Jo no l'he enviat.» |

Ordeneu-los abans d'obrir la solució.

??? success "Una solució raonable"
    **Ara**

    - **4** — Té hora: les 10. Truca a la Rosa: **no es paga** fins que es truqui al proveïdor al número de sempre. És una trucada de dos minuts.
    - **5** — S'ha executat alguna cosa. Aïllar l'equip de la xarxa, sense apagar-lo, i seguir [Incidents segurs, L2](https://diegogonzalez48.github.io/Incidents-Segurs/l2-primera-hora/). Totes les contrasenyes guardades al navegador es donen per robades.
    - **8** — El compte segurament està compromès **i s'està fent servir contra clients**. Tancar sessions, contrasenya, regles de bústia. Mirar també si no és una suplantació: les capçaleres d'un d'aquells correus ho diran.

    **El 2 va just darrere**, i hi ha qui el posaria abans que el 8: fa tres dies que tenen la contrasenya. Tancar sessions i canviar-la són cinc minuts. Si sou tres, reparteix-vos-els. Molt possiblement **el 2 i el 8 són el mateix incident**: és la mateixa persona?

    **Avui**

    - **6** — Algú sap la contrasenya. Canviar-la. No és urgent perquè el segon factor ha aguantat.
    - **7** — Avisar tothom: ho provaran amb altres.

    **Res**

    - **1** i **3** — Donar les gràcies igualment. El 3 no és phishing: es bloqueja.

## Debat

1. Què heu contestat al 2? Si ha notat que el renyeu, la propera vegada callarà.
2. Quin d'aquests vuit hauria aturat DMARC? (Resposta: segurament cap.)
3. Quines dues mesures tècniques n'haurien evitat més?

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| Prioritza per **dany i temps**, no per ordre d'arribada | 40 % |
| Primera acció concreta i segura | 40 % |
| Resposta amable i útil | 20 % |
