<!-- tags: mfk-kaavat, fysiikka, dynamiikka, newton, kitka, energia -->

# Voimat, työ ja energia

> Lähde: omat luentomuistiinpanot (insinööriopinnot, fysiikka).

Dynamiikka selittää, **miksi** kappale liikkuu: voimat muuttavat liiketilaa. Energiaperiaatteella monet tehtävät ratkeavat ilman, että voimia tarvitsee tarkastella hetki hetkeltä.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `F, ΣF` | voima ja voimien (vektori)summa eli kokonaisvoima | N |
| `m` | massa | kg |
| `a` | kiihtyvyys | m/s² |
| `g` | putoamiskiihtyvyys 9,81 | m/s² |
| `G` | paino (painovoima) | N |
| `N` | tukivoima (normaalivoima), kohtisuorassa pintaa vastaan | N |
| `μ, μ₀` | liukukitkakerroin ja lepokitkakerroin | – |
| `k` | jousivakio | N/m |
| `x` | jousen venymä tai puristuma | m |
| `γ` | gravitaatiovakio 6,674·10⁻¹¹ | N·m²/kg² |
| `r` | kappaleiden keskipisteiden etäisyys | m |
| `α` | kaltevuuskulma tai voiman ja siirtymän välinen kulma | ° |
| `W` | työ | J |
| `s, h` | siirtymä ja korkeus | m |
| `E_k, E_p` | liike- ja potentiaalienergia | J |
| `P` | teho | W |
| `η` | hyötysuhde ("eeta") | – (%) |
| `p, I` | liikemäärä ja impulssi | kg·m/s = N·s |

## Newtonin lait

| Laki | Sisältö | Kaava |
|---|---|---|
| **I** Jatkavuuden laki | Kappale pysyy levossa tai tasaisessa liikkeessä, jos siihen vaikuttavien voimien summa on nolla | `ΣF̄ = 0 ⟺ v̄ = vakio` |
| **II** Dynamiikan peruslaki | Kokonaisvoima aiheuttaa kiihtyvyyden | `ΣF̄ = m·ā` |
| **III** Voima ja vastavoima | Kappaleet vaikuttavat toisiinsa yhtä suurilla ja vastakkaissuuntaisilla voimilla | `F̄₁₂ = −F̄₂₁` |

Voiman yksikkö: `1 N = 1 kg·m/s²`

## Tavallisimmat voimat

| Voima | Kaava | Suunta |
|---|---|---|
| Paino `G` | `G = m·g` | alas |
| Tukivoima `N` | tasapainosta | kohtisuoraan pintaa vastaan |
| Liukukitka `F_μ` | `F_μ = μ·N` | liikettä vastaan |
| Lepokitka | `F ≤ μ₀·N` | estää liikkeelle lähdön |
| Jousivoima | `F = −k·x` | kohti tasapainoasemaa |
| Gravitaatio | `F = γ·m₁·m₂ / r²` | kappaleiden välinen vetovoima |

`γ = 6,674·10⁻¹¹ N·m²/kg²`. Maan pinnalla `g = γM/R² ≈ 9,81 m/s²`.

## Voimatehtävän ratkaisu askel askeleelta

1. Piirrä **vapaakappalekuva** ja merkitse kaikki kappaleeseen vaikuttavat voimat
2. Valitse koordinaatisto. Kaltevalla tasolla x-akseli kannattaa asettaa tason suuntaiseksi.
3. Jaa voimat komponentteihin
4. Kirjoita Newtonin II laki erikseen x- ja y-suuntaan: `ΣFₓ = m·aₓ` ja `ΣFᵧ = m·aᵧ`
5. Ratkaise yhtälöpari

### Kalteva taso

Kun tason kaltevuuskulma on `α`, paino jakautuu komponentteihin:

```
Gₓ = m·g·sin α      (tason suuntaan, alaspäin)
Gᵧ = m·g·cos α      (tasoa vastaan)
N  = m·g·cos α      (jos muita kohtisuoria voimia ei ole)
```

**Esimerkki:** 83 kg kirvesmies seisoo katolla, jonka kaltevuus on 35°. Kuinka suuri katon suuntainen voima estää liukumisen?
Voima on lepokitka. Kun kirvesmies on levossa, `a = 0`:

```
F − m·g·sin α = 0
F = 83 kg · 9,81 m/s² · sin 35° ≈ 467 N
```

**Kitkakerroin kaltevalta tasolta:** kappale liukuu tasaisella nopeudella → `μ = tan α`

## Työ, energia ja teho

| Suure | Kaava | Yksikkö |
|---|---|---|
| Voiman tekemä työ | `W = F·s·cos α`, missä α on voiman ja siirtymän välinen kulma | J = N·m |
| Liike-energia | `E_k = ½·m·v²` | J |
| Potentiaalienergia | `E_p = m·g·h` | J |
| Jousen energia | `E = ½·k·x²` | J |
| Teho | `P = W / t = F·v` | W = J/s |
| Hyötysuhde | `η = P_anto / P_otto = E_hyöty / E_kokonais` | – (%) |

**Työperiaate:** kokonaistyö = liike-energian muutos, `W_kok = ΔE_k`

**Mekaanisen energian säilyminen:** kun kitkaa ja ilmanvastusta ei ole,
`E_k1 + E_p1 = E_k2 + E_p2`

**Esimerkki:** 900 kg hissi nousee 10 m vakionopeudella. Paljonko työtä kone tekee, kun kitkaa ei huomioida?
Vakionopeudella `a = 0`, joten `F = m·g`:

```
W = F·s = 900 kg · 9,81 m/s² · 10 m ≈ 88 kJ
```

Alaspäin vakionopeudella kone tekee työn `−88 kJ`, koska voima on ylöspäin ja liike alaspäin (`cos 180° = −1`).

**Esimerkki:** pudotus 5 m korkeudelta, kun ilmanvastusta ei ole:
`m·g·h = ½·m·v² → v = √(2gh) = √(2 · 9,81 · 5) ≈ 9,9 m/s`

## Liikemäärä

- Liikemäärä `p = m·v`
- Impulssi `I = F·Δt = Δp`
- Liikemäärä säilyy törmäyksissä, kun ulkoisia voimia ei ole: `m₁v₁ + m₂v₂ = m₁v₁' + m₂v₂'`

## Python

```python
import math

g = 9.81

# Kalteva taso: kirvesmies 83 kg, 35°
m, alfa = 83, math.radians(35)
print(round(m * g * math.sin(alfa)))     # 467 N

# Hissin työ
print(round(900 * g * 10 / 1000, 1))     # 88.3 kJ

# Energian säilyminen: pudotusnopeus 5 m:stä
print(round(math.sqrt(2 * g * 5), 1))    # 9.9 m/s

# Gravitaatio: Maan pinnan g
GAMMA, M_maa, R_maa = 6.674e-11, 5.972e24, 6.371e6
print(round(GAMMA * M_maa / R_maa**2, 2))  # 9.82
```

Voimatasapaino yhtälöparina (SymPy):

```python
import sympy as sp

# Laatikko vedetään vaakatasossa 30° kulmassa voimalla F, μ = 0.3, m = 20 kg, tasainen nopeus
F, N = sp.symbols("F N", positive=True)
m, g, mu, a = 20, 9.81, 0.3, sp.rad(30)
ratkaisu = sp.solve([
    sp.Eq(F * sp.cos(a) - mu * N, 0),          # x: vetovoima = kitka
    sp.Eq(N + F * sp.sin(a) - m * g, 0),        # y: tukivoima + nosto = paino
], [F, N])
print({k: round(float(v), 1) for k, v in ratkaisu.items()})   # {F: 57.9, N: 167.2}
```

Katso myös: [Vektorit ja liike](MFK%20kaavat/Fysiikka/vektorit-ja-liike.md) · [Lämpöoppi](MFK%20kaavat/Fysiikka/lampo-oppi.md)
