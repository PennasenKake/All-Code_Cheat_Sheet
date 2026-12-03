<!-- tags: mfk-kaavat, matematiikka, derivaatta, integraali, sympy -->

# Derivaatta ja integraali

> Lähde: omat luentomuistiinpanot (insinööriopinnot, matematiikka 2).

Derivaatta kertoo funktion **muutosnopeuden** eli kuvaajan tangentin kulmakertoimen. Integraali on derivoinnin käänteistoimitus, ja määrätty integraali antaa **pinta-alan** käyrän alla.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `f(x), g(x)` | funktio (g usein yhdistetyn funktion sisäfunktio) | – |
| `f'(x), y', dy/dx, Df(x)` | derivaatta eli muutosnopeus, kaikki tarkoittavat samaa | – |
| `h` | derivaatan määritelmässä pieni lisäys x:ään, h → 0 | – |
| `c` | vakio, eli luku joka ei riipu x:stä | – |
| `n` | potenssin eksponentti (xⁿ) | – |
| `x₀` | tarkasteltava kohta, esim. tangentin sivuamispiste | – |
| `F(x)` | integraalifunktio, jolle F'(x) = f(x) | – |
| `C` | integroimisvakio: mikä tahansa vakio, koska vakion derivaatta on 0 | – |
| `∫ f(x) dx` | integraali; dx kertoo, minkä muuttujan suhteen integroidaan | – |
| `a, b` | määrätyn integraalin ala- ja yläraja (∫ₐᵇ) | – |
| `A` | pinta-ala | – |
| `n, Δx` | suorakulmioiden lukumäärä ja yhden leveys, Δx = (b − a)/n | – |

## Derivaatan määritelmä

`f'(x) = lim(h→0) ( f(x + h) - f(x) ) / h`

Merkinnät: `f'(x)`, `y'`, `dy/dx`, `Df(x)`

## Derivointisäännöt

| Funktio | Derivaatta |
|---|---|
| `c` (vakio) | `0` |
| `xⁿ` | `n·xⁿ⁻¹` |
| `c·f(x)` | `c·f'(x)` |
| `f + g` | `f' + g'` |
| `f · g` (tulo) | `f'g + fg'` |
| `f / g` (osamäärä) | `(f'g - fg') / g²` |
| `eˣ` | `eˣ` |
| `aˣ` | `aˣ · ln a` |
| `ln x` | `1/x` |
| `sin x` | `cos x` |
| `cos x` | `-sin x` |
| `tan x` | `1 / cos²x` |

**Esimerkki:** `f(x) = x² + 2x + 5`, `f'(1) = ?`

```
f'(x) = 2x + 2
f'(1) = 2·1 + 2 = 4
```

**Esimerkki:** `U(t) = √3·sin t + ½·cos t`, `U'(π/3) = ?`

```
U'(t)   = √3·cos t - ½·sin t
U'(π/3) = √3·½ - ½·(√3/2) = √3/4
```

## Yhdistetty funktio (ketjusääntö)

`D f(g(x)) = f'(g(x)) · g'(x)`, eli **ulkofunktion derivaatta × sisäfunktion derivaatta**.

| Funktio | Derivaatta |
|---|---|
| `(ax + b)ⁿ` | `n·a·(ax + b)ⁿ⁻¹` |
| `e^(g(x))` | `g'(x)·e^(g(x))` |
| `ln g(x)` | `g'(x) / g(x)` |
| `sin g(x)` | `g'(x)·cos g(x)` |
| `√g(x)` | `g'(x) / (2√g(x))` |

**Esimerkki:** `D (3x² + 1)⁵ = 5·(3x² + 1)⁴ · 6x = 30x·(3x² + 1)⁴`

## Derivaatan sovellukset

**Kulkukaavio ja ääriarvot**
1. Derivoi: `f'(x)`
2. Ratkaise derivaatan nollakohdat: `f'(x) = 0`
3. Tutki `f'`:n merkki nollakohtien välissä: `+` kasvava ja `−` vähenevä
4. Merkin vaihto `+ → −` on maksimi, `− → +` on minimi

**Suljetun välin suurin ja pienin arvo:** vertaa arvoja derivaatan nollakohdissa **ja** välin päätepisteissä.

**Tangentin yhtälö pisteessä `x₀`:** `y - f(x₀) = f'(x₀)·(x - x₀)`

## Integraalifunktio

`F(x)` on `f(x)`:n integraalifunktio, jos `F'(x) = f(x)`. Merkintä: `∫ f(x) dx = F(x) + C`

| `f(x)` | `∫ f(x) dx` |
|---|---|
| `xⁿ` (n ≠ −1) | `xⁿ⁺¹ / (n + 1) + C` |
| `1/x` | `ln\|x\| + C` |
| `eˣ` | `eˣ + C` |
| `e^(ax)` | `(1/a)·e^(ax) + C` |
| `sin x` | `-cos x + C` |
| `cos x` | `sin x + C` |
| `(ax + b)ⁿ` | `(ax + b)ⁿ⁺¹ / (a(n + 1)) + C` |

**Yhdistetyn funktion integrointi:** `∫ f'(x)·g(f(x)) dx = G(f(x)) + C`. Etsi lausekkeesta sisäfunktio, jonka derivaatta on tulon tekijänä.

Esimerkki: `∫ 2x·(x² + 1)³ dx = (x² + 1)⁴ / 4 + C`

## Määrätty integraali

`∫ₐᵇ f(x) dx = F(b) - F(a)`

- Kun `f(x) ≥ 0`, määrätty integraali on käyrän ja x-akselin väliin jäävä **pinta-ala**
- Kun käyrä on x-akselin alapuolella, integraali on negatiivinen, joten pinta-alaan otetaan itseisarvo
- Kahden käyrän välinen ala: `A = ∫ₐᵇ ( ylempi − alempi ) dx`

**Esimerkki:** alue käyrän `y = x²`, x-akselin ja suoran `x = 4` välissä

Tarkka arvo: `∫₀⁴ x² dx = [x³/3]₀⁴ = 64/3 ≈ 21,33`

Likiarvo suorakulmioilla (keskipistesääntö):

| n | Δx | Laskettu | Likiarvo |
|---|---|---|---|
| 2 | 2 | `1²·2 + 3²·2` | 20 |
| 4 | 1 | `0,5² + 1,5² + 2,5² + 3,5²` | 21 |

Mitä enemmän suorakulmioita, sitä lähempänä tarkkaa arvoa ollaan.

## Python: SymPy ja numeerinen integrointi

```python
import sympy as sp

x, t = sp.symbols("x t")

print(sp.diff(x**2 + 2 * x + 5, x))               # 2*x + 2
print(sp.diff((3 * x**2 + 1) ** 5, x))            # 30*x*(3*x**2 + 1)**4
print(sp.integrate(2 * x * (x**2 + 1) ** 3, x))   # x**8/4 + x**6 + 3*x**4/2 + x**2  (= (x²+1)⁴/4 + vakio)
print(sp.integrate(x**2, (x, 0, 4)))              # 64/3

# Ääriarvot: f(x) = x³ - 3x
f = x**3 - 3 * x
print(sp.solve(sp.diff(f, x), x))                 # [-1, 1]
```

```python
import numpy as np
from scipy.integrate import quad

# Keskipistesääntö: n suorakulmiota välillä [0, 4]
def keskipiste(f, a, b, n):
    dx = (b - a) / n
    keskikohdat = a + dx * (np.arange(n) + 0.5)
    return np.sum(f(keskikohdat)) * dx

f = lambda x: x**2
print(keskipiste(f, 0, 4, 2), keskipiste(f, 0, 4, 4))  # 20.0 21.0
print(quad(f, 0, 4)[0])                                  # 21.333333333333336
```

Katso myös: [Differentiaaliyhtälöt](MFK%20kaavat/Matematiikka/differentiaaliyhtalot.md)
