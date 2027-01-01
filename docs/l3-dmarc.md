# L3 · DMARC: lligar-ho

!!! abstract "En 1 minut"
    DMARC fa la pregunta que faltava: el domini que **veu la persona** coincideix amb el que ha passat SPF o DKIM? I diu què fer si no.

[![SPF mira d'on ve, DKIM si està sencer i DMARC si coincideix amb el remitent que es veu](assets/images/spf-dkim-dmarc.svg){ width="800" loading=lazy }](assets/images/spf-dkim-dmarc.svg)

## L'alineació

```text
DMARC passa  si  (SPF pass  I  sobre alineat amb From)
             o   (DKIM pass I  d= alineat amb From)
```

N'hi ha prou amb **una**. Alineat, per defecte, vol dir el mateix domini organitzatiu: `mail.empresa.lab` i `empresa.lab` ho estan.

Resultat real del missatge 4, el butlletí que l'empresa es bloqueja sola:

```text
04.eml
  From visible   empresa.lab
  SPF            pass per a butlletins.example des de 198.51.100.21 (no alineat)
  DKIM           none (no alineat)
  DMARC          fail -> quarantine
```

## La norma nova: RFC 9989

El maig de 2026, DMARC va passar a ser norma de l'IETF (RFC 9989, 9990 i 9991) i va substituir la 7489. Molts tutorials encara ensenyen la vella.

| Etiqueta | Estat | Què fa |
| --- | --- | --- |
| `p=` | Igual | `none`, `quarantine` o `reject` |
| `sp=` | Igual | Subdominis que existeixen |
| **`np=`** | Nova | Subdominis que **no existeixen**: `nomines.empresa.lab` |
| **`t=y`** | Nova | En proves: aplica un graó menys del que diu `p` |
| `psd=` | Nova | Per a qui gestiona sufixos com `.cat` |
| `pct=`, `rf=`, `ri=` | **Tretes** | No fan mal, però s'ignoren |

També canvia com es busca la política: abans calia una llista externa de sufixos; ara es **puja per l'arbre del DNS**, amb un màxim de vuit consultes.

!!! tip "np=reject, avui mateix"
    Ningú legítim envia des d'un subdomini que no existeix. És la millora més segura que pots fer. Al lab 1 atura el missatge 8 encara que `p` sigui més tova.

## Les polítiques

| Política | Què demanes al receptor |
| --- | --- |
| `none` | Res. **Només observar** |
| `quarantine` | A la carpeta de brossa |
| `reject` | No l'acceptis |

És una **petició**. L'RFC diu que el receptor no hauria de rebutjar només per això, sense mirar res més, i que els dominis on la gent escriu a llistes de correu no haurien de publicar `p=reject`. Mira el missatge 6: és d'en Pau, és bo i falla.

## Els informes

`rua=mailto:dmarc@empresa.lab` fa que els grans receptors t'enviïn cada dia un resum en XML: qui ha enviat amb el teu domini, des d'on i què ha passat. És la manera de descobrir aquell programa de facturació que ningú recordava.

Si l'adreça és d'un **altre** domini, aquest ho ha d'autoritzar al seu DNS:

```text
botiga.example._report._dmarc.analitza.example  TXT  "v=DMARC1"
```

## Comprova què has après

??? question "SPF pass i DKIM pass, i DMARC fail. Com pot ser?"
    Han passat per a un altre domini. Cap dels dos està alineat amb el `From`.

??? question "Tens p=none des de fa dos anys. Estàs protegit?"
    No. Tens informació, si algú llegeix els informes. Un estafador pot continuar enviant en nom teu.
