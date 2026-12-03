<!-- tags: verkot, ccna, tcp, udp, dhcp, dns, nat, arp, portit, python -->

# Verkkoprotokollat ja -palvelut

> Lähde: omat CCNA-muistiinpanot (CCNA 1, moduulit 9 ja 13–15) ja tietoturvan protokollaharjoitus.

Tällä sivulla on protokollat, joiden varassa jokainen verkko toimii: kuljetuskerroksen TCP ja UDP sekä palvelut, jotka antavat koneelle osoitteen (DHCP), selvittävät nimet (DNS) ja MAC-osoitteet (ARP) ja kääntävät osoitteita (NAT).

## TCP vs. UDP

| | TCP | UDP |
|---|---|---|
| Yhteys | yhteydellinen (kättely) | yhteydetön |
| Luotettavuus | kuittaukset, uudelleenlähetys, järjestys | "lähetä ja unohda" |
| Vuonohjaus | ikkunan koko (window) säätelee nopeutta | ei |
| Otsikko | 20 tavua, 10 kenttää | 8 tavua, 4 kenttää |
| Nopeus | hitaampi | nopeampi, pieni viive |
| Käyttö | web, sähköposti, tiedostonsiirto, SSH | DNS, DHCP, VoIP, video, pelit, TFTP |

**Kuljetuskerroksen tehtävät:** yksittäisten keskustelujen seuranta, datan segmentointi ja kokoaminen, sovellusten tunnistaminen porttinumeroilla.

### TCP:n kolmivaiheinen kättely

```text
Asiakas                         Palvelin
   | --- SYN (seq=x) ------------> |
   | <-- SYN-ACK (seq=y, ack=x+1)- |
   | --- ACK (ack=y+1) ----------> |   yhteys auki
   ...
   | --- FIN ---------------------> |   yhteyden purku (FIN/ACK molempiin suuntiin)
```

**Soketti** = IP-osoite + porttinumero, esim. `192.168.1.10:49152 → 93.184.216.34:443`

## Tärkeät porttinumerot

| Portti | Protokolla | Kuljetus | Käyttö |
|---|---|---|---|
| 20/21 | FTP | TCP | tiedostonsiirto (salaamaton) |
| 22 | SSH / SFTP / SCP | TCP | salattu etähallinta ja tiedostonsiirto |
| 23 | Telnet | TCP | salaamaton etähallinta, **älä käytä** |
| 25 | SMTP | TCP | sähköpostin lähetys palvelimelta toiselle |
| 53 | DNS | UDP/TCP | nimipalvelu |
| 67/68 | DHCP | UDP | palvelin / asiakas |
| 69 | TFTP | UDP | kevyt tiedostonsiirto (IOS-imaget) |
| 80 | HTTP | TCP | web |
| 110 / 143 | POP3 / IMAP | TCP | sähköpostin nouto |
| 123 | NTP | UDP | ajan synkronointi |
| 137–139, 445 | NetBIOS / SMB | UDP/TCP | Windows-tiedostojaot, Samba |
| 161/162 | SNMP | UDP | laitteiden valvonta |
| 389 / 636 | LDAP / LDAPS | TCP | hakemistopalvelu (Active Directory) |
| 443 | HTTPS | TCP | salattu web |
| 1433 | MS SQL Server | TCP | tietokanta |
| 3306 | MySQL | TCP | tietokanta |
| 3389 | RDP | TCP | Windowsin etätyöpöytä |
| 5432 | PostgreSQL | TCP | tietokanta |

Porttialueet: **0–1023** tunnetut, **1024–49151** rekisteröidyt, **49152–65535** dynaamiset (asiakkaan lähdeportit).

## ARP: IP-osoitteesta MAC-osoitteeksi

ARP:llä on kaksi tehtävää: IPv4-osoitteen selvittäminen MAC-osoitteeksi ja selvitettyjen osoitteiden säilyttäminen ARP-taulussa (RAM).

1. PC-A haluaa lähettää PC-B:lle samaan verkkoon, mutta ei tiedä B:n MAC-osoitetta
2. A lähettää **ARP-pyynnön broadcastina**: "Kenellä on 192.168.1.20?"
3. B vastaa **unicastina** omalla MAC-osoitteellaan, ja A tallentaa sen ARP-tauluun

Jos kohde on **toisessa verkossa**, A kysyy ARP:llä **oletusyhdyskäytävän** MAC-osoitetta.

```bash
arp -a                # Windows ja Linux: näytä ARP-taulu
ip neigh               # Linux, moderni tapa
```

## DHCP: osoite automaattisesti (DORA)

| Vaihe | Viesti | Suunta |
|---|---|---|
| **D**iscover | "Onko täällä DHCP-palvelinta?" | asiakas → broadcast |
| **O**ffer | "Saat osoitteen 192.168.1.50" | palvelin → asiakas |
| **R**equest | "Otan sen" | asiakas → broadcast |
| **A**cknowledge | "Vahvistettu, laina 8 h" | palvelin → asiakas |

DHCP jakaa IP-osoitteen, maskin, oletusyhdyskäytävän ja DNS-palvelimet **lainana** (lease).

```cisco
R1(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.10
R1(config)# ip dhcp pool LAN10
R1(dhcp-config)# network 192.168.10.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.10.1
R1(dhcp-config)# dns-server 8.8.8.8
R1# show ip dhcp binding
```

```bash
ipconfig /release && ipconfig /renew     # Windows: hae uusi osoite
```

> Osoite `169.254.x.x` tarkoittaa, ettei DHCP vastannut. Tarkista kaapeli, VLAN ja DHCP-palvelin.

## DNS: nimestä IP-osoitteeksi

| Tietue | Sisältö |
|---|---|
| A | nimi → IPv4 |
| AAAA | nimi → IPv6 |
| CNAME | alias toiselle nimelle |
| MX | toimialueen sähköpostipalvelin |
| NS | toimialueen nimipalvelimet |
| PTR | IP → nimi (käänteinen haku) |
| TXT | vapaa teksti (SPF, domainin varmennus) |

Haku etenee näin: selaimen ja käyttöjärjestelmän välimuisti → paikallinen DNS-palvelin → juuripalvelin (`.`) → TLD-palvelin (`.fi`) → toimialueen nimipalvelin.

```bash
nslookup savonia.fi
nslookup -type=mx savonia.fi
ipconfig /flushdns          # Windows: tyhjennä DNS-välimuisti
```

## NAT ja PAT

NAT kääntää yksityiset osoitteet julkisiksi, kun liikenne menee internetiin.

| Tyyppi | Kuvaus |
|---|---|
| Staattinen NAT | yksi sisäinen ↔ yksi julkinen (esim. palvelin) |
| Dynaaminen NAT | sisäiset saavat julkisen osoitteen poolista |
| **PAT** (NAT overload) | **kaikki sisäiset jakavat yhden julkisen osoitteen** ja erotellaan porttinumeroilla. Tämä on kotireitittimen tapa. |

```cisco
R1(config)# access-list 1 permit 192.168.0.0 0.0.255.255
R1(config)# ip nat inside source list 1 interface g0/0/1 overload
R1(config)# interface g0/0/0
R1(config-if)# ip nat inside
R1(config)# interface g0/0/1
R1(config-if)# ip nat outside
R1# show ip nat translations
```

## ICMP

ICMP hoitaa virheilmoitukset ja diagnostiikan: `ping` lähettää *echo request* -viestin ja saa *echo reply* -vastauksen.

`traceroute` (Windowsissa `tracert`) kasvattaa TTL-arvoa yksi kerrallaan. Jokainen reititin, jolla TTL loppuu, palauttaa *time exceeded* -viestin, ja niistä muodostuu reitti.

## Python: portti- ja nimitesti

```python
import socket

# DNS-haku
print(socket.gethostbyname("localhost"))   # 127.0.0.1

# Onko TCP-portti auki? (vain omissa tai luvallisissa kohteissa)
def portti_auki(isanta, portti, aikaraja=1.0):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(aikaraja)
        return s.connect_ex((isanta, portti)) == 0

print(portti_auki("127.0.0.1", 9))          # False (ellei palvelua ole)

# Palvelun oletusportti nimellä
print(socket.getservbyname("https", "tcp"), socket.getservbyname("ssh", "tcp"))   # 443 22
```

Katso myös: [Vianetsinnän komennot](Verkot/vianetsinnan-komennot.md) · [Palomuurit, IDS/IPS ja VPN](Tietoturva/palomuurit-ids-ips-ja-vpn.md)
