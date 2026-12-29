"""Prova l'avaluador, els vuit missatges i la zona heretada.  Ús: python3 proves/prova.py"""
import pathlib, sys, tempfile

arrel = pathlib.Path(__file__).resolve().parent.parent
sys.path[:0] = [str(arrel / 'exemples/avalua'), str(arrel / 'exemples/lab1')]
import genera
from correu import Zona, avalua, politica, spf
from revisa import revisa

n = 0


def be(cond, text):
    global n
    if not cond:
        sys.exit(f'FALLA · {text}')
    n += 1
    print(f'BÉ {n} · {text}')


t = pathlib.Path(tempfile.mkdtemp())
genera.main(t / 'lab1')
z = Zona(t / 'lab1/zona.txt')
bones = {1: ('pass', 'pass', 'pass', 'acceptar'), 2: ('fail', 'none', 'fail', 'quarantine'), 3: ('pass', 'pass', 'pass', 'acceptar'),
         4: ('pass', 'none', 'fail', 'quarantine'), 5: ('fail', 'pass', 'pass', 'acceptar'), 6: ('pass', 'fail', 'fail', 'quarantine'),
         7: ('pass', 'pass', 'pass', 'acceptar'), 8: ('none', 'none', 'fail', 'reject')}
for i, bo in bones.items():
    r = avalua(z, (t / f'lab1/{i:02}.eml').read_bytes())
    be((r['spf'], r['dkim'].split()[0], r['dmarc'], r['politica']) == bo, f'missatge {i}: {bo}')


def zona(text):
    f = t / 'z.txt'
    f.write_text(text, encoding='utf-8')
    return Zona(f)


z = zona('a.example TXT v=spf1 ' + ' '.join(f'include:i{k}.example' for k in range(11)) + ' -all\n' + ''.join(f'i{k}.example TXT v=spf1 ip4:10.0.0.{k} -all\n' for k in range(11)))
be(spf(z, '10.0.0.10', 'a.example')[0] == 'permerror' and spf(z, '10.0.0.9', 'a.example')[0] == 'pass', 'onze include: permerror')
z = zona('_dmarc.b.example TXT v=DMARC1; p=reject; t=y\nb.example TXT v=spf1 -all\n')
m = (t / 'lab1/02.eml').read_bytes().replace(b'empresa.lab', b'b.example')
be(avalua(z, m)['politica'] == 'quarantine', 't=y baixa un graó')
be(politica(z, 'a.b.c.d.e.f.g.h.b.example')[0] == 'b.example', "l'arbre es recorre des de noms molt llargs")
codis = {c for c, _ in revisa(Zona(arrel / 'exemples/lab2/zona-heretada.txt'), 'botiga.example')}
be(codis == {'SPF-DOBLE', 'SPF-TOTHOM', 'DMARC-NONE', 'DMARC-VELL', 'DMARC-FORA', 'DKIM-CURTA', 'DKIM-PROVES', 'MTASTS-NO'}, 'zona heretada: vuit avisos')
be(not revisa(Zona(arrel / 'exemples/lab2/zona-bona.txt'), 'botiga.example'), 'zona bona: cap avís')
print(f'{n} de 13')
