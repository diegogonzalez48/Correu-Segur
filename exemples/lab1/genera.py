#!/usr/bin/env python3
"""Crea una zona DNS i vuit missatges inventats, amb signatures DKIM de debò.  Ús: genera.py CARPETA
(cal python3-dkim i python3-cryptography)"""
import base64, pathlib, sys
import dkim
from cryptography.hazmat.primitives import serialization as ser
from cryptography.hazmat.primitives.asymmetric import rsa


def clau():
    k = rsa.generate_private_key(65537, 2048)
    pem = k.private_bytes(ser.Encoding.PEM, ser.PrivateFormat.TraditionalOpenSSL, ser.NoEncryption())
    pub = k.public_key().public_bytes(ser.Encoding.DER, ser.PublicFormat.SubjectPublicKeyInfo)
    return pem, base64.b64encode(pub).decode()


def missatge(ip, sobre, de, assumpte, text, signa=None, canvia=None):
    cos = (f'From: {de}\r\nTo: laia@client.example\r\nSubject: {assumpte}\r\nDate: Mon, 01 Feb 2027 09:00:00 +0100\r\n'
           f'Message-ID: <{abs(hash(assumpte)) % 10**8}@lab.example>\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=utf-8\r\n\r\n{text}\r\n').encode()
    if signa:
        domini, pem = signa
        cos = dkim.sign(cos, b's2027', domini.encode(), pem, include_headers=[b'from', b'to', b'subject', b'date']) + cos
    if canvia:
        cos = canvia(cos)
    return f'Return-Path: <{sobre}>\r\nReceived: from remitent (remitent [{ip}]) by mx.client.example; Mon, 01 Feb 2027 09:00:01 +0100\r\n'.encode() + cos


def main(d):
    d.mkdir(parents=True)
    (kp, pp), (kl, pl) = clau(), clau()
    (d / 'zona.txt').write_text(f'''# L'empresa
empresa.lab TXT v=spf1 mx include:_spf.butlletins.example -all
empresa.lab MX 10 mail.empresa.lab
mail.empresa.lab A 192.0.2.10
s2027._domainkey.empresa.lab TXT v=DKIM1; k=rsa; p={pp}
_dmarc.empresa.lab TXT v=DMARC1; p=quarantine; sp=quarantine; np=reject; rua=mailto:dmarc@empresa.lab
# El proveïdor de butlletins
_spf.butlletins.example TXT v=spf1 ip4:198.51.100.0/24 -all
butlletins.example TXT v=spf1 include:_spf.butlletins.example -all
# Una llista de correu
llista.example TXT v=spf1 ip4:192.0.2.77 -all
# Un domini que s'assembla al nostre
empresa-lab.example TXT v=spf1 ip4:203.0.113.50 -all
s2027._domainkey.empresa-lab.example TXT v=DKIM1; k=rsa; p={pl}
_dmarc.empresa-lab.example TXT v=DMARC1; p=reject
''', encoding='utf-8')
    e = ('empresa.lab', kp)
    casos = [
        missatge('192.0.2.10', 'pau@empresa.lab', 'Pau Serra <pau@empresa.lab>', 'Pressupost', "T'envio el pressupost que vam parlar.", e),
        missatge('203.0.113.9', 'x@empresa.lab', 'Pau Serra <pau@empresa.lab>', 'Canvi de compte', 'A partir d\'avui, paga en aquest altre compte.'),
        missatge('198.51.100.20', 'rebot@butlletins.example', 'Empresa <noticies@empresa.lab>', 'Butlletí de febrer', 'Novetats del mes.', e),
        missatge('198.51.100.21', 'rebot@butlletins.example', 'Empresa <ofertes@empresa.lab>', 'Rebaixes', 'Només aquesta setmana.'),
        missatge('192.0.2.200', 'pau@empresa.lab', 'Pau Serra <pau@empresa.lab>', 'Reunió', 'Quedem dijous a les deu.', e),
        missatge('192.0.2.77', 'rebots@llista.example', 'Pau Serra <pau@empresa.lab>', 'Dubte tècnic', 'Algú ha provat la versió nova?', e,
                 lambda c: c.replace(b'Subject: ', b'Subject: [llista] ', 1)),
        missatge('203.0.113.50', 'pau@empresa-lab.example', 'Pau Serra <pau@empresa-lab.example>', 'Factura pendent', 'Adjunto la factura. Cal pagar-la avui.', ('empresa-lab.example', kl)),
        missatge('203.0.113.60', 'x@nomines.empresa.lab', 'Recursos Humans <rrhh@nomines.empresa.lab>', 'La teva nòmina', 'Confirma les teves dades.'),
    ]
    for n, c in enumerate(casos, 1):
        (d / f'{n:02}.eml').write_bytes(c)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(pathlib.Path(sys.argv[1]))
    print(f'Fet: {sys.argv[1]}')
