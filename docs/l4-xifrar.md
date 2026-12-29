# L4 · Xifrar pel camí

!!! abstract "En 1 minut"
    Entre servidors, el correu es xifra «si es pot». Un atacant al mig pot fer que **no es pugui**. MTA-STS i DANE ho converteixen en obligatori.

## El problema: STARTTLS

El servidor pregunta «saps xifrar?». Si algú al mig esborra la resposta, el correu surt **en clar** i ningú se n'adona. I encara que xifri, sovint ningú comprova el certificat.

## Les tres solucions

| | Com funciona | Cal |
| --- | --- | --- |
| **MTA-STS** | Publiques per HTTPS «a mi, només xifrat i en aquests servidors» | Un web amb certificat públic |
| **DANE** | L'empremta del certificat és al DNS (TLSA) | **DNSSEC** |
| **TLS-RPT** | Et diuen quan ha fallat | Només un registre |

MTA-STS són dues peces:

```text
_mta-sts.empresa.cat    TXT  "v=STSv1; id=20270201"
_smtp._tls.empresa.cat  TXT  "v=TLSRPTv1; rua=mailto:tls@empresa.cat"
```

I a `https://mta-sts.empresa.cat/.well-known/mta-sts.txt`:

```text
version: STSv1
mode: testing
mx: mail.empresa.cat
max_age: 86400
```

Comença amb `testing`, llegeix els informes i passa a `enforce`. Cada cop que canviïs el fitxer, canvia l'`id`.

!!! danger "🔒 Amb enforce, el certificat és vital"
    Si caduca, deixes de **rebre** correu dels servidors que ho comproven. Vigila'l: [Certificats segurs, L4](https://diegogonzalez48.github.io/Certificats-Segurs/l4-renovar/).

## Això no és xifratge d'extrem a extrem

El correu es desxifra a **cada servidor**. Per a una cosa realment confidencial:

- **S/MIME** o **OpenPGP**: només ho obre el destinatari. L'assumpte, normalment, queda a la vista.
- O no enviar-ho per correu: un enllaç que caduqui, amb inici de sessió.

I enviar el ZIP en un correu i la contrasenya en el següent **no protegeix de res**: qui en llegeix un, llegeix l'altre.

## Des de l'ordinador al servidor

Ports **993** (IMAP) i **465** (enviament), amb TLS des del principi. Tanca el 110 i el 143.

!!! warning "Impressores i Microsoft 365"
    Microsoft comença a desactivar per defecte l'enviament SMTP amb usuari i contrasenya a finals de gener de 2027. Es podrà tornar a activar un temps; la data final l'anunciarà el segon semestre. És el que fan servir moltes impressores per «escanejar a correu», copiadores i guions vells. Fes-ne la llista **abans**.

## Comprova què has après

??? question "Per què STARTTLS sol no n'hi ha prou?"
    Perquè és opcional i la negociació va en clar: qui és al mig pot fer veure que l'altre no sap xifrar.

??? question "Has canviat de servidor de correu i MTA-STS diu enforce amb el nom vell. Què passa?"
    Els servidors que ho comproven no t'entregaran res fins que caduqui la política que tenen guardada. Primer s'actualitza la política, s'espera el `max_age`, i després es canvia l'MX.
