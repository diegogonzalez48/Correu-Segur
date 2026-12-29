# L6 · Phishing, avui

!!! abstract "En 1 minut"
    «Mira si hi ha faltes d'ortografia» ja no serveix. Avui el text és perfecte, l'enllaç pot ser **el de debò** i el segon factor es pot robar. Canvia la pregunta: no «sembla fals?», sinó «**què em demana que faci?**».

## Les famílies

| Què arriba | Què passa | Què ho atura |
| --- | --- | --- |
| **Web clonat** | Reenvia contrasenya i codi al web real, i es queda la **sessió** | Passkey o clau física |
| **Codi de dispositiu** | T'envia a la pàgina **real** de Microsoft a posar un codi que ha demanat ell | Bloquejar aquest flux |
| **«Verifica que ets humà»** | Et fa enganxar una ordre a Windows+R o al terminal | Saber que **cap** web demana això |
| **Codi QR** | T'emporta al mòbil, fora dels filtres de l'empresa | Filtrar imatges; obrir només amb el gestor |
| **Permís d'aplicació** | «Aquesta app vol llegir el teu correu» | Que només ho aprovi un administrador |
| **Trucada després del correu** | «Soc d'informàtica, llegeix-me el codi» | Penjar i trucar tu |

El segon va créixer molt el 2026: CrowdStrike en va comptar quinze vegades més el primer semestre.

!!! danger "🔒 Per què el codi de dispositiu enganya tothom"
    L'adreça és `microsoft.com` de debò, el cadenat és bo i el segon factor funciona. L'únic fals és **qui ha començat** l'inici de sessió. Norma: un codi que no has demanat tu, no s'escriu enlloc.

## Per què una passkey sí que aguanta

La passkey està lligada al **domini**. En un web clonat, el navegador no la troba i no hi ha res per robar. Un codi de sis xifres, en canvi, s'escriu a qualsevol lloc. Més detall a [Identitat segura](https://diegogonzalez48.github.io/Identitat-Segura/).

Compte: contra el **codi de dispositiu** no n'hi ha prou amb la passkey, perquè t'autentiques al lloc de debò. Cal **bloquejar el flux** on no es necessiti.

## El que fa l'administrador

- [ ] Segon factor resistent (passkeys), començant per qui mana i qui paga.
- [ ] Flux de codi de dispositiu, bloquejat per defecte.
- [ ] Consentiment d'aplicacions, només administradors.
- [ ] Etiqueta «extern» als correus de fora.
- [ ] Alertes: regles de reenviament noves a les bústies. És el primer que fa un intrús.
- [ ] Un **botó per avisar**, i algú que contesti.

## Les persones

Fer simulacres per enxampar gent i renyar-la aconsegueix una cosa: que ningú avisi quan cau. Mesura **quants avisen i com de ràpid**, no quants cliquen.

!!! tip "Una frase per penjar a la paret"
    Si has clicat, **digues-ho ara**. Els primers deu minuts valen més que tot el que vingui després.

## Si algú hi ha caigut

1. Tancar **totes les sessions** del compte. Canviar la contrasenya no sempre les tanca.
2. Contrasenya nova i revisar els mètodes de segon factor: n'han afegit un?
3. Regles de bústia, reenviaments i aplicacions autoritzades.
4. Què ha enviat o llegit aquell compte?
5. [Incidents segurs](https://diegogonzalez48.github.io/Incidents-Segurs/), si hi ha dades de persones.

## Comprova què has après

??? question "L'enllaç porta a microsoft.com i tens passkey. Pot ser phishing?"
    Sí: si et demana escriure un codi que no has demanat, estàs aprovant la sessió d'un altre.

??? question "Un web diu: prem Windows+R, enganxa i Enter. Què fa?"
    Executar al teu ordinador el que ell ha posat al porta-retalls. No hi ha cap verificació que funcioni així. Tanca i avisa.
