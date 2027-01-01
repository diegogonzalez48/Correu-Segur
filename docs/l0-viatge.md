# L0 · Com viatja un correu

!!! abstract "En 1 minut"
    Un correu té **dos** remitents, com una carta: el del **sobre** i el del **paper de dins**. Tu només veus el de dins. I qui escriu hi posa el que vol.

## Els dos remitents

[![El sobre el miren els servidors i el paper el veu la persona](assets/images/sobre-i-paper.svg){ width="800" loading=lazy }](assets/images/sobre-i-paper.svg)

| | Sobre | Paper |
| --- | --- | --- |
| Nom tècnic | `MAIL FROM`, *Return-Path* | Capçalera `From:` |
| Qui el fa servir | Els servidors, per tornar els errors | La persona que llegeix |
| Qui el comprova | SPF | **Ningú, si no hi ha DMARC** |

Una conversa SMTP, simplificada:

```text
MAIL FROM:<rebot@butlletins.example>      ← sobre
RCPT TO:<laia@client.example>
DATA
From: Empresa <noticies@empresa.lab>      ← paper
Subject: Butlletí de febrer
```

Que siguin diferents és **normal**: butlletins, llistes, programes de facturació.

## Llegir les capçaleres

Es llegeixen **de baix a dalt**: cada servidor afegeix el seu `Received:` a sobre.

```text
Return-Path: <pau@empresa.lab>
Received: from remitent (remitent [203.0.113.9]) by mx.client.example; …
From: Pau Serra <pau@empresa.lab>
```

| Mira | Pregunta |
| --- | --- |
| El `Received` **del teu servidor** | Des de quina adreça ha arribat? És l'únic de confiança |
| `Authentication-Results` | Què han donat SPF, DKIM i DMARC? |
| `Return-Path` i `From` | Són del mateix domini? |
| `Reply-To` | Si contesto, a qui li arriba? |

!!! danger "🔒 Tot el que hi ha per sota del teu servidor es pot inventar"
    Els `Received` anteriors els ha pogut escriure l'atacant. I un `Authentication-Results` que no hagi posat **el teu** servidor no val res: els servidors ben configurats esborren els que venen de fora amb el seu nom.

## El nom que es veu

`"Pau Serra <pau@empresa.lab>" <x@altre.example>` ensenya al mòbil només «Pau Serra <pau@empresa.lab>». L'adreça de debò és l'última. Cap de les tres tecnologies comprova el **nom** visible.

## Prova-ho

Al teu correu, busca «Mostra l'original» en un missatge del banc i en un butlletí. Compara sobre i paper.

## Comprova què has après

??? question "Return-Path i From són diferents. És sospitós?"
    Per si sol, no. És el que fan tots els butlletins. El que importa és si **algun** dels mecanismes demostra que el domini del `From` hi ha donat permís.

??? question "Per què els Received es llegeixen de baix a dalt?"
    Perquè cada servidor escriu a sobre. El primer salt és a baix; el teu servidor, a dalt.
