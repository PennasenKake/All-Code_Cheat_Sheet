<!-- tags: mfk-kaavat, matematiikka, todennakoisyys, kombinatoriikka, joukko-oppi -->

# Todennäköisyys ja kombinatoriikka

> Lähde: omat luentomuistiinpanot ja kertausmateriaali (insinööriopinnot, matematiikka 3).

Kombinatoriikalla lasketaan, **montako vaihtoehtoa** on. Todennäköisyys kertoo, kuinka suuri osa näistä vaihtoehdoista on **suotuisia**. Ehdollinen todennäköisyys päivittää arviota, kun saadaan lisätietoa.

## Merkinnät

| Symboli | Merkitys | Yksikkö |
|---|---|---|
| `Ω, E` | perusjoukko: kaikki mahdolliset lopputulokset | – |
| `A, B` | tapahtumia, eli perusjoukon osajoukkoja | – |
| `n(A)` | joukon A alkioiden (suotuisten tapausten) lukumäärä | kpl |
| `P(A)` | tapahtuman A todennäköisyys, 0 … 1 | – |
| `Aᶜ, Ā` | A:n komplementti eli vastatapahtuma: "A ei tapahdu" | – |
| `P(B \| A)` | B:n todennäköisyys, kun A on tapahtunut ("B ehdolla A") | – |
| `n` | alkioiden kokonaismäärä, josta valitaan | kpl |
| `k` | valittavien alkioiden määrä | kpl |
| `n!` | n-kertoma: n · (n−1) · … · 1, ja 0! = 1 | – |
| `C(n, k), (n yli k)` | kombinaatioiden määrä eli binomikerroin | – |
| `A₁, …, Aₙ` | ositus: toisensa poissulkevat tapahtumat, jotka kattavat koko Ω:n | – |

## Joukko-opin merkinnät

| Merkintä | Nimi | Merkitys | Esimerkki (A = {2,4,6}, B = {4,5,6}) |
|---|---|---|---|
| `∈`, `∉` | kuuluu, ei kuulu | alkio on joukossa | `2 ∈ A`, `3 ∉ A` |
| `A ∩ B` | leikkaus | **JA**: molemmissa | `{4, 6}` |
| `A ∪ B` | yhdiste | **TAI**: ainakin toisessa | `{2, 4, 5, 6}` |
| `A \ B` | erotus | A:sta poistetaan B:n alkiot | `{2}` |
| `Aᶜ`, `Ā` | komplementti | kaikki paitsi A | `{1, 3, 5}`, kun perusjoukko on nopan silmäluvut |
| `Ω`, `E` | perusjoukko | kaikki mahdolliset tulokset | `{1, …, 6}` |
| `∅` | tyhjä joukko | mahdoton tapahtuma | `A ∩ Aᶜ = ∅` |

**Yhteenlaskuperiaate joukoille:** `n(A ∪ B) = n(A) + n(B) − n(A ∩ B)`

## Kombinatoriikka

| Tilanne | Järjestys merkitsee? | Kaava | Esimerkki |
|---|---|---|---|
| **Kertolaskuperiaate** | – | `n₁ · n₂ · … · nₖ` | 4-numeroinen PIN: `10⁴ = 10 000` |
| **Permutaatio**, kaikki n alkiota järjestykseen | kyllä | `n!` | 5 kirjaa hyllyyn: `5! = 120` |
| **Variaatio**, k alkiota n:stä | kyllä | `n! / (n − k)!` | mitalit 8 juoksijalle: `8·7·6 = 336` |
| **Kombinaatio**, k alkiota n:stä | ei | `C(n, k) = n! / (k!(n − k)!)` | 2 oppilasta viidestä: `C(5,2) = 10` |

Muista:
- `0! = 1`
- `C(n, 0) = C(n, n) = 1`
- `C(n, k) = C(n, n − k)`

> **Kumpi kaava?** Kysy: "Onko ABC eri tulos kuin CBA?" Kyllä → variaatio, ei → kombinaatio.

## Klassinen todennäköisyys

`P(A) = suotuisat / kaikki = n(A) / n(Ω)`. Toimii, kun kaikki alkeistapaukset ovat **yhtä todennäköisiä**.

- `0 ≤ P(A) ≤ 1`
- **Komplementti:** `P(Aᶜ) = 1 − P(A)`
- **Yhteenlasku:** `P(A ∪ B) = P(A) + P(B) − P(A ∩ B)`, ja erillisille tapahtumille `P(A) + P(B)`
- **Kertolasku** riippumattomille: `P(A ∩ B) = P(A) · P(B)`

**Muut todennäköisyyden tyypit**
- **Tilastollinen:** `P(A) ≈ suotuisten esiintymiskertojen määrä / toistokertojen määrä`, kun kokeita toistetaan paljon
- **Geometrinen:** `P(A) = suotuisan alueen mitta / koko alueen mitta` (pituus, ala, tilavuus)

### Yleisimmät sudenkuopat

| Virhe | Oikein |
|---|---|
| 5 punaista ja 7 sinistä palloa: `P(punainen) = 5/7` | Nimittäjään **kaikki**: `5/12` |
| Kahden nopan summa 11: `1/36` | Tavat ovat (5,6) ja (6,5) → `2/36 = 1/18` |
| "Vähintään yksi kuutonen kolmella heitolla": lasketaan tapaukset erikseen | Komplementti: `1 − (5/6)³ ≈ 0,421` |
| Ryhmävalinta: kerrotaan todennäköisyyksiä | Kombinaatioilla: `C(naiset,k₁)·C(miehet,k₂) / C(kaikki, k₁+k₂)` |

**Esimerkki: moniosainen poiminta.** Ryhmässä on 6 naista ja 4 miestä. Valitaan 3 henkilön toimikunta. Millä todennäköisyydellä siinä on 2 naista ja 1 mies?

`P = C(6,2) · C(4,1) / C(10,3) = 15 · 4 / 120 = 0,5`

## Ehdollinen todennäköisyys

Tapahtuman B todennäköisyys, kun tiedetään A:n tapahtuneen:

`P(B | A) = P(A ∩ B) / P(A)`

Seuraus (**kertolaskusääntö**): `P(A ∩ B) = P(A) · P(B | A)`

A ja B ovat **riippumattomia**, jos `P(B | A) = P(B)`.

**Esimerkki taulukosta:** laske `P(B | A)`

|  | A | Aᶜ | Yht. |
|---|---|---|---|
| **B** | 200 | 160 | 360 |
| **Bᶜ** | 130 | 60 | 190 |
| **Yht.** | 330 | 220 | 550 |

`P(B | A) = P(A ∩ B) / P(A) = (200/550) / (330/550) = 200/330 = 20/33`

Taulukosta voi lukea vastauksen suoraan: rajataan perusjoukko sarakkeeseen A (330) ja katsotaan, montako niistä on myös B:ssä (200).

## Kokonaistodennäköisyys ja Bayesin kaava

Kun perusjoukko on jaettu osiin `A₁, …, Aₙ` (**ositus**):

- **Kokonaistodennäköisyys:** `P(B) = Σ P(Aᵢ) · P(B | Aᵢ)`
- **Bayesin kaava:** `P(Aₖ | B) = P(Aₖ) · P(B | Aₖ) / P(B)`

**Esimerkki:** tehtaan koneet A₁ (60 % tuotannosta, 2 % viallisia) ja A₂ (40 %, 5 % viallisia). Löydetään viallinen. Millä todennäköisyydellä se on koneelta A₂?

```
P(V)      = 0,6·0,02 + 0,4·0,05 = 0,032
P(A₂ | V) = 0,4·0,05 / 0,032   = 0,625
```

## Python

```python
from math import comb, perm, factorial
from fractions import Fraction

print(factorial(5), perm(8, 3), comb(5, 2))   # 120 336 10

# Moniosainen poiminta: 2 naista (6:sta) + 1 mies (4:stä), valitaan 3
print(Fraction(comb(6, 2) * comb(4, 1), comb(10, 3)))   # 1/2

# Vähintään yksi kuutonen kolmella heitolla
print(round(1 - (5 / 6) ** 3, 3))   # 0.421

# Ehdollinen todennäköisyys taulukosta
p_A_ja_B, p_A = Fraction(200, 550), Fraction(330, 550)
print(p_A_ja_B / p_A)               # 20/33

# Bayes
p_A = {"A1": 0.6, "A2": 0.4}
p_V_kun = {"A1": 0.02, "A2": 0.05}
p_V = sum(p_A[k] * p_V_kun[k] for k in p_A)
print(round(p_V, 3), round(p_A["A2"] * p_V_kun["A2"] / p_V, 3))   # 0.032 0.625
```

Simulointi on hyvä tapa tarkistaa laskun järkevyys:

```python
import random

random.seed(1)
N = 100_000
osumat = sum(random.randint(1, 6) + random.randint(1, 6) == 11 for _ in range(N))
print(round(osumat / N, 3), round(1 / 18, 3))   # 0.055 0.056  (simulointi vs. tarkka)
```

Katso myös: [Satunnaismuuttujat ja jakaumat](MFK%20kaavat/Matematiikka/jakaumat.md)
