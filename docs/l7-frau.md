# L7 · El fals directiu

!!! abstract "En 1 minut"
    No hi ha virus, ni enllaç, ni adjunt. Només algú que demana diners fent-se passar per un altre. S'atura amb un **procediment**, no amb un antivirus.

## Les tres variants

| Variant | Què diu | Ganxo |
| --- | --- | --- |
| **Directiu** | «Necessito una transferència, és confidencial» | Autoritat i secret |
| **Proveïdor** | «Hem canviat de compte bancari» | Rutina |
| **Nòmina** | «Soc la Marta, canvia'm el compte» | Amabilitat |

La del proveïdor és la més perillosa: sovint han entrat a la bústia **del proveïdor** i contesten dins d'una conversa de debò, amb la factura de debò i l'import correcte. SPF, DKIM i DMARC donen `pass` perquè el correu **és** seu.

Avui també amb trucades i vídeos amb la veu imitada. «L'he sentit parlar» ja no és una comprovació.

## Senyals

- [ ] Pressa, i una raó per no trucar («estic en una reunió»).
- [ ] Secret: «no ho comentis amb ningú».
- [ ] Un canvi de compte, d'adreça o de canal.
- [ ] El `Reply-To` va a un altre lloc.
- [ ] Un domini que s'assembla: `empresa-lab`, `ernpresa` (r i n fan una m), un altre final.

## El procediment

!!! success "La regla de les dues persones i les dues vies"
    Cap canvi de compte bancari es fa sense **trucar al número que ja teníem**, no al del correu. I a partir d'un import, signen **dues persones**. **Sense excepcions per al director**, i que ho digui el director.

La part tècnica:

- `np=reject` i DMARC: treuen la suplantació exacta.
- Vigilar dominis semblants: registra els més evidents i mira els registres de certificats públics.
- Un avís al client quan el nom visible és d'un directiu i l'adreça és de fora.

## Si ja s'ha pagat

El temps ho és tot:

1. **Truca al banc ara** i demana que intenti la retrocessió. No enviïs un correu.
2. No esborris res: correus sencers amb capçaleres.
3. Denuncia als Mossos o a la Policia.
4. Avisa el proveïdor: potser és ell qui té l'intrús, i altres clients cauran.
5. Mira si la bústia compromesa és **la vostra**.

## Comprova què has après

??? question "Un proveïdor de fa deu anys envia una factura real amb un compte nou. Tot dona pass. Què fas?"
    Trucar al telèfon que ja teníem. L'autenticació diu que surt de la seva bústia, no que l'escrigui ell.

??? question "Per què la norma ha d'incloure el director?"
    Perquè l'estafa consisteix a fer-se passar per ell. Si ell se la pot saltar, l'estafador també.
