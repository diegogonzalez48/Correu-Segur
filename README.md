# Correu segur

**🌐 Web: <https://diegogonzalez48.github.io/Correu-Segur/>**

Qui ha enviat aquest missatge? SPF, DKIM i DMARC (RFC 9989), xifratge entre servidors, phishing i frau del fals directiu. CFGS ASIX, perfil professional en ciberseguretat (suport per a 0375, 0378, C037, C038 i 0379). Unes 11 hores.

| Carpeta | Què fa |
| --- | --- |
| `exemples/avalua` | `avalua.py` avalua missatges contra una zona en un fitxer; `revisa.py` busca errors en una zona |
| `exemples/lab1` | Genera vuit missatges amb signatures DKIM de debò |
| `exemples/lab2` | Zona heretada, **mal feta a propòsit**, i una de corregida |

No s'envia cap correu ni es consulta cap DNS real.

## Proves

```bash
sudo apt install python3-dkim python3-cryptography
python3 proves/prova.py
```

A GitHub, amb Ubuntu 26.04, quan canvien els guions i l'1 de cada mes.

**No provat:** un domini i un servidor reals, MTA-STS i DANE, els panells de Microsoft 365 i Google, i els laboratoris amb alumnat.

El web es genera amb [Zensical](https://zensical.org/) i es publica a GitHub Pages amb cada `push` a `main` (Settings → Pages → Source: GitHub Actions).

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
