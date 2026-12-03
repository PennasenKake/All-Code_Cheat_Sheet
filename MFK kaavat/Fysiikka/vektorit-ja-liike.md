<!-- tags: mfk-kaavat, fysiikka, vektorit, kinematiikka, heittoliike -->

# Vektorit ja liike

> Lähde: omat luentomuistiinpanot (insinööriopinnot, fysiikka).

Kinematiikka kuvaa liikettä: paikkaa, nopeutta ja kiihtyvyyttä. Koska nopeudella ja kiihtyvyydellä on suunta, ne ovat vektoreita. Vinossa heittoliikkeessä vektori jaetaan x- ja y-komponentteihin, ja kumpaakin suuntaa käsitellään erikseen.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `ā, b̄, F̄` | vektori (viiva tai nuoli kirjaimen päällä) | – |
| `\|ā\|` | vektorin pituus eli itseisarvo | kuten suure |
| `ī, j̄` | x- ja y-akselin suuntaiset yksikkövektorit (pituus 1) | – |
| `aₓ, aᵧ` | vektorin x- ja y-komponentti | kuten suure |
| `θ` | kahden vektorin välinen kulma | ° tai rad |
| `s, x, y` | siirtymä / paikka | m |
| `t` | aika | s |
| `v, v₀` | nopeus ja alkunopeus | m/s |
| `a` | kiihtyvyys | m/s² |
| `g` | putoamiskiihtyvyys 9,81 | m/s² |
| `α` | heittokulma vaakatasosta | ° |
| `h` | korkeus (lakikorkeus) | m |
| `Δ` | muutos: Δv = v_loppu − v_alku | – |

## Skalaari vs. vektori

| | Skalaari | Vektori |
|---|---|---|
| Kuvaus | pelkkä suuruus (lukuarvo + yksikkö) | suuruus **ja** suunta |
| Esimerkit | aika, pituus, massa, energia | siirtymä, nopeus, voima, kiihtyvyys |
| Merkintä | `m`, `t` | `ā`, `F̄`, `AB` (nuoli päällä) |

**Käsitteet**
- **Pituus** eli itseisarvo: `|ā|`
- **Vastavektori** `−ā`: yhtä pitkä, vastakkainen suunta
- **Nollavektori** `0̄`: pituus 0
- **Yksikkövektori**: pituus 1, merkitään `ā⁰ = ā / |ā|`
- **Yhdensuuntaiset** vektorit ovat joko samansuuntaisia tai vastakkaissuuntaisia
- Vektorin saa siirtää paikasta toiseen, kunhan suunta ja pituus säilyvät

## Laskutoimitukset

**Summa** (kärki → häntä): `ā + b̄` alkaa ā:n alusta ja päättyy b̄:n kärkeen.
**Erotus:** `ā − b̄ = ā + (−b̄)`

**Komponenttimuodossa** `ā = aₓī + aᵧj̄`:

| Laskutoimitus | Kaava |
|---|---|
| Summa | `ā + b̄ = (aₓ + bₓ)ī + (aᵧ + bᵧ)j̄` |
| Pituus | `\|ā\| = √(aₓ² + aᵧ²)` |
| Suuntakulma x-akselista | `tan α = aᵧ / aₓ` (tarkista neljännes!) |
| Pistetulo | `ā · b̄ = aₓbₓ + aᵧbᵧ = \|ā\|\|b̄\|cos θ` |

## Vektorin jakaminen komponentteihin

Vektori, jonka pituus on `v` ja kulma vaakatasoon `α`:

```
vₓ = v · cos α
vᵧ = v · sin α
```

## Suoraviivainen liike

| Liike | Kaavat |
|---|---|
| **Tasainen** (`a = 0`) | `s = v · t` |
| **Tasaisesti kiihtyvä** | `v = v₀ + a·t` |
|  | `s = v₀·t + ½·a·t²` |
|  | `v² = v₀² + 2·a·s` |
|  | `s = ½(v₀ + v)·t` (keskinopeus × aika) |

- Kiihtyvyys `a = Δv / Δt`, yksikkö m/s²
- (t, v)-kuvaajassa **kulmakerroin = kiihtyvyys** ja **pinta-ala = matka**

## Pystysuora heittoliike ja vapaa pudotus

Valitse positiivinen suunta (yleensä ylös), jolloin `a = −g`, missä `g = 9,81 m/s²`.

```
v = v₀ − g·t
y = y₀ + v₀·t − ½·g·t²
Lakikorkeus:          v = 0  →  t = v₀/g,  h = v₀² / (2g)
Vapaa pudotus h:sta:  t = √(2h/g),  v = √(2gh)
```

## Vino heittoliike

Oletukset: ilmanvastusta ei huomioida, alkunopeus on `v₀` ja lähtökulma `α` vaakatasoon nähden.

**Jaa komponentteihin ja käsittele suunnat erikseen:**

| | x (vaaka) | y (pysty) |
|---|---|---|
| Alkunopeus | `v₀ₓ = v₀·cos α` | `v₀ᵧ = v₀·sin α` |
| Kiihtyvyys | `aₓ = 0` (tasainen liike) | `aᵧ = −g` |
| Nopeus | `vₓ = v₀ₓ` (vakio) | `vᵧ = v₀ᵧ − g·t` |
| Paikka | `x = v₀ₓ·t` | `y = v₀ᵧ·t − ½·g·t²` |

- Lentorata on **paraabeli**, symmetrinen lakipisteen kautta kulkevan pystysuoran suhteen
- Lakipisteessä `vᵧ = 0` ja nopeus on `vₓ`

**Kun heitto lähtee ja päättyy samalle korkeudelle:**

```
Lentoaika:     t = 2·v₀·sin α / g
Kantama:       x = v₀²·sin 2α / g        (maksimi kun α = 45°)
Lakikorkeus:   h = (v₀·sin α)² / (2g)
```

**Esimerkki:** `v₀ = 20 m/s`, `α = 30°`

```
v₀ₓ = 20·cos 30° = 17,3 m/s,   v₀ᵧ = 20·sin 30° = 10 m/s
t = 2·10 / 9,81 ≈ 2,04 s
x = 17,3 · 2,04 ≈ 35,3 m
h = 10² / (2·9,81) ≈ 5,1 m
```

## Python

```python
import numpy as np

# Vektorin pituus ja suuntakulma (arctan2 hoitaa neljänneksen oikein)
a = np.array([-3.0, 4.0])
print(np.linalg.norm(a), round(np.degrees(np.arctan2(a[1], a[0])), 1))  # 5.0 126.9

# Pistetulo ja vektorien välinen kulma
b = np.array([4.0, 3.0])
cos_t = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
print(a @ b, round(np.degrees(np.arccos(cos_t)), 1))   # 0.0 90.0 → kohtisuorassa
```

```python
import numpy as np

def vino_heitto(v0, kulma_aste, g=9.81):
    a = np.radians(kulma_aste)
    vx, vy = v0 * np.cos(a), v0 * np.sin(a)
    t = 2 * vy / g
    return {"lentoaika_s": t, "kantama_m": vx * t, "lakikorkeus_m": vy**2 / (2 * g)}

for k, v in vino_heitto(20, 30).items():
    print(k, round(v, 2))
# lentoaika_s 2.04
# kantama_m 35.31
# lakikorkeus_m 5.1

# Mikä kulma antaa pisimmän kantaman?
kulmat = np.arange(1, 90)
kantamat = [vino_heitto(20, k)["kantama_m"] for k in kulmat]
print(kulmat[np.argmax(kantamat)])   # 45
```

Katso myös: [Voimat, työ ja energia](MFK%20kaavat/Fysiikka/voimat-ja-energia.md)
