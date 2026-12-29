# A · Full de referència

## Consultes

```bash
dig +short MX empresa.cat
dig +short TXT empresa.cat | grep spf1
dig +short TXT SELECTOR._domainkey.empresa.cat
dig +short TXT _dmarc.empresa.cat
dig +short TXT _mta-sts.empresa.cat
openssl s_client -connect mail.empresa.cat:25 -starttls smtp </dev/null 2>/dev/null | openssl x509 -noout -subject -dates
```

## Què comprova cadascun

| | Mira | Es trenca amb |
| --- | --- | --- |
| SPF | IP contra el domini del **sobre** | Reenviaments, més de 10 consultes |
| DKIM | Signatura del domini `d=` | Canvis al missatge |
| DMARC | Que un dels dos coincideixi amb el **From** | Tots dos trencats o no alineats |

## Punt de partida

```text
empresa.lab         TXT  "v=spf1 mx -all"
_dmarc.empresa.lab  TXT  "v=DMARC1; p=none; np=reject; rua=mailto:dmarc@empresa.lab"
```

Domini que no envia correu:

```text
vell.example         TXT  "v=spf1 -all"
_dmarc.vell.example  TXT  "v=DMARC1; p=reject"
vell.example         MX   0 .
```

## Si algú ha donat la contrasenya

Tancar sessions → contrasenya → segon factor → regles i reenviaments → aplicacions autoritzades → què ha enviat.
