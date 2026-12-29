"""SPF, DKIM i DMARC (RFC 9989) contra una zona DNS desada en un fitxer. Per aprendre: no el posis en un servidor real.

La zona té una línia per registre:   nom TIPUS valor     (TIPUS: TXT, A, MX)
"""
import email, email.policy, ipaddress, re
from email.utils import parseaddr


class Zona:
    def __init__(self, cami):
        self.r = {}
        for n, linia in enumerate(open(cami, encoding='utf-8'), 1):
            linia = linia.strip()
            if not linia or linia.startswith('#'):
                continue
            try:
                nom, tipus, valor = linia.split(None, 2)
            except ValueError:
                raise SystemExit(f'{cami}:{n}: falta un camp')
            self.r.setdefault((nom.rstrip('.').lower(), tipus.upper()), []).append(valor.strip('"'))

    def busca(self, nom, tipus):
        return self.r.get((nom.rstrip('.').lower(), tipus), [])

    def existeix(self, nom):
        nom = nom.rstrip('.').lower()
        return any(n == nom or n.endswith('.' + nom) for n, _ in self.r)


def spf(zona, ip, domini, comptador=None):
    """Dona (resultat, consultes DNS fetes). Amb més de 10, permerror: ho diu l'RFC 7208."""
    comptador = comptador if comptador is not None else [0]
    regs = [t for t in zona.busca(domini, 'TXT') if t.lower().split(' ')[0] == 'v=spf1']
    if not regs:
        return 'none', comptador[0]
    if len(regs) > 1:
        return 'permerror', comptador[0]
    signe = {'+': 'pass', '-': 'fail', '~': 'softfail', '?': 'neutral'}
    adreca, redirigeix = ipaddress.ip_address(ip), None
    for terme in regs[0].split()[1:]:
        if terme.startswith('redirect='):
            redirigeix = terme[9:]
            continue
        q, m = (terme[0], terme[1:]) if terme[0] in signe else ('+', terme)
        nom, _, arg = m.partition(':')
        if nom in ('include', 'a', 'mx', 'exists', 'ptr'):
            comptador[0] += 1
            if comptador[0] > 10:
                return 'permerror', comptador[0]
        hi_es = False
        if nom in ('ip4', 'ip6'):
            hi_es = adreca in ipaddress.ip_network(arg, strict=False)
        elif nom == 'a':
            hi_es = ip in zona.busca(arg or domini, 'A')
        elif nom == 'mx':
            hi_es = any(ip in zona.busca(x.split()[-1], 'A') for x in zona.busca(arg or domini, 'MX'))
        elif nom == 'include':
            r, _ = spf(zona, ip, arg, comptador)
            if r in ('permerror', 'none'):
                return 'permerror', comptador[0]
            hi_es = r == 'pass'
        elif nom == 'all':
            hi_es = True
        if hi_es:
            return signe[q], comptador[0]
    if redirigeix:
        comptador[0] += 1
        return spf(zona, ip, redirigeix, comptador)
    return 'neutral', comptador[0]


def dkim_ok(zona, cru):
    """Dominis amb una signatura DKIM vàlida."""
    import dkim
    bons, d = [], dkim.DKIM(cru, minkey=1024)

    def dns(nom, timeout=5):
        t = zona.busca((nom.decode() if isinstance(nom, bytes) else nom), 'TXT')
        return t[0].encode() if t else None

    quantes = len(email.message_from_bytes(cru).get_all('DKIM-Signature', []))
    for i in range(quantes):
        try:
            if d.verify(i, dnsfunc=dns):
                bons.append(d.domain.decode().lower())
        except dkim.DKIMException:
            pass
    return bons, quantes


def etiquetes(text):
    return {k.strip().lower(): v.strip() for k, _, v in (p.partition('=') for p in text.split(';')) if k.strip()}


def politica(zona, domini):
    """Puja per l'arbre del DNS (màxim 8 consultes) i dona (domini organitzatiu, on és el registre, etiquetes)."""
    parts = domini.lower().rstrip('.').split('.')
    noms = ['.'.join(parts)]
    resta = parts[-7:] if len(parts) > 8 else parts[1:]
    while resta:
        noms.append('.'.join(resta))
        resta = resta[1:]
    trobats = []
    for nom in noms[:8]:
        regs = [t for t in zona.busca('_dmarc.' + nom, 'TXT') if t.lower().startswith('v=dmarc1')]
        if len(regs) == 1:
            e = etiquetes(regs[0])
            trobats.append((nom, e))
            if e.get('psd') == 'n':
                break
    if not trobats:
        return None, None, {}
    organitzatiu = trobats[-1][0]
    on, e = trobats[0] if trobats[0][0] == domini.lower() else trobats[-1]
    return organitzatiu, on, e


def avalua(zona, cru):
    m = email.message_from_bytes(cru, policy=email.policy.default)
    ip = re.search(r'\[([0-9a-fA-F.:]+)\]', str(m['Received']))[1]
    sobre = parseaddr(str(m['Return-Path']))[1].rpartition('@')[2].lower()
    de = parseaddr(str(m['From']))[1].rpartition('@')[2].lower()
    r_spf, consultes = spf(zona, ip, sobre)
    dominis_dkim, signatures = dkim_ok(zona, cru)
    org, on, e = politica(zona, de)

    def alineat(d, mode):
        return d == de if mode == 's' else org is not None and politica(zona, d)[0] == org

    ok_spf = r_spf == 'pass' and alineat(sobre, e.get('aspf', 'r'))
    ok_dkim = any(alineat(d, e.get('adkim', 'r')) for d in dominis_dkim)
    if org is None:
        dmarc, que = 'none', 'cap política'
    elif ok_spf or ok_dkim:
        dmarc, que = 'pass', 'acceptar'
    else:
        p = e.get('p', 'none')
        if on != de:
            p = e.get('sp', p)
            if not zona.existeix(de):
                p = e.get('np', p)
        if e.get('t') == 'y':
            p = {'reject': 'quarantine', 'quarantine': 'none'}.get(p, p)
        dmarc, que = 'fail', p
    return {'from': de, 'ip': ip, 'sobre': sobre, 'spf': r_spf, 'consultes': consultes,
            'dkim': ('pass (' + ', '.join(dominis_dkim) + ')') if dominis_dkim else 'fail' if signatures else 'none',
            'spf_alineat': ok_spf, 'dkim_alineat': ok_dkim, 'dmarc': dmarc, 'politica': que}
