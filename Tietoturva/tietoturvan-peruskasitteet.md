<!-- tags: tietoturva, cia, riskienhallinta, gdpr, auditointi -->

# Tietoturvan peruskäsitteet ja riskienhallinta

> Lähde: omat harjoitusvastaukset ja muistiinpanot (Tietoturva-opintojakso 2023, Savonia).

Tietoturva tarkoittaa tiedon ja järjestelmien suojaamista niin, että oikeat ihmiset saavat oikean tiedon oikeaan aikaan ja tieto pysyy muuttumattomana. Se ei ole pelkkää tekniikkaa, vaan myös prosesseja, ihmisiä ja lainsäädäntöä.

## CIA-kolmio

| Tavoite | Tarkoittaa | Uhka | Suojakeino |
|---|---|---|---|
| **Luottamuksellisuus** (Confidentiality) | vain oikeutetut näkevät tiedon | tietovuoto, salakuuntelu | salaus, pääsynhallinta |
| **Eheys** (Integrity) | tieto ei muutu luvatta tai huomaamatta | väärentäminen, haittaohjelma | tiivisteet, allekirjoitukset, lokit |
| **Saatavuus** (Availability) | tieto ja palvelu ovat käytettävissä tarvittaessa | DoS, laiterikko, kiristyshaittaohjelma | varmuuskopiot, redundanssi |

Lisäksi **kiistämättömyys** (non-repudiation: tekijä ei voi kiistää toimintaansa) ja **aitous** (authenticity).

## Käsitteiden hierarkia

| Käsite | Fokus |
|---|---|
| **Tietoturva** | yläkäsite: tiedon suojaaminen kaikissa muodoissa (myös paperi) |
| **Kyberturvallisuus** | tietoverkkojen ja digitaalisten järjestelmien turvallisuus, osa tietoturvaa |
| **Digiturvallisuus** | julkishallinnon käsite (Kuntaliitto, DVV): digitaalisten palvelujen turvallisuus kokonaisuutena |
| **Tietosuoja** | **yksityisyyden suoja**: henkilötietojen asianmukainen käsittely (GDPR) |

> Tietoturva suojaa organisaation **tietoa**, tietosuoja suojaa **ihmistä** hänen tietojensa käsittelyssä. Hyvä tietoturva on tietosuojan edellytys.

## Uhka, haavoittuvuus, riski

| Termi | Selitys | Esimerkki |
|---|---|---|
| **Suojattava kohde** (asset) | arvokas tieto tai järjestelmä | asiakas- ja taloustiedot |
| **Uhka** (threat) | mahdollinen vahingon aiheuttaja | kiristyshaittaohjelma, tulipalo, sisäpiiri |
| **Haavoittuvuus** (vulnerability) | heikkous, jota uhka voi käyttää | päivittämätön palvelin, heikko salasana |
| **Riski** | uhan toteutumisen **todennäköisyys × vaikutus** | |
| **Hallintakeino** (control) | toimenpide riskin pienentämiseksi | varmuuskopio, MFA, koulutus |

**Hyökkäystyypit:** **passiivinen** (salakuuntelu, liikenneanalyysi: ei muuta järjestelmää) ja **aktiivinen** (naamiointi, väärentäminen, toisto, palvelunesto). **Hyökkäyspuu** kuvaa tavoitteen juurena ja eri tavat saavuttaa se lehtinä. Sitä käytetään uhkien kartoitukseen.

## Riskianalyysi askel askeleelta

1. **Tunnista** suojattavat kohteet ja niiden uhat
2. **Arvioi** todennäköisyys (1–5) ja vaikutus (1–5)
3. **Laske** riskin suuruus = todennäköisyys × vaikutus
4. **Priorisoi** riskimatriisilla
5. **Käsittele** riski: valitse yksi neljästä tavasta
6. **Seuraa** ja arvioi säännöllisesti uudelleen

| Käsittelytapa | Esimerkki |
|---|---|
| **Pienennä** (mitigate) | varmuuskopiot, päivitykset, koulutus |
| **Siirrä** (transfer) | vakuutus, ulkoistus |
| **Vältä** (avoid) | lopeta riskialtis toiminta |
| **Hyväksy** (accept) | pieni riski, jonka torjunta maksaisi enemmän kuin vahinko |

**Esimerkki: pieni tilitoimisto, kohteena asiakas- ja taloustietojen eheys**

| Riski | Tod. | Vaik. | Suuruus | Käsittely |
|---|---|---|---|---|
| Kiristyshaittaohjelma salaa tiedot | 3 | 5 | **15** | offline-varmuuskopiot, päivitykset, sähköpostisuodatus, koulutus |
| Työntekijä muuttaa tietoja vahingossa | 4 | 3 | **12** | oikeuksien rajaus, versiohistoria, lokit |
| Laitteen varkaus | 2 | 4 | 8 | levyn salaus (BitLocker), lukitut tilat |

```python
riskit = [
    ("Kiristyshaittaohjelma", 3, 5),
    ("Vahingossa muutetut tiedot", 4, 3),
    ("Laitteen varkaus", 2, 4),
]
for nimi, tod, vaik in sorted(riskit, key=lambda r: -r[1] * r[2]):
    taso = "KORKEA" if tod * vaik >= 12 else "KESKI" if tod * vaik >= 6 else "MATALA"
    print(f"{nimi:28} {tod * vaik:>2}  {taso}")
# Kiristyshaittaohjelma        15  KORKEA
# Vahingossa muutetut tiedot   12  KORKEA
# Laitteen varkaus              8  KESKI
```

**Laadullinen** (asteikot, kuten yllä) ja **määrällinen** (euromäärät: vuotuinen odotettu tappio) analyysi **voidaan yhdistää**.

## Tietoturvan hallinta

- **Tietoturvapolitiikka:** johdon hyväksymä linjaus tavoitteista, vastuista ja periaatteista
- **Tietoturvasuunnitelma:** konkreettiset toimenpiteet, vastuuhenkilöt ja aikataulu
- **Hallinta on jatkuva sykli** (*Plan–Do–Check–Act*). Se ei pääty toteutukseen ja koulutukseen, vaan siihen kuuluvat myös rikkomusten havaitseminen ja seuranta.
- **Standardit:** ISO/IEC 27001 (hallintajärjestelmä, sertifioitava) ja ISO/IEC 27002 (hallintakeinot)
- **Auditointi:** riippumaton arvio siitä, toimivatko hallintakeinot. Auditoijan on oltava **riippumaton** kohteesta, ja auditointi voi kohdistua myös vain osaan organisaatiota.
- **Jäljitysketju** (audit trail, lokit) mahdollistaa tapahtumien jälkikäteisen selvittämisen
- **Tunkeutumistestaus** tehdään **sovitusti ja luvalla**. Laillinen pentest ei ole yllätyshyökkäys.

### Tietoturvapoikkeaman käsittely

1. **Havaitse ja ilmoita**: kenelle, missä ajassa
2. **Rajaa**: eristä kone verkosta, mutta **älä sammuta** (todisteet muistissa)
3. **Selvitä** laajuus lokeista
4. **Poista** uhka ja **palauta** toiminta varmuuskopiosta
5. **Ilmoita** viranomaisille: henkilötietoloukkaus tietosuojavaltuutetulle **72 tunnin** kuluessa
6. **Opi**: jälkikatsaus ja korjaavat toimenpiteet

## Fyysinen turvallisuus

- Estää fyysisen pääsyn, joka voisi vaarantaa loogisen turvallisuuden (palvelinhuone, kulunvalvonta)
- Uhkat ovat **ympäristöuhkia** (tulva, tulipalo, sähkökatko), **teknisiä** (laiterikko) ja **ihmisen aiheuttamia** (varkaus, ilkivalta, vahingot)
- **Kerroksellisuus** (defense in depth): aita → ovi → kulkukortti → lukittu kaappi → salattu levy
- Pilvipalvelu siirtää fyysiset riskit palveluntarjoajalle, mutta ei poista niitä

## Lainsäädäntö ja ohjeet (Suomi/EU)

| Säädös | Ydin |
|---|---|
| **GDPR** (EU:n tietosuoja-asetus) + tietosuojalaki | henkilötietojen käsittely, rekisteröidyn oikeudet, sakot |
| **NIS2-direktiivi** (Suomessa kyberturvallisuuslaki) | kriittisten alojen kyberriskien hallinta ja poikkeamista ilmoittaminen |
| Rikoslaki | tietomurto, vahingonteko ja viestintäsalaisuuden loukkaus ovat rangaistavia |
| Laki sähköisen viestinnän palveluista | viestinnän luottamuksellisuus |
| **VAHTI-ohjeet / Julkri** | julkishallinnon tietoturvaohjeet ja -kriteerit |

Katso myös: [Hyökkäykset ja haittaohjelmat](Tietoturva/hyokkaykset-ja-haittaohjelmat.md) · [Autentikointi ja pääsynhallinta](Tietoturva/autentikointi-ja-paasynhallinta.md)
