<!-- tags: tietoturva, palomuuri, ids, ips, vpn, tls, ipsec, wlan -->

# Palomuurit, IDS/IPS ja VPN

> Lähde: omat harjoitusvastaukset ja muistiinpanot (Tietoturva 2023: palomuurit ja VPN, IDS/IPS, turvaprotokollat, WLAN-tietoturva).

Verkon suojaus rakentuu kerroksittain. **Palomuuri** päättää säännöillä, mikä liikenne pääsee läpi. **IDS/IPS** tutkii läpi päässeestä liikenteestä hyökkäysten merkkejä. **Salausprotokollat** (TLS, IPsec, VPN) suojaavat liikenteen matkalla.

## Palomuurityypit

| Tyyppi | Tarkastelee | Plussat | Miinukset |
|---|---|---|---|
| **Pakettisuodatin** (stateless) | jokaista pakettia erikseen: IP, portti, protokolla | nopea, yksinkertainen | ei näe yhteyden tilaa eikä sisältöä |
| **Tilallinen** (stateful) | yhteyksien tilaa: sallii vastausliikenteen automaattisesti | nykyinen perustaso | ei ymmärrä sovellusta |
| **Sovellustason** (application proxy) | protokollan sisältöä, esim. HTTP-komennot | tarkka | **lisää prosessointikuormaa ja viivettä** |
| **NGFW** (seuraavan sukupolven) | sovellukset, käyttäjät, IPS ja TLS-tarkastus | kaikki yhdessä | hinta, monimutkaisuus |
| **WAF** | verkkosovellusten hyökkäyksiä (SQLi, XSS) | suojaa web-sovelluksia | vain HTTP |
| Isäntäpalomuuri | yksittäistä konetta (Windows Defender Firewall, ufw) | suojaa myös sisäverkossa | hallittava koneittain |

### Sääntöjen periaatteet

- **Oletuksena kielto** (default deny), ja sallitaan vain tarvittava
- Säännöt käsitellään **ylhäältä alas**, ja ensimmäinen täsmäävä voittaa
- Tarkimmat säännöt ylös ja yleiset alas
- Myös **lähtevää** liikennettä kannattaa rajata (estää haittaohjelman yhteydet ulos)

### DMZ

**DMZ** (demilitarized zone) on **erillinen verkko**, ei palomuuri. Sinne sijoitetaan internetiin näkyvät palvelimet (web, sähköposti), ja palomuuri(t) erottavat sen sekä internetistä että sisäverkosta.

```text
Internet ──[ulkoinen palomuuri]── DMZ (web, mail) ──[sisäinen palomuuri]── Sisäverkko
```

### Cisco ACL (pääsylista)

```cisco
! Standard ACL: vain lähdeosoite, sijoitetaan lähelle KOHDETTA
R1(config)# access-list 10 permit 192.168.10.0 0.0.0.255
! Extended ACL: lähde, kohde, protokolla, portti, sijoitetaan lähelle LÄHDETTÄ
R1(config)# ip access-list extended WEB_ONLY
R1(config-ext-nacl)# permit tcp 192.168.10.0 0.0.0.255 any eq 443
R1(config-ext-nacl)# permit udp 192.168.10.0 0.0.0.255 any eq 53
R1(config-ext-nacl)# deny ip any any log
R1(config)# interface g0/0/0
R1(config-if)# ip access-group WEB_ONLY in
```

Jokaisen ACL:n lopussa on näkymätön **`deny any`**. ACL käyttää **wildcard-maskia**, joka on aliverkon peitteen käänteisluku: `/24` → `0.0.0.255`.

## IDS ja IPS

| | IDS (Intrusion Detection) | IPS (Intrusion Prevention) |
|---|---|---|
| Toiminta | **havaitsee ja hälyttää** | **havaitsee ja estää** |
| Sijainti | liikenteen kopiosta (SPAN-portti) | liikenteen reitillä (inline) |
| Riski | hyökkäys menee läpi | väärä positiivinen estää oikeaa liikennettä |

| Sijoitus | Kuvaus |
|---|---|
| **NIDS** | verkkopohjainen, valvoo verkkosegmentin liikennettä reaaliajassa. Tyypillinen paikka on **ulkoisen palomuurin sisäpuolella**. |
| **HIDS** | isäntäpohjainen, valvoo yhden koneen lokeja, tiedostoja ja prosesseja |
| **Hajautettu / hybridi** | useita sensoreita ja keskitetty analyysi, esim. **SIEM** |

| Tunnistustapa | Periaate | Vahvuus / heikkous |
|---|---|---|
| **Allekirjoitus** (signature) | vertaa tunnettujen hyökkäysten tunnisteisiin | tarkka tunnetuille / ei näe uusia (0-day) |
| **Anomalia** | oppii normaalin käyttäytymisen ja hälyttää poikkeamista | löytää uusia / enemmän vääriä hälytyksiä |
| **Heuristinen** | sääntöjä epäilyttävästä käyttäytymisestä | välimuoto |

**Väärä positiivinen** (false positive) on hälytys luvallisesta liikenteestä, eli turha hälytys. **Väärä negatiivinen** (false negative) on hyökkäys ilman hälytystä, mikä on vaarallisempi.

Työkaluja: **Snort** ja **Suricata** (avoimen lähdekoodin IDS/IPS, osaavat myös estää), **Zeek**, **Wazuh** (HIDS/SIEM), **Security Onion**.

## Turvaprotokollat

### TLS (HTTPS)

TLS toimii TCP:n päällä ja koostuu alaprotokollista: **Handshake** (neuvottelee algoritmit, tunnistaa palvelimen varmenteella ja sopii istuntoavaimet), **Record** (salaa ja eheyssuojaa datan), **Alert** (virheilmoitukset) ja **Change Cipher Spec** (TLS 1.2). Nykyinen versio on **TLS 1.3**. Versiot SSL ja TLS 1.0–1.1 ovat vanhentuneita.

### IPsec

| Osa | Tehtävä |
|---|---|
| **AH** | eheys ja aitous, ei salausta |
| **ESP** | salaus, eheys ja aitous (käytännössä aina tämä) |
| **IKE** | avainten vaihto ja SA:n neuvottelu |
| **SA** (Security Association) | **yksisuuntainen** sopimus algoritmeista ja avaimista kahden osapuolen välillä, joten yhteyteen tarvitaan kaksi SA:ta |
| Tunnel / Transport mode | koko IP-paketti salataan (VPN-yhdyskäytävät) / vain hyötykuorma |

### VPN

| Tyyppi | Käyttö | Tekniikat |
|---|---|---|
| **Site-to-site** | toimipisteiden verkot yhteen | IPsec |
| **Remote access** | etätyöntekijä yrityksen verkkoon | SSL/TLS-VPN, IPsec, **WireGuard**, OpenVPN |

**Split tunneling** ohjaa vain yrityksen liikenteen VPN:n kautta ja muun suoraan internetiin.

### Kerberos

Windows-toimialueen tunnistusprotokolla. Osapuolet ovat **asiakas**, **palvelu** ja **KDC** (Key Distribution Center = DC), jossa on AS (Authentication Server) ja TGS (Ticket Granting Server). Käyttäjä saa kirjautuessaan TGT-lipun ja sen avulla palvelukohtaiset liput, joten salasanaa ei lähetetä verkossa. Kerberos vaatii **oikean kellonajan** (ero alle 5 min).

## WLAN-tietoturva

| Standardi | Tila |
|---|---|
| WEP | murrettu, **älä käytä** |
| WPA (TKIP) | vanhentunut |
| **WPA2** (AES-CCMP, 802.11i) | yleinen. Personal = PSK-salasana, Enterprise = 802.1X + RADIUS |
| **WPA3** (SAE) | uusin, kestää offline-sanakirjahyökkäyksiä |

**IEEE 802.11i:n toimintavaiheet:**
1. **Löytäminen** (discovery): AP mainostaa tietoturvaominaisuutensa, ja asiakas valitsee
2. **Tunnistus** (authentication): 802.1X/EAP-tunnistus RADIUS-palvelimella tai PSK
3. **Avainten hallinta**: 4-way handshake muodostaa istuntoavaimet
4. **Suojattu tiedonsiirto**: AES-CCMP-salaus ja eheys
5. **Yhteyden purku** (connection termination)

Muita keinoja: erillinen vierasverkko (VLAN), WPS pois päältä ja tukiasemien hallintasalasanojen vaihto. SSID:n piilottaminen ei ole tietoturvaa.

Katso myös: [Hyökkäykset ja haittaohjelmat](Tietoturva/hyokkaykset-ja-haittaohjelmat.md) · [Linux: palomuuri (ufw)](Palvelimet/linux-paketit-palvelut-ja-verkko.md)
