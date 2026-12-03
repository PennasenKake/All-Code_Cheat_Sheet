<!-- tags: tietoturva, haittaohjelmat, dos, sql-injektio, xss, phishing, python -->

# Hyökkäykset ja haittaohjelmat

> Lähde: omat harjoitusvastaukset ja muistiinpanot (Tietoturva 2023, CyberOps Associate -moduulit 13–14).

Kun tuntee yleisimmät hyökkäystavat, osaa suojautua niiltä: kehittäjä kirjoittaa turvallista koodia, ja ylläpitäjä tunnistaa poikkeavan toiminnan lokeista. Sivulla kuvataan toimintaperiaatteet ja **torjunta**.

## Hyökkääjät

| Tyyppi | Motiivi |
|---|---|
| Rikollisryhmät | raha (kiristyshaittaohjelmat, petokset) |
| Valtiolliset toimijat (APT) | vakoilu, vaikuttaminen, sabotaasi |
| Hacktivistit | poliittinen viesti (DDoS, sivujen sotkeminen) |
| Sisäpiiri | kosto, raha tai **vahinko** (yleisin!) |
| Script kiddies | maine, kokeilu valmiilla työkaluilla |

## Haittaohjelmat

| Tyyppi | Toimintaperiaate |
|---|---|
| **Virus** | liittyy toiseen ohjelmaan ja leviää, kun se ajetaan |
| **Mato** (worm) | leviää **itsenäisesti** verkon haavoittuvuuksien kautta |
| **Troijalainen** | naamioituu hyödylliseksi ohjelmaksi |
| **Kiristyshaittaohjelma** (ransomware) | salaa tiedostot ja vaatii lunnaita, usein myös uhkaa vuotaa tiedot |
| **Vakoiluohjelma** (spyware), **näppäilynauhoitin** (keylogger) | kerää tietoja ja salasanoja |
| **Rootkit** | piiloutuu käyttöjärjestelmän syvälle tasolle |
| **Bottiverkko** (botnet) | kaapattujen koneiden verkko, jota käytetään esim. DDoS-hyökkäyksiin ja roskapostiin |
| **Takaovi** (backdoor) | ohittaa normaalin tunnistautumisen |

**Torjunta:** päivitykset, EDR- ja virustorjunta, sähköpostisuodatus, vähimmät oikeudet ja **offline-varmuuskopiot** (kiristyshaittaohjelmia vastaan). Epäilyttäviä tiedostoja voi tutkia eristetyssä hiekkalaatikossa (sandbox).

## Sosiaalinen manipulointi

| Tekniikka | Kuvaus |
|---|---|
| **Tietojenkalastelu** (phishing) | väärennetty viesti, linkki tai kirjautumissivu |
| Kohdennettu kalastelu (spear phishing) | henkilöön räätälöity |
| **Toimitusjohtajahuijaus** (BEC) | "Maksa tämä lasku kiireesti" johdon nimissä |
| Vishing / smishing | puhelin / tekstiviesti |
| Pretexting | uskottava tekosyy, esim. soittaja esittäytyy IT-tueksi |
| Tailgating | kulkeminen toisen perässä lukitusta ovesta |

> **Käyttötuessa:** varmista soittajan henkilöllisyys ennen salasanan nollausta. Kiire ja auktoriteetti ovat huijauksen tunnusmerkkejä.

## Verkkohyökkäykset

| Hyökkäys | Periaate | Torjunta |
|---|---|---|
| **Tiedustelu** (reconnaissance) | porttiskannaus, palvelujen kartoitus | palomuuri, IDS, turhien palvelujen sulku |
| **Salakuuntelu** (sniffing) | salaamattoman liikenteen kaappaus, esim. Telnet- tai HTTP-salasanat | salaus (SSH, HTTPS, VPN) |
| **Välistävetohyökkäys** (MITM) | hyökkääjä asettuu osapuolten väliin | TLS-varmenteet, HSTS |
| **ARP-väärennys** (ARP spoofing) | väärä ARP-vastaus ohjaa liikenteen hyökkääjälle | Dynamic ARP Inspection, staattiset ARP-merkinnät |
| **DNS-myrkytys** | väärä nimi → IP-vastaus | DNSSEC |
| **Väsytyshyökkäys** (brute force) | salasanojen arvaaminen | tilin lukitus, MFA, nopeusrajoitus |
| **Salasanaruiskutus** (password spraying) | yksi yleinen salasana monelle tilille | MFA, kiellettyjen salasanojen lista |

## Palvelunesto: DoS ja DDoS

Kohdistuu **saatavuuteen**. Kuormitettavia resursseja ovat **verkon kaista**, **järjestelmän resurssit** (muisti, yhteystaulut) ja **sovellus**. DoS ei riko laitteita fyysisesti.

| Tyyppi | Kerros | Esimerkki |
|---|---|---|
| Volyymipohjainen | 3–4 | ICMP- tai UDP-tulva |
| **SYN-tulva** | 4 | puolikkaat TCP-kättelyt täyttävät palvelimen yhteystaulun. Väärennetyt lähdeosoitteet, eikä hyökkääjä tarvitse suurta kaistaa. |
| **Vahvistushyökkäys** (amplification/reflection) | 4–7 | pieni kysely väärennetyllä lähdeosoitteella avoimelle DNS- tai NTP-palvelimelle, jolloin suuri vastaus menee uhrille |
| **Slowloris** | 7 (HTTP) | pitää satoja HTTP-yhteyksiä auki lähettämällä otsikoita hitaasti. Kyseessä on **sovellustason** hyökkäys, ei ICMP. |
| HTTP-tulva | 7 | valtava määrä raskaita sivupyyntöjä |

**Torjunta:** SYN-evästeet (SYN cookies), nopeusrajoitukset, CDN- ja DDoS-suojauspalvelut (esim. Cloudflare), kuormantasaus sekä operaattorin suodatus.

## Verkkosovellusten haavoittuvuudet

### SQL-injektio

Kun SQL-lause rakennetaan **liittämällä käyttäjän syöte merkkijonoon**, syöte voi muuttaa kyselyn rakennetta.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, password TEXT)")
db.execute("INSERT INTO users VALUES ('admin', 'Salainen!1')")

def login_HAAVOITTUVA(name, password):
    sql = f"SELECT * FROM users WHERE name = '{name}' AND password = '{password}'"
    return db.execute(sql).fetchone() is not None

def login_TURVALLINEN(name, password):
    sql = "SELECT * FROM users WHERE name = ? AND password = ?"     # parametrit
    return db.execute(sql, (name, password)).fetchone() is not None

syote = "' OR '1'='1"
print(login_HAAVOITTUVA("admin", syote))    # True  ← kirjautui ilman salasanaa!
print(login_TURVALLINEN("admin", syote))    # False ← syöte käsitellään pelkkänä datana
```

Haavoittuvassa versiossa ehdoksi tulee `... AND password = '' OR '1'='1'`, joka on aina tosi.

**Torjunta:** **parametroidut kyselyt** tai ORM, syötteen validointi, tietokantatunnukselle vähimmät oikeudet, eikä virheilmoituksia näytetä käyttäjälle. Salasanoja ei tallenneta selväkielisinä, ks. [Autentikointi](Tietoturva/autentikointi-ja-paasynhallinta.md).

### Muut OWASP Top 10 -klassikot

| Haavoittuvuus | Periaate | Torjunta |
|---|---|---|
| **XSS** | käyttäjän syöte päätyy sivulle suoritettavaksi JavaScriptiksi | tulosteen escapointi (React tekee oletuksena), CSP-otsake, vältä `dangerouslySetInnerHTML` |
| **CSRF** | kirjautuneen käyttäjän selain saadaan tekemään pyyntö | CSRF-tokenit, `SameSite`-evästeet |
| **Rikkinäinen pääsynhallinta** | `/api/orders/124` palauttaa toisen käyttäjän tilauksen (IDOR) | tarkista omistajuus palvelimella **joka pyynnössä** |
| **Salaisuudet koodissa** | API-avain GitHubissa | `.env` + `.gitignore`, salaisuuksien skannaus |
| **Haavoittuvat riippuvuudet** | vanhentunut kirjasto | `npm audit`, `pip-audit`, Dependabot |

```javascript
// XSS: React escapoi oletuksena
<p>{kayttajanTeksti}</p>                                   // turvallinen
<p dangerouslySetInnerHTML={{ __html: kayttajanTeksti }} /> // VAARALLINEN ilman sanitointia
```

Katso myös: [Palomuurit, IDS/IPS ja VPN](Tietoturva/palomuurit-ids-ips-ja-vpn.md) · [Tietoturvan peruskäsitteet](Tietoturva/tietoturvan-peruskasitteet.md)
