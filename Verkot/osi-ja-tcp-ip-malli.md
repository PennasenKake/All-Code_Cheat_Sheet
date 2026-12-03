<!-- tags: verkot, ccna, osi, tcp-ip -->

# OSI- ja TCP/IP-malli

> Lähde: omat CCNA-muistiinpanot (CCNA 1, Introduction to Networks).

Verkkoviestintä jaetaan kerroksiin. Jokainen kerros hoitaa oman tehtävänsä ja palvelee yläpuolista kerrosta. Kerrosmalli on vianetsinnän tärkein työkalu: aloita alhaalta ("onko kaapeli kiinni?") ja etene ylöspäin ("vastaako palvelu?").

## OSI-malli ja TCP/IP-malli rinnakkain

| # | OSI-kerros | TCP/IP-kerros | Tietoyksikkö (PDU) | Osoite | Laitteet | Esimerkkejä |
|---|---|---|---|---|---|---|
| 7 | Sovellus | Sovellus | data | – | – | HTTP, DNS, DHCP, SMTP, SSH |
| 6 | Esitystapa | Sovellus | data | – | – | TLS, JPEG, merkistöt |
| 5 | Istunto | Sovellus | data | – | – | istunnon hallinta |
| 4 | Kuljetus | Kuljetus | **segmentti** (TCP) / datagrammi (UDP) | **portti** | palomuuri | TCP, UDP |
| 3 | Verkko | Internet | **paketti** | **IP-osoite** | **reititin** | IPv4, IPv6, ICMP |
| 2 | Siirtoyhteys | Verkkoyhteys | **kehys** | **MAC-osoite** | **kytkin** | Ethernet, Wi-Fi (802.11), ARP |
| 1 | Fyysinen | Verkkoyhteys | bitit | – | keskitin, kaapelit | kupari, kuitu, radio |

**Muistisääntö (ylhäältä alas):** **S**uuret **E**läimet **I**hastuvat **K**ovasti **V**apaaseen **S**ammaleeseen **F**oorumilla. Englanniksi: *All People Seem To Need Data Processing*.

## Kapselointi

Lähettäjä lisää dataan jokaisella kerroksella oman otsikon (header). Vastaanottaja purkaa otsikot päinvastaisessa järjestyksessä.

```text
Sovellus:   [            DATA            ]
Kuljetus:   [TCP-otsikko][      DATA      ]                     → segmentti
Verkko:     [IP][TCP][        DATA        ]                     → paketti
Siirto:     [Eth][IP][TCP][     DATA     ][FCS]                 → kehys
Fyysinen:   0101100101110…                                      → bitit
```

- **FCS** (Frame Check Sequence) on kehyksen loppuosa, jolla CRC-tarkistuksella havaitaan siirtovirheet
- Reititin purkaa kehyksen, katsoo IP-osoitteen ja kapseloi paketin uuteen kehykseen seuraavaa linkkiä varten. **IP-osoitteet säilyvät koko matkan, MAC-osoitteet vaihtuvat jokaisella hypyllä.**

## Kerrokset tarkemmin

### 1. Fyysinen kerros
Siirtää bittejä mediassa: kuparikaapeli (UTP, Cat5e/Cat6), valokuitu (single-/multimode) tai radio (Wi-Fi).

### 2. Siirtoyhteyskerros
- Kaksi alikerrosta: **LLC** (yhteys verkkokerrokseen) ja **MAC** (pääsy mediaan, osoitteet)
- **MAC-osoite** on 48 bittiä, esim. `00-1A-2B-3C-4D-5E`. Sen ensimmäiset 24 bittiä ovat valmistajan tunnus (OUI).
- **Kytkin** oppii MAC-osoitetaulun lähettäjien osoitteista. Se välittää kehyksen vain oikeaan porttiin tai tulvii sen kaikkiin portteihin, jos osoite on tuntematon.
- **Keskitin** (hub) on kerroksen 1 laite: se toistaa kaiken kaikkiin portteihin

### 3. Verkkokerros
- Looginen osoitteistus (IPv4, IPv6) ja **reititys** verkkojen välillä
- **Oletusyhdyskäytävä** (default gateway) on lähiverkon reitittimen IP-osoite. Sen kautta liikenne lähtee muihin verkkoihin.

### 4. Kuljetuskerros
Pitää kirjaa keskusteluista, segmentoi datan ja tunnistaa sovellukset porttinumeroilla. Ks. [TCP vs. UDP](Verkot/verkkoprotokollat-ja-palvelut.md).

### 5–7. Sovelluskerrokset
Rajapinta käyttäjän sovelluksiin. Esimerkiksi URL `http://www.cisco.com/index.html` koostuu näin:

| Osa | Merkitys |
|---|---|
| `http` | protokolla |
| `www` | palvelimen (isäntänimen) osa |
| `cisco.com` | verkkotunnus, jossa `.com` on ylätason verkkotunnus |
| `index.html` | tiedostonimi |

## Verkon peruskäsitteet

| Käsite | Selitys |
|---|---|
| **Isäntä (host)** | mikä tahansa verkkoviestintään suoraan osallistuva laite |
| **Päätelaite** | viestin lähde tai kohde: PC, puhelin, tulostin, VoIP-puhelin, turvakamera |
| **Välilaite** | yhdistää päätelaitteet: kytkin, reititin, langaton tukiasema, palomuuri |
| **Palvelin / asiakas** | palvelin tarjoaa palvelun (sähköposti, web, tiedostot), asiakas käyttää sitä |
| **Vertaisverkko (P2P)** | laite on samaan aikaan asiakas ja palvelin |
| **Fyysinen topologia** | missä laitteet ja kaapelit oikeasti ovat |
| **Looginen topologia** | miten laitteet on kytketty ja osoitteistettu (IP-verkot, VLANit) |
| **LAN / WAN** | lähiverkko yhden organisaation alueella / laaja-alueverkko, joka yhdistää LANit |

**Protokollan vaatimukset:** tunnistettu lähettäjä ja vastaanottaja, yhteinen kieli ja kielioppi, toimitusnopeus ja ajoitus sekä vahvistus- tai kuittausvaatimukset.

## Vianetsintä kerroksittain

| Kerros | Kysymys | Työkalu |
|---|---|---|
| 1 | Palaako linkkivalo, onko kaapeli ehjä? | silmät, `show interfaces` |
| 2 | Onko portti oikeassa VLANissa, löytyykö MAC? | `show mac address-table`, `arp -a` |
| 3 | Onko IP, maski ja yhdyskäytävä oikein, kulkeeko ping? | `ipconfig`, `ping`, `tracert` |
| 4 | Onko portti auki, estääkö palomuuri? | `Test-NetConnection`, `ss -tulpn` |
| 7 | Toimiiko nimipalvelu tai sovellus? | `nslookup`, selain, lokit |

Katso myös: [IPv4 ja aliverkotus](Verkot/ipv4-ja-aliverkotus.md) · [Vianetsinnän komennot](Verkot/vianetsinnan-komennot.md)
