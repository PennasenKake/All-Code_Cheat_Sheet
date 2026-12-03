<!-- tags: mfk-kaavat, matematiikka, todennakoisyys, jakaumat, scipy -->

# Satunnaismuuttujat ja jakaumat

> Lähde: omat luentomuistiinpanot ja kertausmateriaali (insinööriopinnot, matematiikka 3).

Satunnaismuuttuja `X` liittää satunnaisilmiön jokaiseen tulokseen luvun, esimerkiksi "viallisten määrä otoksessa". Jakauma kertoo, millä todennäköisyydellä `X` saa kunkin arvon.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `X` | satunnaismuuttuja (iso kirjain) | – |
| `x, k` | satunnaismuuttujan yksittäinen arvo (pieni kirjain) | – |
| `p(x) = P(X = x)` | todennäköisyysfunktio (diskreetti) | – |
| `f(x)` | tiheysfunktio (jatkuva) | – |
| `F(x) = P(X ≤ x)` | kertymäfunktio | – |
| `E(X), μ` | odotusarvo | kuten X |
| `Var(X), D²(X), σ²` | varianssi | X:n yksikkö² |
| `D(X), σ` | keskihajonta | kuten X |
| `X ∼ Bin(n, p)` | "X noudattaa binomijakaumaa parametrein n ja p" | – |
| `n` | toistojen tai poimintojen lukumäärä | kpl |
| `p` | onnistumisen todennäköisyys yhdessä kokeessa | – |
| `N, K` | hypergeometrinen: alkioita yhteensä ja niistä "erikoisia" (esim. viallisia) | kpl |
| `λ` | Poisson: tapahtumien keskimääräinen lukumäärä tarkasteluvälillä | kpl/väli |
| `N(μ, σ)` | normaalijakauma odotusarvolla μ ja keskihajonnalla σ (osa lähteistä merkitsee N(μ, σ²)) | – |
| `z` | standardoitu arvo: montako keskihajontaa x on odotusarvosta | – |
| `Φ(z)` | standardinormaalijakauman N(0, 1) kertymäfunktio, katsotaan taulukosta | – |

## Diskreetti vs. jatkuva

| | Diskreetti | Jatkuva |
|---|---|---|
| Arvot | erillisiä (0, 1, 2, …) | mikä tahansa luku väliltä |
| Esimerkki | viallisten määrä, puhelut tunnissa | pituus, odotusaika |
| Todennäköisyys | `p(x) = P(X = x)` (todennäköisyysfunktio) | pinta-ala tiheysfunktion `f(x)` alla |
| `P(X = a)` | voi olla > 0 | aina 0 |

**Kertymäfunktio:** `F(x) = P(X ≤ x)` on kasvava, alkaa nollasta ja päättyy ykköseen.
Esimerkki: `F(1) = P(X = 0) + P(X = 1)`

## Tunnusluvut (diskreetti)

| Tunnusluku | Kaava | Merkitys |
|---|---|---|
| Odotusarvo `E(X)`, `μ` | `Σ xᵢ · pᵢ` | keskimääräinen arvo pitkässä toistossa |
| Varianssi `Var(X)`, `D²(X)`, `σ²` | `E(X²) − (E(X))²`, missä `E(X²) = Σ xᵢ² · pᵢ` | hajonta neliöinä |
| Keskihajonta `D(X)`, `σ` | `√Var(X)` | hajonta samassa yksikössä kuin X |

## Jakaumat pikavertailuna

| Jakauma | Milloin käytetään | `P(X = k)` | `E(X)` | `Var(X)` |
|---|---|---|---|---|
| **Bernoulli** `Ber(p)` | yksi koe, onnistuu tai ei | `p` tai `1 − p` | `p` | `p(1 − p)` |
| **Binomi** `Bin(n, p)` | n itsenäistä toistoa, palauttaen | `C(n,k) · pᵏ · (1 − p)ⁿ⁻ᵏ` | `np` | `np(1 − p)` |
| **Hypergeometrinen** | otos ilman palautusta: N alkiota, joista K "erikoisia", poimitaan n | `C(K,k) · C(N−K, n−k) / C(N,n)` | `n·K/N` | – |
| **Poisson** `Poi(λ)` | tapahtumien määrä aikavälillä tai alueella | `λᵏ · e^(−λ) / k!` | `λ` | `λ` |
| **Normaali** `N(μ, σ)` | jatkuvat mittaukset, summat | – (tiheysfunktio) | `μ` | `σ²` |

> **Poisson ≈ binomi**, kun n on suuri ja p pieni: `Bin(n, p) ≈ Poi(np)`.

### Binomijakauma: esimerkki

Laitteessa on 5 itsenäistä komponenttia, ja kukin vioittuu vuoden aikana todennäköisyydellä 0,15. Millä todennäköisyydellä vioittuu **tasan 2**?

```
P(X = 2) = C(5,2) · 0,15² · 0,85³ = 10 · 0,0225 · 0,6141 ≈ 0,138
```

### Poisson-jakauma: esimerkki

Tieosuudella sattuu keskimäärin 1,8 kolaria kuukaudessa. Millä todennäköisyydellä seuraavana kuukautena sattuu **tasan 3**?

```
P(X = 3) = 1,8³ · e^(−1,8) / 3! ≈ 5,832 · 0,1653 / 6 ≈ 0,161
```

Parametri `λ` skaalautuu välin pituuden mukaan: 1,8 kuukaudessa tarkoittaa 3,6:ta kahdessa kuukaudessa.

### Hypergeometrinen: esimerkki

Laatikossa on 20 lamppua, joista 5 on viallisia. Poimitaan 3 ilman palautusta. Millä todennäköisyydellä saadaan **vähintään yksi** viallinen?

```
P(X ≥ 1) = 1 − P(X = 0) = 1 − C(15,3)/C(20,3) = 1 − 455/1140 ≈ 0,601
```

Arvojoukko on `{0, 1, 2, 3}`. Viallisia ei voi saada enempää kuin poimitaan, vaikka laatikossa niitä on 5.

## Normaalijakauma

Kellokäyrä, joka on symmetrinen odotusarvon `μ` suhteen.

- `μ ± 1σ` sisältää noin 68 % arvoista
- `μ ± 2σ` sisältää noin 95 %
- `μ ± 3σ` sisältää noin 99,7 %

**Standardointi** (muunnoskaava) `N(μ, σ)` → `N(0, 1)`:

`z = (x − μ) / σ`,  `P(X ≤ x) = Φ(z)`

| Kysytään | Lasketaan |
|---|---|
| `P(X ≤ a)` | `Φ(z_a)` |
| `P(X > a)` | `1 − Φ(z_a)` |
| `P(a < X < b)` | `Φ(z_b) − Φ(z_a)` |
| negatiivinen z | `Φ(−z) = 1 − Φ(z)` |

**Esimerkki:** pullojen täyttömäärä on `N(500 ml, 4 ml)`. Mikä osuus pulloista sisältää alle 494 ml?

```
z = (494 − 500) / 4 = −1,5
P = Φ(−1,5) = 1 − Φ(1,5) = 1 − 0,9332 = 0,0668  →  noin 6,7 %
```

## Python: scipy.stats

```python
from scipy import stats

# Binomi: n=5, p=0.15, P(X=2)
print(round(stats.binom.pmf(2, n=5, p=0.15), 3))        # 0.138

# Poisson: λ=1.8, P(X=3) ja P(X≤1)
print(round(stats.poisson.pmf(3, mu=1.8), 3))           # 0.161
print(round(stats.poisson.cdf(1, mu=1.8), 3))           # 0.463

# Hypergeometrinen: N=20, K=5 viallista, n=3 poimintaa, P(X≥1)
print(round(1 - stats.hypergeom.pmf(0, M=20, n=5, N=3), 3))   # 0.601

# Normaali: N(500, 4), P(X < 494)
print(round(stats.norm.cdf(494, loc=500, scale=4), 4))  # 0.0668

# Odotusarvo ja varianssi jakaumalta
X = stats.binom(n=5, p=0.15)
print(X.mean(), round(X.var(), 4))                      # 0.75 0.6375
```

Oma jakauma taulukosta:

```python
import numpy as np

x = np.array([0, 1, 2, 3])
p = np.array([0.4, 0.3, 0.2, 0.1])

E = np.sum(x * p)
Var = np.sum(x**2 * p) - E**2
print(E, round(Var, 2), round(np.sqrt(Var), 3))   # 1.0 1.0 1.0
print(np.cumsum(p))                                # kertymäfunktio F(x): [0.4 0.7 0.9 1. ]
```

Katso myös: [Todennäköisyys ja kombinatoriikka](MFK%20kaavat/Matematiikka/todennakoisyys-ja-kombinatoriikka.md) · [Tilastomatematiikka ja regressio](MFK%20kaavat/Matematiikka/tilastomatematiikka.md)
