<!-- tags: mfk-kaavat, matematiikka, tilastot, regressio, numpy, pandas -->

# Tilastomatematiikka ja regressio

> Lähde: omat luentomuistiinpanot ja kertausmateriaali (insinööriopinnot, matematiikka 2–3).

Tilastomatematiikka kuvailee kerättyä aineistoa tunnusluvuilla: keskiluvut kertovat aineiston keskikohdan ja hajontaluvut sen vaihtelun. Korrelaatio ja regressio kertovat, miten kaksi muuttujaa riippuvat toisistaan. Datasta tulee näin koneoppimisen ja data-analytiikan pohja.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `n, N` | otoksen koko ja perusjoukon koko | kpl |
| `xᵢ, yᵢ` | i:s havaintoarvo | kuten muuttuja |
| `fᵢ` | arvon xᵢ frekvenssi (esiintymiskertojen määrä) | kpl |
| `Σ` | summa yli kaikkien havaintojen (i = 1 … n) | – |
| `x̄, ȳ` | otoksen keskiarvo ("x-viiva") | kuten muuttuja |
| `μ` | perusjoukon keskiarvo | kuten muuttuja |
| `Md, Mo` | mediaani ja moodi (tyyppiarvo) | kuten muuttuja |
| `s², s` | otoksen varianssi ja keskihajonta (jakaja n − 1) | yksikkö², yksikkö |
| `σ², σ` | perusjoukon varianssi ja keskihajonta (jakaja N) | yksikkö², yksikkö |
| `r` | Pearsonin korrelaatiokerroin, −1 … 1 | – |
| `r²` | selitysaste | – (%) |
| `a, b` | regressiosuoran y = ax + b kulmakerroin ja vakiotermi | y:n yks./x:n yks., y:n yks. |

## Peruskäsitteet

- **Perusjoukko (populaatio):** kaikki tutkittavat alkiot, koko `N`
- **Otos:** satunnaisesti valittu osajoukko, koko `n`. Jokaisella alkiolla on sama mahdollisuus tulla valituksi.
- **Tilastoyksikkö:** yksittäinen tutkittava alkio
- **Muuttuja:** mitattava ominaisuus, joko määrällinen tai laadullinen

### Mitta-asteikot

Asteikko ratkaisee, mitä tunnuslukuja saa käyttää.

| Asteikko | Ominaisuus | Esimerkki | Sallitut tunnusluvut |
|---|---|---|---|
| Luokittelu- eli nominaali | vain luokat, ei järjestystä | sukupuoli, puhelinmerkki | moodi |
| Järjestys- eli ordinaali | voidaan järjestää | mielipide 1–5, koulutusaste | moodi, mediaani |
| Välimatka- eli intervalli | erotuksilla on merkitys, nolla ei ole "ei mitään" | lämpötila °C, vuosiluku | + keskiarvo, keskihajonta |
| Suhde | aito nollakohta, suhteilla on merkitys | pituus, paino, ikä | kaikki |

## Keskiluvut

| Tunnusluku | Kaava tai ohje |
|---|---|
| **Keskiarvo** `x̄` | `x̄ = Σxᵢ / n` |
| Frekvenssijakaumalle | `x̄ = Σ fᵢxᵢ / n`, missä `n = Σ fᵢ` ja luokitellussa aineistossa `xᵢ` on luokkakeskus |
| **Mediaani** `Md` | **järjestä ensin!** Kun n on pariton, mediaani on alkio kohdassa `(n + 1)/2`. Kun n on parillinen, se on alkioiden `n/2` ja `n/2 + 1` keskiarvo. |
| **Moodi** `Mo` | useimmin esiintyvä arvo. Huippuja voi olla useampi, tai moodia ei ole lainkaan. |

## Hajontaluvut

| Tunnusluku | Otos | Perusjoukko |
|---|---|---|
| Vaihteluväli | `[min, max]`, pituus `max − min` | sama |
| Varianssi | `s² = Σ(xᵢ − x̄)² / (n − 1)` | `σ² = Σ(xᵢ − μ)² / N` |
| Keskihajonta | `s = √s²` | `σ = √σ²` |

> Otoksessa jaetaan luvulla `n − 1` ja perusjoukossa luvulla `N`. Suurilla aineistoilla (yli 30) ero on merkityksetön.

**Esimerkki:** aineisto 2, 4, 4, 5, 7, 8 (n = 6)

```
x̄  = 30 / 6 = 5
Md = (4 + 5) / 2 = 4,5
Mo = 4
s² = (9 + 1 + 1 + 0 + 4 + 9) / 5 = 4,8   →   s ≈ 2,19
```

## Korrelaatio

Pearsonin korrelaatiokerroin mittaa **lineaarista** riippuvuutta:

`r = Σ(xᵢ − x̄)(yᵢ − ȳ) / √( Σ(xᵢ − x̄)² · Σ(yᵢ − ȳ)² )`, ja `−1 ≤ r ≤ 1`

| \|r\| | Tulkinta |
|---|---|
| < 0,3 | heikko tai ei riippuvuutta |
| 0,3–0,6 | kohtalainen |
| 0,6–0,8 | huomattava |
| > 0,8 | voimakas |

- `r > 0`: nouseva pisteparvi, `r < 0`: laskeva
- **Selitysaste** `r² · 100 %` kertoo, kuinka suuren osan y:n vaihtelusta x selittää
- Korrelaatio ei todista syy-yhteyttä

## Pienimmän neliösumman suora (regressiosuora)

Sovitetaan pistejoukkoon `(xᵢ, yᵢ)` suora `y = ax + b`, jolle pisteiden pystysuorien etäisyyksien neliösumma on pienin.

```
a = ( nΣxᵢyᵢ − Σxᵢ·Σyᵢ ) / ( nΣxᵢ² − (Σxᵢ)² )
b = ȳ − a·x̄ = ( Σyᵢ − a·Σxᵢ ) / n
```

**Esimerkki:** viiden henkilön pituus `l` (cm) ja massa `m` (kg). Määritä suora `m = al + b`.

| l | m | l·m | l² |
|---|---|---|---|
| 189 | 90 | 17 010 | 35 721 |
| 167 | 68 | 11 356 | 27 889 |
| 172 | 79 | 13 588 | 29 584 |
| 180 | 88 | 15 840 | 32 400 |
| 172 | 75 | 12 900 | 29 584 |
| **Σ 880** | **Σ 400** | **Σ 70 694** | **Σ 155 178** |

```
a = (5·70 694 − 880·400) / (5·155 178 − 880²) = 1470 / 1490 ≈ 0,987
b = (400 − 0,987·880) / 5 ≈ −93,6
m ≈ 0,987·l − 93,6        (r ≈ 0,93, voimakas riippuvuus)
Ennuste 175 cm:lle: m ≈ 79 kg
```

## Python: NumPy ja pandas

```python
import numpy as np

l = np.array([189, 167, 172, 180, 172])
m = np.array([90, 68, 79, 88, 75])

a, b = np.polyfit(l, m, 1)            # 1. asteen sovitus = PNS-suora
r = np.corrcoef(l, m)[0, 1]
print(round(a, 3), round(b, 1))       # 0.987 -93.6
print(round(r, 2), f"{r**2:.0%}")     # 0.93 87%
print(round(a * 175 + b))             # 79
```

```python
import pandas as pd

data = pd.Series([2, 4, 4, 5, 7, 8])
print(data.mean(), data.median(), data.mode().tolist())   # 5.0 4.5 [4]
print(round(data.var(), 2), round(data.std(), 2))         # 4.8 2.19  (otos, n−1)
print(round(data.std(ddof=0), 2))                         # 2.0       (perusjoukko, N)
print(data.describe())                                    # kaikki kerralla
```

Katso myös: [Satunnaismuuttujat ja jakaumat](MFK%20kaavat/Matematiikka/jakaumat.md) · [Tilastotieteen kaavat (Vinkit)](Vinkit/AI-ML/tilastotieteen-kaavat.md) · [Pandas-huijauslappu](Vinkit/Python/pandas-huijauslappu-valinta-ja-wrangling.md)
