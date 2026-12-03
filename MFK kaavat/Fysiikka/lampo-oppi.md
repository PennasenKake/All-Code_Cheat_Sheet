<!-- tags: mfk-kaavat, fysiikka, lampo, termodynamiikka, ideaalikaasu -->

# Lämpöoppi

> Lähde: omat luentomuistiinpanot (insinööriopinnot, fysiikka).

Lämpöoppi käsittelee lämpötilaa, lämpömäärää ja niiden vaikutusta aineeseen. Insinöörityössä sitä tarvitaan esimerkiksi lämpölaajenemisen huomioimisessa rakenteissa, lämmitystehon mitoituksessa ja kaasusäiliöiden paineen laskemisessa.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `T, t` | lämpötila kelvineinä / celsiusasteina | K, °C |
| `ΔT` | lämpötilan muutos (sama luku K:na ja °C:na) | K |
| `l₀, Δl` | alkuperäinen pituus ja pituuden muutos | m |
| `A, V` | pinta-ala ja tilavuus | m², m³ |
| `α` | pituuden lämpötilakerroin | 1/K |
| `β` | tilavuuden lämpötilakerroin | 1/K |
| `σ` | lämpöjännitys (mekaaninen jännitys) | Pa |
| `E` | kimmokerroin (Youngin moduuli) | Pa |
| `Q` | lämpömäärä | J |
| `c` | ominaislämpökapasiteetti | J/(kg·K) |
| `m` | massa | kg |
| `s, r` | sulamislämpö ja höyrystymislämpö | J/kg |
| `P, η` | teho ja hyötysuhde | W, – |
| `λ, d` | lämmönjohtavuus ja seinämän paksuus | W/(m·K), m |
| `ε, σ_SB` | emissiivisyys (0…1) ja Stefan–Boltzmannin vakio 5,67·10⁻⁸ | –, W/(m²K⁴) |
| `p` | paine | Pa |
| `n` | ainemäärä | mol |
| `R` | yleinen kaasuvakio 8,314 | J/(mol·K) |

## Lämpötila

- **Terminen tasapaino:** kappaleet, jotka ovat lämpökosketuksessa, päätyvät samaan lämpötilaan
- **Kelvin-asteikko:** `T (K) = t (°C) + 273,15`
- Lämpötilan **muutos** on sama kelvineinä ja celsiusasteina: `ΔT = 10 K = 10 °C`
- Absoluuttinen nollapiste on `0 K = −273,15 °C`

> Kaasulaeissa lämpötila on **aina kelvineinä**.

## Lämpölaajeneminen

Kun kappaletta lämmitetään, molekyylit värähtelevät enemmän ja niiden välimatka kasvaa. Tällöin pituus, pinta-ala ja tilavuus kasvavat.

| Muutos | Kaava | Kerroin |
|---|---|---|
| Pituus | `Δl = α·l₀·ΔT`, eli `l = l₀(1 + αΔT)` | `α` = pituuden lämpötilakerroin, yksikkö 1/K |
| Pinta-ala | `ΔA ≈ 2α·A₀·ΔT` | `2α` |
| Tilavuus | `ΔV = β·V₀·ΔT` | `β ≈ 3α` kiinteille aineille |

`l₀` on alkuperäinen pituus, `ΔT` lämpötilan muutos, ja `α` on aineelle ominainen vakio, joka katsotaan taulukosta (teräs ≈ 12·10⁻⁶ 1/K, alumiini ≈ 23·10⁻⁶ 1/K).

> **Huom!** Levyssä oleva reikä **suurenee** samassa suhteessa kuin levy.

### Lämpöjännitys

Kun kappale ei pääse laajenemaan (esim. kiskot tai putket on kiinnitetty päistään), siihen syntyy jännitys:

`σ = E·α·ΔT`, missä `E` on materiaalin kimmokerroin (teräs ≈ 210 GPa)

**Esimerkki:** teräskisko lämpenee 30 °C, eikä se pääse laajenemaan:
`σ = 210·10⁹ Pa · 12·10⁻⁶ 1/K · 30 K ≈ 76 MPa`

## Lämpömäärä

| Tilanne | Kaava |
|---|---|
| Lämpötilan muutos | `Q = c·m·ΔT`, missä `c` on ominaislämpökapasiteetti (J/(kg·K)) |
| Sulaminen / jähmettyminen | `Q = s·m`, missä `s` on sulamislämpö |
| Höyrystyminen / tiivistyminen | `Q = r·m`, missä `r` on höyrystymislämpö |
| Lämpöteho | `P = Q / t` |
| Hyötysuhde | `P_hyöty = η · P_otto` |

| Aine | c (J/(kg·K)) |
|---|---|
| vesi | 4190 |
| jää | 2100 |
| teräs | 473 |
| alumiini | 900 |

Veden sulamislämpö `s = 333 kJ/kg` ja höyrystymislämpö `r = 2260 kJ/kg`.

**Kalorimetria:** eristetyssä systeemissä **luovutettu lämpö = vastaanotettu lämpö**.

**Esimerkki:** 1 kg teräskattilaan laitetaan 2 litraa vettä, ja molempien lämpötila on 20 °C. Niitä lämmitetään 5 minuuttia 2,0 kW:n levyllä, jonka hyötysuhde on 60 %. Mikä on loppulämpötila?

```
P = 0,60 · 2000 W = 1200 W
Q = P·t = 1200 W · 300 s = 360 000 J

Q = (c_teräs·m_teräs + c_vesi·m_vesi) · ΔT
ΔT = 360 000 / (473·1 + 4190·2) = 360 000 / 8853 ≈ 40,7 K
T₂ ≈ 20 °C + 40,7 °C ≈ 61 °C
```

## Lämmön siirtyminen

- **Johtuminen:** `P = λ·A·ΔT / d`, missä `λ` on lämmönjohtavuus ja `d` seinän paksuus
- **Konvektio:** lämpö siirtyy virtaavan aineen mukana
- **Säteily:** `P = ε·σ_SB·A·T⁴`, missä `ε` on pinnan emissiivisyys (0…1) ja `σ_SB = 5,67·10⁻⁸ W/(m²K⁴)`

## Ideaalikaasu

Ideaalikaasun hiukkaset ovat pistemäisiä. Niiden välillä ei ole vuorovaikutuksia, ja ne törmäilevät täysin kimmoisasti, joten energia säilyy. Tavalliset kaasut käyttäytyvät ideaalikaasun tavoin, kun lämpötila on riittävän kaukana tiivistymispisteestä.

**Yleinen tilanyhtälö:** `pV = nRT`

| Symboli | Suure | Yksikkö |
|---|---|---|
| p | paine | Pa |
| V | tilavuus | m³ |
| n | ainemäärä | mol |
| R | kaasuvakio 8,314 | J/(mol·K) |
| T | lämpötila | **K** |

Kun ainemäärä pysyy vakiona: `p₁V₁ / T₁ = p₂V₂ / T₂`

| Erikoistapaus | Vakio | Laki |
|---|---|---|
| Boylen laki (isoterminen) | T | `p₁V₁ = p₂V₂` |
| Charlesin laki (isobaarinen) | p | `V₁/T₁ = V₂/T₂` |
| Gay-Lussacin laki (isokoorinen) | V | `p₁/T₁ = p₂/T₂` |

**Esimerkki:** suljetun kaasupullon paine on 20 °C:ssa 200 kPa. Mikä on paine 60 °C:ssa?
`p₂ = p₁ · T₂/T₁ = 200 kPa · 333,15 / 293,15 ≈ 227 kPa`

## Python

```python
# Kattila + vesi: loppulämpötila
c_teras, c_vesi = 473, 4190
Q = 0.60 * 2000 * 5 * 60
dT = Q / (c_teras * 1 + c_vesi * 2)
print(round(dT, 1), round(20 + dT, 1))   # 40.7 60.7

# Lämpölaajeneminen: 12 m teräspalkki, −20 °C → +30 °C
alfa_teras = 12e-6
print(round(alfa_teras * 12 * 50 * 1000, 1), "mm")   # 7.2 mm

# Lämpöjännitys
print(round(210e9 * 12e-6 * 30 / 1e6), "MPa")        # 76 MPa
```

```python
R = 8.314

def kelvin(c):
    return c + 273.15

# Kaasupullo: paine lämpötilan funktiona (V ja n vakio)
p1, T1, T2 = 200e3, kelvin(20), kelvin(60)
print(round(p1 * T2 / T1 / 1e3), "kPa")   # 227 kPa

# Ainemäärä: 50 l pullo, 200 kPa, 20 °C
n = p1 * 0.050 / (R * T1)
print(round(n, 2), "mol")                 # 4.1 mol
```

Katso myös: [Voimat, työ ja energia](MFK%20kaavat/Fysiikka/voimat-ja-energia.md) · [Fysiikan kaavat](MFK%20kaavat/Fysiikka/kaavat.md)
