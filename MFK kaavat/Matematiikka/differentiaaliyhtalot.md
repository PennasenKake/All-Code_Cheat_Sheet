<!-- tags: mfk-kaavat, matematiikka, differentiaaliyhtalot, sympy -->

# Differentiaaliyhtälöt

> Lähde: omat luentomuistiinpanot (insinööriopinnot, matematiikka 3).

Differentiaaliyhtälö (DY) on yhtälö, jossa on tuntematon funktio `y`, sen derivaattoja sekä muuttujaa `x` sisältäviä lausekkeita. DY kuvaa muutosta: jäähtymistä, latautumista, kasvua, värähtelyä.

**Kertaluku** = korkeimman derivaatan aste

| Yhtälö | Kertaluku |
|---|---|
| `y' - 2y = x` | 1. |
| `y'' - 2y = x` | 2. |
| `y⁽⁴⁾ = sin x` | 4. |
| `y''' - xy'' + y' - y = x` | 3. |

**Yleinen ratkaisu** sisältää vakion `C` (2. kertaluvussa `C₁` ja `C₂`). **Alkuehto**, esim. `y(0) = 2`, kiinnittää vakion → **yksityisratkaisu**.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `y = y(x)` | tuntematon funktio, joka ratkaistaan | – |
| `y', y'', y⁽ⁿ⁾` | y:n 1., 2. ja n:s derivaatta x:n suhteen | – |
| `C, C₁, C₂` | vakioita, jotka kiinnitetään alkuehdoilla | – |
| `f(x), g(x), g(y)` | annettuja funktioita yhtälössä (taulukon tyypeissä) | – |
| `F(x)` | f(x):n integraalifunktio, F(x) = ∫ f(x) dx | – |
| `a, b, c` | vakiokertoimet, eli luvut derivaattojen edessä | – |
| `k` | karakteristisen yhtälön juuri (yrite y = eᵏˣ) | – |
| `y_H` | homogeenisen yhtälön (oikea puoli = 0) yleinen ratkaisu | – |
| `y_T` | täydellisen yhtälön yksittäisratkaisu, joka löydetään yritteellä | – |
| `A, B` | yritteen tuntemattomat kertoimet | – |
| `j (tai i)` | imaginääriyksikkö, j² = −1 | – |
| `α ± βj` | kompleksinen juuri: α on reaaliosa, β imaginaariosa | – |
| `e ≈ 2,71828` | Neperin luku, luonnollisen logaritmin kantaluku | – |

## Ratkaisutavat tyypeittäin

| Tyyppi | Yhtälö | Ratkaisu |
|---|---|---|
| 1. Perustapaus (suoraan integroituva) | `y' = f(x)` | `y = ∫ f(x) dx + C` |
| 2. Separoituva | `y' = f(x) · g(y)` | `∫ 1/g(y) dy = ∫ f(x) dx + C` |
| 3. Lineaarinen 1. kertaluku | `y' + f(x)·y = g(x)` | `y = e^(-F(x)) · ( ∫ g(x)·e^(F(x)) dx + C )`, missä `F(x) = ∫ f(x) dx` |
| 4. Vakiokertoiminen 1. kertaluku | `y' + a·y = g(x)` | `y = y_H + y_T`, missä `y_H = C·e^(-ax)` ja `y_T` on yrite |
| 5. Vakiokertoiminen 2. kertaluku | `y'' + a·y' + b·y = g(x)` | `y = y_H + y_T`, `y_H` karakteristisesta yhtälöstä `k² + ak + b = 0` |

## Separoituva DY askel askeleelta

1. Kirjoita `y'` muotoon `dy/dx`
2. Siirrä kaikki `y`:t vasemmalle ja `x`:t oikealle → `dy / g(y) = f(x) dx`
3. Integroi molemmat puolet, ja lisää `+ C` vain toiselle puolelle
4. Ratkaise `y`, jos se onnistuu
5. Sijoita alkuehto → `C`

**Esimerkki:** `y' = 2xy`, `y(0) = 3`

```
dy/y = 2x dx
ln|y| = x² + C
y = C·e^(x²)          (e^C on uusi vakio C)
y(0) = C = 3   →   y = 3e^(x²)
```

> ⚠️ Jakaessasi `g(y)`:llä tarkista erikseen, onko `g(y) = 0` itsekin ratkaisu (vakioratkaisu).

## 2. kertaluvun vakiokertoiminen DY

Muoto `a·y'' + b·y' + c·y = f(x)`. Ratkaisu on `y = y_H + y_T`.

### 1. Homogeeninen osa `y_H`: karakteristinen yhtälö

Yrite `y = e^(kx)` → `ak² + bk + c = 0`

| Juuret | `y_H(x)` |
|---|---|
| Erisuuret reaaliset `k₁ ≠ k₂` | `C₁e^(k₁x) + C₂e^(k₂x)` |
| Kaksoisjuuri `k` | `C₁e^(kx) + C₂·x·e^(kx)` |
| Kompleksiset `α ± βj` | `e^(αx)·(C₁cos βx + C₂sin βx)` |

### 2. Täydellisen yhtälön yrite `y_T`

| `f(x)` | Yrite `y_T` |
|---|---|
| n-asteinen polynomi | n-asteinen polynomi, esim. `Ax + B` |
| `e^(ax)` | `A·e^(ax)` |
| `sin ax` tai `cos ax` | `A·sin ax + B·cos ax` |

Sijoita yrite yhtälöön ja ratkaise kertoimet vertaamalla puolia.

> ⚠️ Jos yrite on jo osa `y_H`:ta, se ei toimi. Kerro yrite `x`:llä, esim. `A·x·e^(ax)`.

### Esimerkki: `y'' - 2y' + y = 2x - 4`

```
1) k² - 2k + 1 = 0  →  k = 1 (kaksoisjuuri)
   y_H = C₁eˣ + C₂xeˣ

2) Yrite y = Ax + B  →  y' = A, y'' = 0
   0 - 2A + Ax + B = 2x - 4
   x:n kertoimet:  A = 2
   vakiot:         B - 2A = -4  →  B = 0
   y_T = 2x

3) y = C₁eˣ + C₂xeˣ + 2x
```

## Kompleksiluvut lyhyesti

Kompleksijuuria tarvitaan, kun karakteristisen yhtälön diskriminantti on negatiivinen.

- Imaginääriyksikkö: `j² = -1` (tekniikassa `j`, matematiikassa `i`)
- Muoto: `z = a + bj`, reaaliosa `a` ja imaginaariosa `b`
- `√(-16) = 4j`
- Itseisarvo: `|z| = √(a² + b²)`
- Liittoluku: `z̄ = a - bj`

**Esimerkki:** `k² + 2k + 5 = 0` → `k = (-2 ± √(4 - 20))/2 = -1 ± 2j` → `y_H = e^(-x)(C₁cos 2x + C₂sin 2x)`

## Python: ratkaise ja tarkista SymPyllä

```python
import sympy as sp

x = sp.symbols("x")
y = sp.Function("y")

# Separoituva: y' = 2xy, y(0) = 3
dy = sp.dsolve(sp.Eq(y(x).diff(x), 2 * x * y(x)), y(x), ics={y(0): 3})
print(dy)  # Eq(y(x), 3*exp(x**2))

# 2. kertaluku: y'' - 2y' + y = 2x - 4
dy2 = sp.dsolve(y(x).diff(x, 2) - 2 * y(x).diff(x) + y(x) - (2 * x - 4), y(x))
print(dy2)  # Eq(y(x), 2*x + (C1 + C2*x)*exp(x))

# Karakteristisen yhtälön kompleksijuuret
k = sp.symbols("k")
print(sp.solve(k**2 + 2 * k + 5, k))  # [-1 - 2*I, -1 + 2*I]
```

Numeerinen ratkaisu, kun analyyttistä ei löydy tai tarvitaan kuvaaja:

```python
import numpy as np
from scipy.integrate import solve_ivp

# Newtonin jäähtymislaki: T' = -k(T - T_ymp), T(0) = 90 °C
k, T_ymp = 0.1, 20
sol = solve_ivp(lambda t, T: -k * (T - T_ymp), (0, 30), [90], t_eval=[0, 10, 20, 30])
print(np.round(sol.y[0], 1))  # [90.  45.8 29.5 23.5]
```

Katso myös: [Derivaatta ja integraali](MFK%20kaavat/Matematiikka/derivaatta-ja-integraali.md)
