<!-- tags: mfk-kaavat, matematiikka -->

# Matematiikka

Tämä osio sisältää keskeiset kaavat geometriasta, algebrasta, trigonometriasta ja analyysistä, joita tarvitaan esimerkiksi rakenteiden mitoituksessa, optimoinnissa ja tilastollisessa analyysissä.

**Tarkemmat aihesivut:** [Derivaatta ja integraali](MFK%20kaavat/Matematiikka/derivaatta-ja-integraali.md) · [Differentiaaliyhtälöt](MFK%20kaavat/Matematiikka/differentiaaliyhtalot.md) · [Eksponentti ja logaritmi](MFK%20kaavat/Matematiikka/eksponentti-ja-logaritmi.md) · [Todennäköisyys ja kombinatoriikka](MFK%20kaavat/Matematiikka/todennakoisyys-ja-kombinatoriikka.md) · [Jakaumat](MFK%20kaavat/Matematiikka/jakaumat.md) · [Tilastomatematiikka](MFK%20kaavat/Matematiikka/tilastomatematiikka.md)

## Kaksiulotteiset muodot (2D)

**Neliö** — sivun pituus s
Piiri: `P = 4s` · Pinta-ala: `A = s²`

**Suorakulmio** — sivujen pituudet a ja b
Piiri: `P = 2a + 2b` · Pinta-ala: `A = ab`

**Ympyrä** — säde r
Piiri: `P = 2 * pi * r` · Pinta-ala: `A = pi * r²`

**Kolmio** — sivut a, b, c, korkeus h
Piiri: `P = a + b + c` · Pinta-ala: `A = (1/2)bh`

**Suunnikas** — sivut a, b, korkeus h
Piiri: `P = 2a + 2b` · Pinta-ala: `A = bh`

**Puolisuunnikas** — sivut a, b, c, d, korkeus h
Piiri: `P = a + b + c + d` · Pinta-ala: `A = (h/2)(a + b)`

**Ympyräsektori** — säde r, kulma θ (asteina)
Ulkoreuna: `L = pi * r * (θ/180°)` · Pinta-ala: `A = pi * r² * (θ/360°)`

**Ympyrän kaari** — säde r, kulma θ (asteina)
Ulkoreuna: `l = pi * r * (θ/180°)`

**Ympyrän rengas** — ulkosäde R, sisäsäde r
Pinta-ala: `A = pi * (R² - r²)`

**Heronin kaava** — sivut a, b, c; s = (a + b + c)/2
Pinta-ala: `A = √[s(s-a)(s-b)(s-c)]`

**Yleinen kolmio** — sivut a, b, kulma C
Pinta-ala: `A = (1/2)ab * sin(C)`

**Säännöllinen n-kulmio** — n sivua, pituus s
Piiri: `P = ns` · Pinta-ala: `A = (1/4)ns² * cot(pi/n)`

## Kolmiulotteiset muodot (3D)

**Kuutio** — sivun pituus l
Pinta-ala: `S = 6l²` · Tilavuus: `V = l³`

**Suorakulmainen laatikko** — sivut a, b, c
Pinta-ala: `S = 2(ab + ac + bc)` · Tilavuus: `V = abc`

**Lieriö** — säde r, korkeus h
Pinta-ala: `S = 2 * pi * r * (r + h)` · Tilavuus: `V = pi * r² * h`

**Kartio** — säde r, korkeus h, sivujana s
Pinta-ala: `S = pi * r² + pi * r * s` · Tilavuus: `V = (1/3) * pi * r² * h`

**Pallo** — säde r
Pinta-ala: `S = 4 * pi * r²` · Tilavuus: `V = (4/3) * pi * r³`

**Yleinen pyramidi** — pohjan ala A, korkeus h
Tilavuus: `V = (1/3) * A * h`

**Puolipallo** — säde r
Pinta-ala: `S = 3 * pi * r²` · Tilavuus: `V = (2/3) * pi * r³`

## Pythagoraan lause

Suorakulmaisessa kolmiossa: `a² + b² = c²`
a, b = kateetit (suoran kulman viereiset sivut), c = hypotenuusa (pisin sivu, suoraa kulmaa vastapäätä)
Esimerkki: jos a = 3 ja b = 4, niin c = √(3² + 4²) = √25 = 5

## Eksponenttisäännöt

**Eksponentti nolla** — `x^0 = 1`, jos x ≠ 0 · esim. 5^0 = 1

**Eksponentti yksi** — `x^1 = x` · esim. 5^1 = 5

**Eksponenttien tulo** — `x^m · x^n = x^(m+n)` · esim. 5^3 · 5^2 = 5^5

**Eksponenttien osamäärä** — `x^m / x^n = x^(m-n)` · esim. 5^3 / 5^2 = 5

**Eksponentti potenssiin** — `(x^m)^n = x^(mn)` · esim. (5^3)^2 = 5^6

**Tulon eksponentti** — `(xy)^m = x^m · y^m` · esim. (5·2)^3 = 5^3·2^3

**Osamäärän eksponentti** — `(x/y)^m = x^m / y^m` · esim. (5/4)^3 = 5^3 / 4^3

**Negatiivinen eksponentti** — `x^(-n) = 1 / x^n` · esim. 2^(-1) = 1/2

**Murtoeksponentti** — `x^(a/b) = ᵇ√(x^a)` (b:s juuri luvusta x^a) · esim. 25^(1/2) = √25 = 5

## Algebra ja yhtälöt

**Lausekkeenkäsittely** — sievennys, potenssi- ja kertolaskusäännöt, termien yhdistäminen.
Esimerkki: 2x + 3x = 5x

**Ensimmäisen asteen yhtälö** — `ax + b = 0 ⟹ x = -b/a`
a, b = vakiokertoimet (a ≠ 0), x = ratkaistava tuntematon
Esimerkki: 2x + 4 = 0 ⟹ x = -2

**Toisen asteen yhtälö** — `ax² + bx + c = 0 ⟹ x = (-b ± √(b² - 4ac)) / 2a`
a, b, c = kertoimet (a ≠ 0). Diskriminantti `D = b² - 4ac`: D > 0 → kaksi ratkaisua, D = 0 → yksi, D < 0 → ei reaalisia ratkaisuja
Esimerkki: x² - 5x + 6 = 0 ⟹ x = 2 tai x = 3

**Vastaavat epäyhtälöt** — ratkaisu kuten yhtälössä, huom. suunnan vaihto negatiivisella kertoimella.
Esimerkki: -2x > 4 ⟹ x < -2

**Juuriyhtälö** — `√x = a ⟹ x = a²`
Esimerkki: √x = 3 ⟹ x = 9

**Lineaarinen yhtälöpari** — esim. `{ ax + by = c, dx + ey = f }`, ratkaisu sijoittamalla tai yhteenlaskumenetelmällä.
x, y = tuntemattomat, a … f = annetut vakiot
Esimerkki: { 2x + y = 5, x - y = 1 } ⟹ x = 2, y = 1

**Yhtälöryhmä** — useampi kuin 2 yhtälöä, ratkaisu esim. Gaussin eliminointi.

## Geometria ja trigonometria

**Suorakulmaisen kolmion ratkaisu** — Pythagoraan lause: `a² + b² = c²`, trigonometriset funktiot sin, cos, tan.
`sin θ = vastainen kateetti / hypotenuusa` · `cos θ = viereinen kateetti / hypotenuusa` · `tan θ = vastainen / viereinen`
θ = tarkasteltava terävä kulma

**Yleinen kolmio** — Sinilause: `a/sin(A) = b/sin(B) = c/sin(C)`
Kosinilause: `c² = a² + b² - 2ab * cos(C)`
a, b, c = sivut, A, B, C = sivujen vastaiset kulmat (iso kirjain = kulma, pieni = sitä vastapäätä oleva sivu)

**Trigonometriset funktiot** — sin x, cos x, tan x, yksikköympyrä.
Arvot: sin(0) = 0, cos(0) = 1, tan(0) = 0

**Trigonometriset kaavat**
`sin(2x) = 2 * sin(x) * cos(x)`
`cos(2x) = cos²(x) - sin²(x)`
`cos²(x) + sin²(x) = 1`

**Trigonometriset yhtälöt** — ratkaistaan yksikköympyrällä ja perusratkaisuilla.
Esimerkki: sin(x) = 0 ⟹ x = n * pi, missä n on mikä tahansa kokonaisluku (n ∈ ℤ)

## Funktiot

**Funktiokäsite** — määrittelyjoukko, arvojoukko, lauseke.
Esimerkki: f(x) = x², määrittelyjoukko ℝ

**Polynomifunktiot**
Ensimmäisen asteen: `f(x) = ax + b` · toisen asteen: `f(x) = ax² + bx + c`
Suorassa a = kulmakerroin (nousu x:n kasvaessa yhdellä), b = vakiotermi (leikkauskohta y-akselilla). Paraabelissa a > 0 aukeaa ylös, a < 0 alas.

**Eksponenttifunktio** — `f(x) = a^x`, a > 0, a ≠ 1
Esimerkki: f(x) = 2^x

**Logaritmifunktio** — `log_a(x)`, käänteisfunktio eksponentille.
Esimerkki: log_2(8) = 3

**Logaritmin laskusäännöt**
`log_a(xy) = log_a(x) + log_a(y)`
`log_a(x/y) = log_a(x) - log_a(y)`
`log_a(x^b) = b * log_a(x)`

**Logaritminen asteikko** — arvot kasvavat eksponentiaalisesti, esim. desibelit.
Esimerkki: dB = 10 * log_10(P/P_0), missä P = mitattu teho ja P_0 = vertailuteho

## Analyysi

**Raja-arvo** — `lim(x→a) f(x)` = arvo, jota f(x) lähestyy, kun x lähestyy lukua a
Esimerkki: lim(x→2) (x² - 4)/(x - 2) = 4

**Derivaatan määritelmä** — `f'(x) = lim(h→0) (f(x+h) - f(x))/h`
h = pieni lisäys x:ään; derivaatta = tangentin kulmakerroin eli muutosnopeus

**Derivointisäännöt**
Summa: `(f + g)' = f' + g'`
Tulo: `(fg)' = f'g + fg'`
Ketjusääntö: `(f(g(x)))' = f'(g(x)) * g'(x)`
Vakiot: `(c)' = 0`
Potenssi: `(x^n)' = n * x^(n-1)`
Eksponentti: `(e^x)' = e^x`
Logaritmi: `(ln x)' = 1/x`
Trigonometriset: `(sin x)' = cos x`, `(cos x)' = -sin x`

**Ääriarvot** — paikalliset maksimit/minimit: `f'(x) = 0`
Esimerkki: f(x) = x³ - 3x, f'(x) = 3x² - 3 = 0 ⟹ x = ±1

**Osittaisderivaatta** — `∂f/∂x`, `∂f/∂y`
Usean muuttujan funktio derivoidaan yhden muuttujan suhteen, ja muut muuttujat käsitellään vakioina.
Esimerkki: f(x,y) = x² + y², ∂f/∂x = 2x

**Virhearviointi** — `Δf ≈ f'(x)Δx`
Δx = x:n muutos tai mittausvirhe, Δf = siitä aiheutuva f:n muutos (virhe)
Esimerkki: f(x) = x², x = 2, Δx = 0.1, Δf ≈ 4 * 0.1 = 0.4

**Määrätty integraali** — `∫_a^b f(x) dx`
a, b = integroinnin ala- ja yläraja; tulos = käyrän ja x-akselin väliin jäävä ala (etumerkillinen)
Esimerkki: ∫_0^1 x² dx = [x³/3]_0^1 = 1/3

**Integrointisäännöt**
Perusfunktiot: `∫x^n dx = (x^(n+1))/(n+1) + C` (n ≠ -1), C = integroimisvakio
`∫1/x dx = ln|x| + C`
`∫e^x dx = e^x + C`
`∫sin(x) dx = -cos(x) + C`
`∫cos(x) dx = sin(x) + C`
Osittaisintegrointi: `∫u dv = uv - ∫v du`
u = osa, joka derivoidaan (du = u'dx), dv = osa, joka integroidaan (v = ∫dv)

**Integraalifunktio** — `F(x) = ∫ f(x) dx`
Esimerkki: F(x) = ∫x² dx = x³/3 + C

**Sovelluksia** — pinta-alat, tilavuudet, keskiarvot.
Esimerkki: funktion keskiarvo välillä [a, b] = (1/(b-a))∫_a^b f(x) dx

**Separoituva diff.yhtälö** — `dy/dx = g(x)h(y) ⇒ ∫(1/h(y)) dy = ∫g(x) dx`
g(x) = pelkästään x:n funktio, h(y) = pelkästään y:n funktio

**1. kertaluvun lineaarinen** — `dy/dx + P(x)y = Q(x)`
Ratkaisu: `y = e^(-∫P(x)dx) (∫Q(x)e^(∫P(x)dx) dx + C)`
P(x), Q(x) = annetut x:n funktiot (eivät todennäköisyyksiä), C = vakio

**2. kertaluvun vakiokertoiminen** — `ay'' + by' + cy = 0`
Yrite `y = e^(kx)` → karakteristinen yhtälö `ak² + bk + c = 0`, jonka juuret k ratkaisevat yhtälön muodon. Ks. [Differentiaaliyhtälöt](MFK%20kaavat/Matematiikka/differentiaaliyhtalot.md)

## Todennäköisyys ja tilastot

**Kombinatoriikka** — permutaatiot: `n!` · yhdistelmät: `C(n, k) = n!/(k!(n-k)!)`
n = alkioiden kokonaismäärä, k = valittavien määrä, n! = n·(n−1)·…·1

**Klassinen todennäköisyys** — `P = suotuisat / mahdolliset`
Esimerkki: nopan heitto, P(6) = 1/6

**Ehdollinen todennäköisyys** — `P(A|B) = P(A ∩ B) / P(B)`
P(A|B) luetaan "A ehdolla B" eli A:n todennäköisyys, kun B on tapahtunut; A ∩ B = sekä A että B
Esimerkki: P(A|B) = 0.3/0.5 = 0.6

**Satunnaismuuttuja** — diskreetti ja jatkuva, esim. noppa ja normaalijakauma.

**Tunnusluvut**
Odotusarvo: `E(X) = Σx_i * P(x_i)` (diskreetti), x_i = X:n mahdolliset arvot, P(x_i) = niiden todennäköisyydet
Varianssi: `Var(X) = E(X²) - [E(X)]²`
Keskihajonta: `√Var(X)`

**Binomijakauma** — `P(X = k) = C(n, k)p^k(1-p)^(n-k)`
n = toistojen määrä, p = onnistumisen todennäköisyys, k = onnistumisten määrä
Esimerkki: n = 5, p = 0.5, P(X = 3) = 10 · 0.5³ · 0.5² = 0.3125

**Poisson-jakauma** — `P(X = k) = (λ^k e^(-λ)) / k!`
λ = tapahtumien keskimääräinen lukumäärä tarkasteluvälillä, k = tapahtumien lukumäärä
Esimerkki: λ = 2, P(X = 1) = 2e^(-2)/1! ≈ 0.271

**Normaalijakauma** — `N(μ, σ²)`, `Z = (X - μ)/σ`
μ = odotusarvo, σ = keskihajonta, Z = standardoitu arvo. Huom: osa lähteistä merkitsee N(μ, σ), eli toisena parametrina on keskihajonta eikä varianssi.
Esimerkki: N(0,1), P(Z < 1) ≈ 0.8413

**Eksponenttijakauma** — `f(x) = λ e^(-λx)`, x ≥ 0
λ = tapahtumatiheys (tapahtumia aikayksikössä), X = odotusaika seuraavaan tapahtumaan
Esimerkki: λ = 1, P(X < 1) = 1 - e^(-1) ≈ 0.632

**Parametrien estimointi**
Otoskeskiarvo: `x̄ = Σx_i/n`
Otoshajonta: `s = √[Σ(x_i - x̄)²/(n-1)]`
x_i = havainnot, n = otoskoko, x̄ = otoskeskiarvo

**Hypoteesien testaus** — H₀, testisuure, p-arvo.
H₀ = nollahypoteesi ("ei eroa / ei vaikutusta"), p-arvo = todennäköisyys saada vähintään näin poikkeava tulos, jos H₀ pitää paikkansa
Esimerkki: p < 0.05 ⟹ hylätään H₀

**Empiirinen aineisto** — mediaani, moodi, keskiarvo, hajonta.
Esimerkki: data: 1,2,3,4,5, keskiarvo = 3
