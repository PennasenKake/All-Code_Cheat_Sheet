<!-- tags: verkot, ccna, vlan, reititys, cisco -->

# VLAN ja reititys

> Lähde: omat CCNA-muistiinpanot (CCNA 2, Switching, Routing and Wireless Essentials) ja tietoturvan protokollaharjoitus.

**VLAN** jakaa yhden fyysisen kytkimen useaksi loogiseksi lähiverkoksi. Esimerkiksi hallinto, myynti ja tuotanto saavat kukin oman broadcast-alueensa. VLANien välinen liikenne kulkee aina **reitittimen tai L3-kytkimen** kautta, ja siellä sitä voidaan myös rajoittaa.

## Miksi VLANit?

- **Tietoturva:** tuotannon kone ei näe hallinnon liikennettä
- **Suorituskyky:** broadcastit pysyvät oman VLANin sisällä
- **Hallittavuus:** ryhmitellään toiminnon mukaan, ei fyysisen sijainnin

## Porttityypit

| Tyyppi | Kuljettaa | Käyttö |
|---|---|---|
| **Access** | yhden VLANin, ilman tagia | päätelaitteet |
| **Trunk** | useita VLANeja, **802.1Q-tagilla** | kytkin–kytkin, kytkin–reititin |
| **Native VLAN** | trunkissa ilman tagia kulkeva VLAN | oletuksena VLAN 1. Vaihda käyttämättömäksi tietoturvasyistä. |

## VLANien luonti ja portit

```cisco
S1(config)# vlan 10
S1(config-vlan)# name Hallinto
S1(config-vlan)# vlan 20
S1(config-vlan)# name Myynti
S1(config-vlan)# vlan 99
S1(config-vlan)# name Hallintaverkko
S1(config-vlan)# exit

S1(config)# interface range f0/1 - 10
S1(config-if-range)# switchport mode access
S1(config-if-range)# switchport access vlan 10

S1(config)# interface g0/1
S1(config-if)# switchport mode trunk
S1(config-if)# switchport trunk native vlan 99
S1(config-if)# switchport trunk allowed vlan 10,20,99

S1# show vlan brief
S1# show interfaces trunk
```

## VLANien välinen reititys: router-on-a-stick

Yksi reitittimen fyysinen portti jaetaan **aliliitännöiksi**, yksi jokaista VLANia kohden. Kunkin aliliitännän IP-osoite on sen VLANin oletusyhdyskäytävä.

```cisco
R1(config)# interface g0/0/1.10
R1(config-subif)# encapsulation dot1Q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0
R1(config)# interface g0/0/1.20
R1(config-subif)# encapsulation dot1Q 20
R1(config-subif)# ip address 192.168.20.1 255.255.255.0
R1(config)# interface g0/0/1
R1(config-if)# no shutdown                ! fyysinen portti päälle, aliliitännät seuraavat
```

Kytkimen portin reitittimen suuntaan pitää olla **trunk**.

Suuremmissa verkoissa käytetään **L3-kytkintä**: `ip routing` ja jokaiselle VLANille SVI eli `interface vlan 10` + IP-osoite.

## Reititystaulu

Reititin valitsee reitin näin:
1. **Pisin täsmäävä prefix** (longest match) voittaa: `/27` on tarkempi kuin `/24`
2. Saman prefixin reiteistä valitaan pienin **hallinnollinen etäisyys** (AD)
3. Sen jälkeen pienin **metriikka**

| Lähde | Koodi `show ip route` | AD |
|---|---|---|
| Suoraan kytketty | C | 0 |
| Paikallinen liitäntä | L | 0 |
| Staattinen | S | 1 |
| EIGRP | D | 90 |
| OSPF | O | 110 |
| RIP | R | 120 |

### Esimerkki: reitin valinta AND-operaatiolla

Paketin kohde on `10.69.11.209`, ja reititystaulussa on kaksi riviä:

| Reittiosoite | Maski | Liitäntä |
|---|---|---|
| 10.69.11.64 | /30 (255.255.255.252) | Eth 1 |
| 10.69.11.192 | /27 (255.255.255.224) | Eth 2 |

```text
Viimeinen oktetti: 209 = 11010001

Rivi 1:  11010001 AND 11111100 = 11010000 = 208  → 10.69.11.208 ≠ 10.69.11.64   ei täsmää
Rivi 2:  11010001 AND 11100000 = 11000000 = 192  → 10.69.11.192 = 10.69.11.192  täsmää → Eth 2
```

## Staattinen reititys

```cisco
! ip route <kohdeverkko> <maski> <seuraava-hyppy TAI lähtöliitäntä>
R1(config)# ip route 192.168.30.0 255.255.255.0 10.0.0.2
R1(config)# ip route 0.0.0.0 0.0.0.0 209.165.200.226        ! oletusreitti ("gateway of last resort")
R1(config)# ipv6 route ::/0 2001:db8:acad:3::2              ! IPv6-oletusreitti
R1# show ip route static
```

| Staattinen | Dynaaminen (OSPF, EIGRP) |
|---|---|
| ylläpidetään käsin | reitittimet oppivat reitit toisiltaan |
| ei kuormita CPU:ta tai linkkejä | mukautuu automaattisesti vikoihin |
| hyvä pieniin verkkoihin, oletusreitiksi ja varareitiksi | välttämätön isoissa verkoissa |
| turvallinen, ei mainostuksia | vaatii laskentaa ja protokollaliikennettä |

## Muuta CCNA 2:sta lyhyesti

| Aihe | Ydinasia |
|---|---|
| **STP** (Spanning Tree) | estää silmukat redundanttien kytkinlinkkien välillä sulkemalla tarvittavat portit |
| **EtherChannel** | niputtaa useita fyysisiä linkkejä yhdeksi loogiseksi (LACP/PAgP) |
| **DHCP-relay** | `ip helper-address <palvelin>` välittää DHCP-pyynnöt toiseen verkkoon |
| **FHRP / HSRP** | kaksi reititintä jakaa virtuaalisen oletusyhdyskäytävän, jos toinen kaatuu |
| **Port security** | rajoittaa portin sallitut MAC-osoitteet (`switchport port-security`) |
| **WLAN** | tukiasema (AP) ja WLC-ohjain, SSID, WPA2/WPA3 |

Katso myös: [Cisco IOS -komennot](Verkot/cisco-ios-komennot.md) · [IPv4 ja aliverkotus](Verkot/ipv4-ja-aliverkotus.md)
