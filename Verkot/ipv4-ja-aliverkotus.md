<!-- tags: verkot, ccna, ipv4, aliverkotus, vlsm, python -->

# IPv4 ja aliverkotus

> Lähde: omat CCNA-muistiinpanot ja laskuharjoitukset (CCNA 1, moduulit 11–12).

IPv4-osoite on 32-bittinen. Siinä on kaksi osaa: **verkko-osa** kertoo, missä verkossa laite on, ja **isäntäosa** yksilöi laitteen verkon sisällä. Aliverkon peite (maski) kertoo, mihin kohtaan raja vedetään.

## Merkinnät

| Symboli / termi | Merkitys |
|---|---|
| `/n` (CIDR, prefix) | verkko-osan bittien määrä, esim. `/24` |
| maski | sama raja pistedesimaalina: verkkobitit ovat 1 ja isäntäbitit 0, esim. `255.255.255.0` |
| `h` | isäntäbittien määrä, `h = 32 − n` |
| verkko-osoite | isäntäbitit kaikki 0, ei anneta laitteelle |
| broadcast | isäntäbitit kaikki 1, viesti kaikille verkon laitteille |
| käytettävät osoitteet | `2ʰ − 2` (verkko- ja broadcast-osoite vähennetään) |

## Binäärimuunnos

Yksi oktetti on 8 bittiä, ja bittien painoarvot ovat:

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|

Esimerkki: `192 = 128 + 64 → 11000000` ja `45 = 32 + 8 + 4 + 1 → 00101101`

**Maskin oktetit kannattaa opetella ulkoa:**

| Bittejä | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Arvo | 128 | 192 | 224 | 240 | 248 | 252 | 254 | 255 |

## Pikataulukko: prefix → osoitteet

| Prefix | Maski | Osoitteita | Käytettäviä | Lohkon koko viimeisessä oktetissa |
|---|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 | 256 |
| /25 | 255.255.255.128 | 128 | 126 | 128 |
| /26 | 255.255.255.192 | 64 | 62 | 64 |
| /27 | 255.255.255.224 | 32 | 30 | 32 |
| /28 | 255.255.255.240 | 16 | 14 | 16 |
| /29 | 255.255.255.248 | 8 | 6 | 8 |
| /30 | 255.255.255.252 | 4 | 2 | 4 (reitittimien välinen linkki) |

## Laskuesimerkki: verkko- ja broadcast-osoite

Osoite on `10.1.2.45 /8`.

```text
Maski:          /8  = 11111111.00000000.00000000.00000000 = 255.0.0.0
Osoite:               00001010.00000001.00000010.00101101 = 10.1.2.45

Verkko-osoite:  pidä verkkobitit, isäntäbitit → 0  = 10.0.0.0
Broadcast:      pidä verkkobitit, isäntäbitit → 1  = 10.255.255.255
Ensimmäinen:    verkko-osoite + 1                   = 10.0.0.1
Viimeinen:      broadcast − 1                       = 10.255.255.254
Käytettäviä:    2²⁴ − 2                             = 16 777 214
```

**Pikatapa:** verkko-osoite saadaan laskemalla osoite **AND** maski bitti bitiltä.

## Aliverkotus (kiinteä koko)

Verkkoa jaetaan lainaamalla bittejä isäntäosasta.

- Aliverkkojen määrä on `2^(lainatut bitit)`
- Isäntiä aliverkossa on `2^(jäljelle jäävät isäntäbitit) − 2`

**Esimerkki:** `192.168.10.0/24` jaetaan neljään aliverkkoon. 2 bittiä lainataan, jolloin prefix on `/26` ja lohko 64.

| Aliverkko | Verkko-osoite | Käytettävät osoitteet | Broadcast |
|---|---|---|---|
| 1 | 192.168.10.0/26 | .1 – .62 | .63 |
| 2 | 192.168.10.64/26 | .65 – .126 | .127 |
| 3 | 192.168.10.128/26 | .129 – .190 | .191 |
| 4 | 192.168.10.192/26 | .193 – .254 | .255 |

## VLSM: vaihtuvanmittainen aliverkon peite

Kun aliverkot tarvitsevat eri määrän osoitteita, jokaiselle annetaan oma prefix.

1. Järjestä tarpeet **suurimmasta pienimpään**
2. Valitse jokaiselle pienin prefix, johon isännät mahtuvat (`2ʰ − 2 ≥ tarve`)
3. Jaa osoitteet peräkkäin, suurin ensin

**Esimerkki:** `192.168.1.0/24`, kun tarpeet ovat LAN-A 100, LAN-B 50 ja LAN-C 20 isäntää sekä reitittimien välinen linkki (2)

| Verkko | Tarve | Prefix | Verkko-osoite | Käytettävät | Broadcast |
|---|---|---|---|---|---|
| LAN-A | 100 | /25 (126) | 192.168.1.0 | .1 – .126 | .127 |
| LAN-B | 50 | /26 (62) | 192.168.1.128 | .129 – .190 | .191 |
| LAN-C | 20 | /27 (30) | 192.168.1.192 | .193 – .222 | .223 |
| WAN-linkki | 2 | /30 (2) | 192.168.1.224 | .225 – .226 | .227 |

## Osoiteluokat ja erikoisosoitteet

| Alue | Käyttö |
|---|---|
| `10.0.0.0/8` | yksityinen (RFC 1918) |
| `172.16.0.0/12` | yksityinen (172.16–172.31) |
| `192.168.0.0/16` | yksityinen |
| `127.0.0.0/8` | loopback, `127.0.0.1` = oma kone |
| `169.254.0.0/16` | APIPA / link-local: kone **ei saanut DHCP:ltä osoitetta** |
| `100.64.0.0/10` | operaattorin CGNAT |
| `224.0.0.0/4` | monilähetys (multicast) |

Vanhat luokat A (/8), B (/16) ja C (/24) näkyvät vielä oppimateriaaleissa. Nykyään käytetään luokatonta CIDR-osoitteistusta.

**Lähetystavat:** unicast (yhdelle), broadcast (kaikille lähiverkossa), multicast (ryhmälle). IPv6:ssa broadcastia ei ole.

## Python: ipaddress-kirjasto

```python
import ipaddress

ip = ipaddress.ip_interface("10.1.2.45/8")
net = ip.network
print(net.network_address, net.broadcast_address, net.netmask)  # 10.0.0.0 10.255.255.255 255.0.0.0
print(net.num_addresses - 2)                                      # 16777214

# Kiinteä aliverkotus: /24 → neljä /26-verkkoa
for s in ipaddress.ip_network("192.168.10.0/24").subnets(new_prefix=26):
    hosts = list(s.hosts())
    print(s, hosts[0], "-", hosts[-1], "bc", s.broadcast_address)
# 192.168.10.0/26 192.168.10.1 - 192.168.10.62 bc 192.168.10.63
# 192.168.10.64/26 192.168.10.65 - 192.168.10.126 bc 192.168.10.127
# 192.168.10.128/26 192.168.10.129 - 192.168.10.190 bc 192.168.10.191
# 192.168.10.192/26 192.168.10.193 - 192.168.10.254 bc 192.168.10.255

print(ipaddress.ip_address("192.168.1.20").is_private)   # True
print(ipaddress.ip_address("169.254.3.7").is_link_local) # True → DHCP ei vastannut
```

VLSM-laskuri:

```python
import ipaddress, math

def vlsm(perusverkko, tarpeet):
    """tarpeet: {nimi: isäntien määrä}. Jakaa suurimmasta pienimpään."""
    vapaa = ipaddress.ip_network(perusverkko).network_address
    for nimi, isannat in sorted(tarpeet.items(), key=lambda kv: -kv[1]):
        h = math.ceil(math.log2(isannat + 2))          # isäntäbitit
        verkko = ipaddress.ip_network(f"{vapaa}/{32 - h}")
        print(f"{nimi:6} {str(verkko):18} {verkko.num_addresses - 2:>3} käytettävää")
        vapaa = verkko.broadcast_address + 1

vlsm("192.168.1.0/24", {"LAN-A": 100, "LAN-B": 50, "LAN-C": 20, "WAN": 2})
# LAN-A  192.168.1.0/25     126 käytettävää
# LAN-B  192.168.1.128/26    62 käytettävää
# LAN-C  192.168.1.192/27    30 käytettävää
# WAN    192.168.1.224/30     2 käytettävää
```

Katso myös: [IPv6-perusteet](Verkot/ipv6-perusteet.md) · [VLAN ja reititys](Verkot/vlan-ja-reititys.md)
