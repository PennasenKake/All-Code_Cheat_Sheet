<!-- tags: verkot, ccna, ipv6 -->

# IPv6-perusteet

> Lähde: omat CCNA-muistiinpanot (CCNA 1, moduulit 12–13).

IPv6-osoite on 128-bittinen, joten osoitteita riittää käytännössä rajattomasti, eikä NAT:ia tarvita. Osoite kirjoitetaan kahdeksana 16-bittisenä heksadesimaaliryhmänä (hekstettinä) kaksoispisteillä erotettuna.

## Osoitteen lyhentäminen

```text
Täysi muoto:     2001:0db8:0000:0000:0000:ff00:0042:8329
Sääntö 1:        poista johtavat nollat jokaisesta ryhmästä
                 2001:db8:0:0:0:ff00:42:8329
Sääntö 2:        korvaa YKSI peräkkäisten nollaryhmien jono merkinnällä ::
                 2001:db8::ff00:42:8329
```

> `::` saa esiintyä osoitteessa **vain kerran**, muuten osoitteen pituutta ei voisi päätellä.

## Osoitteen rakenne (/64)

```text
| 48 bittiä          | 16 bittiä  | 64 bittiä                   |
| Global routing pfx | Subnet ID  | Interface ID (isäntäosa)    |
| 2001:db8:acad      | :1         | ::1                         |
```

Useimpien IPv6-aliverkkojen prefix on `/64`.

## Osoitetyypit

| Tyyppi | Alkaa | Käyttö |
|---|---|---|
| **GUA**, globaali unicast | `2000::/3` (2xxx, 3xxx) | julkinen, reititettävä internetissä |
| **LLA**, link-local | `fe80::/10` | vain linkin sisällä; **jokaisella IPv6-liitännällä on aina oma LLA**, ja reititin käyttää sitä seuraavana hyppynä |
| **ULA**, unique local | `fc00::/7` (käytännössä `fd`) | yksityinen, vastaa IPv4:n 10.x/192.168.x-osoitteita |
| Loopback | `::1/128` | oma kone |
| Määrittelemätön | `::/128` | "ei osoitetta vielä" |
| Multicast | `ff00::/8` | `ff02::1` = kaikki solmut, `ff02::2` = kaikki reitittimet |

IPv6:ssa **ei ole broadcastia**. Sen tehtävät hoitaa multicast.

## Osoitteen saaminen

| Tapa | Miten |
|---|---|
| Staattinen | asetetaan käsin, esim. `ipv6 address 2001:db8:acad:1::1/64` |
| **SLAAC** | laite muodostaa osoitteensa itse reitittimen RA-viestin prefixistä |
| SLAAC + tilaton DHCPv6 | osoite SLAACilla, muut tiedot (DNS) DHCPv6:sta |
| Tilallinen DHCPv6 | DHCPv6-palvelin jakaa osoitteen kuten IPv4:ssä |

**EUI-64** muodostaa Interface ID:n MAC-osoitteesta: MAC jaetaan kahtia, keskelle lisätään `fffe` ja 7. bitti käännetään. Monet käyttöjärjestelmät käyttävät yksityisyyssyistä satunnaista ID:tä.

## NDP korvaa ARPin

ICMPv6:n Neighbor Discovery -viestit:

| Viesti | Tehtävä |
|---|---|
| RS, Router Solicitation | isäntä kysyy: "onko täällä reitittimiä?" |
| RA, Router Advertisement | reititin kertoo prefixin, oletusyhdyskäytävän ja osoitteen saantitavan |
| NS, Neighbor Solicitation | kenen on tämä IPv6-osoite? (vastaa ARP-pyyntöä; lähetetään monilähetyksenä) |
| NA, Neighbor Advertisement | vastaus, joka sisältää MAC-osoitteen |

## Siirtymämekanismit

- **Dual stack:** laitteessa on sekä IPv4 ja IPv6 (yleisin). Vain dual stack käyttää alkuperäistä IPv6-yhteyttä.
- **Tunnelointi:** IPv6-paketit kuljetetaan IPv4-verkon yli
- **NAT64:** muunnos IPv6:n ja IPv4:n välillä

## Cisco IOS

```cisco
R1(config)# ipv6 unicast-routing            ! reititin reitittää IPv6:ta ja lähettää RA:ita
R1(config)# interface g0/0/0
R1(config-if)# ipv6 address 2001:db8:acad:1::1/64
R1(config-if)# ipv6 address fe80::1 link-local
R1(config-if)# no shutdown
R1# show ipv6 interface brief
R1# show ipv6 route
```

## Python

```python
import ipaddress

a = ipaddress.ip_address("2001:0db8:0000:0000:0000:ff00:0042:8329")
print(a.compressed)   # 2001:db8::ff00:42:8329
print(a.exploded)     # 2001:0db8:0000:0000:0000:ff00:0042:8329
print(ipaddress.ip_address("fe80::1").is_link_local)        # True
print(ipaddress.ip_network("2001:db8:acad::/48").num_addresses == 2**80)  # True
```

Katso myös: [IPv4 ja aliverkotus](Verkot/ipv4-ja-aliverkotus.md) · [Cisco IOS -komennot](Verkot/cisco-ios-komennot.md)
