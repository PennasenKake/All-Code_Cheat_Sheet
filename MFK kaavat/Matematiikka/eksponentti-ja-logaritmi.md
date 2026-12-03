<!-- tags: mfk-kaavat, matematiikka, logaritmi, eksponentti, desibeli -->

# Eksponentti- ja logaritmifunktiot

> Lähde: omat luentomuistiinpanot (insinööriopinnot, matematiikka 2).

Eksponenttifunktio kuvaa tasaista prosentuaalista kasvua tai vähenemistä, esimerkiksi korkoa, radioaktiivista hajoamista tai latautumista. Logaritmi on sen käänteisfunktio: se kertoo, **mihin potenssiin** kantaluku pitää korottaa.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `a` | kantaluku (aˣ, logₐ x); a > 0 ja a ≠ 1 | – |
| `x, r` | eksponentti / muuttuja | – |
| `e ≈ 2,71828` | Neperin luku | – |
| `lg, log` | 10-kantainen logaritmi | – |
| `ln` | luonnollinen logaritmi (kantaluku e) | – |
| `N(t), N₀` | määrä hetkellä t ja alkuarvo hetkellä t = 0 | esim. €, kpl |
| `q` | kasvu- tai vähenemiskerroin per aikayksikkö | – |
| `p` | muutos prosentteina per aikayksikkö | % |
| `t` | aika (aikayksiköiden lukumäärä) | esim. vuosi |
| `L` | taso desibeleinä | dB |
| `P₁, P₂` | verrattavat tehot (vertailu- ja mitattu teho) | W |
| `U₁, U₂` | verrattavat jännitteet | V |
| `I, I₀` | äänen intensiteetti ja kuulokynnys 10⁻¹² W/m² | W/m² |

## Funktiot

- **Potenssifunktio:** `f(x) = xʳ`, missä `r ∈ ℝ` ja `x > 0`
- **Eksponenttifunktio:** `f(x) = aˣ`, missä `x ∈ ℝ`, `a > 0` ja `a ≠ 1`
  - `a > 1` → kasvava (esim. `2ˣ`, `3ˣ`)
  - `0 < a < 1` → vähenevä (esim. `(½)ˣ = 2⁻ˣ`)
  - kulkee aina pisteen `(0, 1)` kautta
- **Logaritmifunktio:** `f(x) = logₐ x`, määritelty kun `x > 0`

## Logaritmin määritelmä

`logₐ b = x  ⟺  aˣ = b`

| Merkintä | Kantaluku | Esimerkki |
|---|---|---|
| `lg x` tai `log x` | 10 | `lg 1000 = 3` |
| `ln x` | e ≈ 2,71828 | `ln e² = 2` |
| `log₂ x` | 2 | `log₂ 8 = 3` |

## Laskusäännöt

| Sääntö | Kaava |
|---|---|
| Tulo | `logₐ(xy) = logₐ x + logₐ y` |
| Osamäärä | `logₐ(x/y) = logₐ x − logₐ y` |
| Potenssi | `logₐ(xʳ) = r · logₐ x` |
| Kannanvaihto | `logₐ x = ln x / ln a = lg x / lg a` |
| Erikoisarvot | `logₐ 1 = 0`, `logₐ a = 1`, `a^(logₐ x) = x` |

## Eksponenttiyhtälöt

**Tapa 1: sama kantaluku molemmille puolille**

```
2^(x+1) = 32
2^(x+1) = 2⁵   →   x + 1 = 5   →   x = 4
```

**Tapa 2: otetaan logaritmi molemmista puolista**

```
3ˣ = 20
x · ln 3 = ln 20
x = ln 20 / ln 3 ≈ 2,727
```

**Kasvu- ja vähenemismalli:** `N(t) = N₀ · qᵗ`
- kasvu p % → `q = 1 + p/100`
- väheneminen p % → `q = 1 − p/100`

Esimerkki: 2000 € kasvaa 3 % vuodessa. Milloin summa ylittää 3000 €?
`2000 · 1,03ᵗ = 3000 → t = ln 1,5 / ln 1,03 ≈ 13,7`, eli 14. vuonna.

## Logaritmiyhtälöt

1. Kirjoita määrittelyehto: logaritmin argumentin on oltava `> 0`
2. Yhdistä logaritmit laskusäännöillä yhdeksi logaritmiksi
3. Pura logaritmi määritelmällä: `logₐ x = c → x = aᶜ`
4. **Tarkista**, että ratkaisu täyttää määrittelyehdon

```
lg(x) + lg(x − 3) = 1        ehto: x > 3
lg(x(x − 3)) = 1
x² − 3x = 10
x² − 3x − 10 = 0  →  x = 5  tai  x = −2 (hylätään, ei täytä ehtoa)
```

## Desibelit (dB)

Desibeli on logaritminen suhdeluku, jota käytetään tietoliikenteessä, äänitekniikassa ja vahvistimissa.

| Suure | Kaava |
|---|---|
| Teho | `L = 10 · lg(P₂ / P₁)` dB |
| Jännite / virta | `L = 20 · lg(U₂ / U₁)` dB |
| Äänenpainetaso | `L = 10 · lg(I / I₀)`, missä `I₀ = 10⁻¹² W/m²` |

Muistisäännöt tehon suhteelle:
- `+3 dB` ≈ teho kaksinkertaistuu
- `+10 dB` = teho kymmenkertaistuu
- `−3 dB` ≈ teho puolittuu
- vahvistusten dB-arvot **lasketaan yhteen**, kun kertoimet kerrottaisiin keskenään

## Python

```python
import math

print(math.log(20) / math.log(3))   # 2.7268... (3^x = 20)
print(math.log(1.5, 1.03))          # 13.717... vuotta
print(math.log10(1000), math.log2(8))  # 3.0 3.0

# Desibelit
def db_teho(p2, p1):
    return 10 * math.log10(p2 / p1)

def teho_suhde(db):
    return 10 ** (db / 10)

print(round(db_teho(2, 1), 2))      # 3.01
print(round(teho_suhde(-20), 4))    # 0.01  → −20 dB = 1 % tehosta
```

```python
import sympy as sp

x = sp.symbols("x", positive=True)
print(sp.solve(sp.log(x, 10) + sp.log(x - 3, 10) - 1, x))  # [5]
```
