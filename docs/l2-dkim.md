# L2 · DKIM: signar

!!! abstract "En 1 minut"
    El servidor **signa** el missatge amb una clau privada. La pública és al DNS. Si algú canvia una lletra pel camí, la signatura no quadra.

## Com és

A la capçalera:

```text
DKIM-Signature: v=1; a=rsa-sha256; d=empresa.lab; s=s2027;
  h=from : to : subject : date; bh=…; b=…
```

I al DNS, a `s2027._domainkey.empresa.lab`:

```text
v=DKIM1; k=rsa; p=MIIBIjANBgkq…
```

| Camp | Què és |
| --- | --- |
| `d=` | Domini que signa. **És el que compara DMARC** |
| `s=` | Selector: quina clau. En pots tenir moltes alhora |
| `h=` | Capçaleres signades. `from` hi ha de ser sempre |
| `bh=` i `b=` | Empremta del cos i signatura |

## SPF i DKIM es completen

| Cas | SPF | DKIM |
| --- | --- | --- |
| Reenviament normal | Es trenca | **Aguanta** |
| Llista que afegeix `[llista]` a l'assumpte | Es trenca | Es trenca |
| Proveïdor de butlletins | Surt amb el domini d'ell | Pot signar **amb el teu** |

Per això cal tenir-los tots dos: són els missatges 5, 6 i 3 del [lab 1](labs/lab1.md).

## Claus

- **RSA de 2048 bits.** Les de 1024 són massa curtes. Hi ha Ed25519, però no tots els receptors l'entenen: si la fas servir, signa amb totes dues.
- **Un selector per servei**: `s2027` per al servidor, `news` per al butlletí. Si el proveïdor falla, treus la seva i prou.
- **Canvia-les cada any**, i quan plegui qui les tenia.

Rotar sense perdre correu:

1. Publica la clau nova amb un **selector nou**.
2. Espera que el DNS es propagui i canvia el servidor.
3. Deixa la vella una setmana, per als missatges que encara viatgen.
4. Buida-la: `p=` sense res vol dir **revocada**.

!!! danger "🔒 `t=y` no és «actiu»"
    Vol dir «estic en proves: tracta'l com si no estigués signat». Es posa el primer dia i s'hi queda anys. Al [lab 2](labs/lab2.md) n'hi ha un.

## El que DKIM no diu

Que el missatge sigui honrat ni que sigui recent. Un missatge ben signat es pot **tornar a enviar** a mil persones i la signatura continua sent bona.

## Comprova què has après

??? question "Un proveïdor signa amb d=proveidor.example. Serveix per al teu DMARC?"
    No: el domini no és el teu. Li has de demanar que signi amb `d=empresa.lab`, publicant la clau que et doni.

??? question "Per què un selector per a cada servei?"
    Per poder revocar-ne un sense tocar la resta, i per saber als informes qui falla.
