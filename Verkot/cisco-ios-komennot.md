<!-- tags: verkot, ccna, cisco, ios, kytkin, reititin, ssh -->

# Cisco IOS -komennot

> Lähde: oma CCNA-komentotaulukko ja CCNA-muistiinpanot (CCNA 1–2, Packet Tracer -harjoitukset).

Cisco-kytkimiä ja -reitittimiä hallitaan IOS-komentorivillä. Komennot toimivat tilahierarkiassa: kehote kertoo aina, missä tilassa olet. Komennot voi lyhentää (`conf t`, `sh ip int br`), ja `?` näyttää vaihtoehdot.

## Tilat

| Kehote | Tila | Sinne pääsee | Mitä tehdään |
|---|---|---|---|
| `S1>` | User EXEC | kirjautumalla | vain perus-`show`, `ping` |
| `S1#` | Privileged EXEC | `enable` | kaikki `show`, tallennus, `reload` |
| `S1(config)#` | Global configuration | `configure terminal` | koko laitetta koskevat asetukset |
| `S1(config-if)#` | Interface | `interface g0/1` | portin asetukset |
| `S1(config-line)#` | Line | `line console 0` / `line vty 0 15` | konsoli- ja etäyhteydet |
| `S1(config-vlan)#` | VLAN | `vlan 10` | VLANin nimi |

- `exit` palaa yhden tason ylöspäin ja `end` tai **Ctrl+Z** suoraan Privileged EXECiin
- **Ctrl+Shift+6** keskeyttää esimerkiksi väärin kirjoitetun komennon DNS-haun
- `!` aloittaa kommentin
- `no <komento>` poistaa asetuksen

## Perusmääritys (kytkin tai reititin)

```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname S1                       ! laitteen nimi
S1(config)# no ip domain-lookup                    ! väärä komento ei jää odottamaan DNS:ää
S1(config)# enable secret class                    ! salattu enable-salasana
S1(config)# service password-encryption            ! salaa muut selkokieliset salasanat konfiguraatiossa
S1(config)# banner motd #Vain valtuutetuille!#     ! kirjautumisilmoitus

S1(config)# line console 0
S1(config-line)# password cisco
S1(config-line)# login
S1(config-line)# exit

S1(config)# end
S1# copy running-config startup-config             ! TALLENNA! (lyhyesti: copy run start / wr)
```

**Kaksi asetustiedostoa:** `running-config` on RAMissa ja katoaa uudelleenkäynnistyksessä, `startup-config` on NVRAMissa. IOS-käyttöjärjestelmä itse on flash-muistissa.

## SSH-etähallinta (Telnetin tilalle)

```cisco
S1(config)# ip domain-name naumanen.local          ! 1. toimialuenimi (hostname on jo asetettu)
S1(config)# crypto key generate rsa                ! 2. RSA-avaimet
How many bits in the modulus [512]: 2048
S1(config)# ip ssh version 2
S1(config)# username admin secret Vahva!Salasana1  ! 3. paikallinen käyttäjä
S1(config)# line vty 0 15
S1(config-line)# transport input ssh               ! 4. vain SSH, ei Telnetiä
S1(config-line)# login local                       ! tunnistus paikallisilla tunnuksilla
```

## Kytkimen hallinta-IP (SVI)

```cisco
S1(config)# interface vlan 1
S1(config-if)# ip address 192.168.1.2 255.255.255.0
S1(config-if)# no shutdown
S1(config)# ip default-gateway 192.168.1.1         ! jotta kytkintä voi hallita muista verkoista
```

## Kytkinportin asetukset

```cisco
S1(config)# interface FastEthernet 0/1
S1(config-if)# description Yhteys tulostimeen
S1(config-if)# duplex full                         ! kaksisuuntaisuus
S1(config-if)# speed 100
S1(config-if)# mdix auto                           ! tunnistaa suoran tai ristikytketyn kaapelin
S1(config-if)# end

S1(config)# interface range f0/10 - 24             ! monta porttia kerralla
S1(config-if-range)# shutdown                      ! käyttämättömät portit kiinni (tietoturva)
```

## Reitittimen liitännät

```cisco
R1(config)# interface gigabitethernet 0/0/0
R1(config-if)# description Link to LAN 1
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# ipv6 address 2001:db8:acad:1::1/64
R1(config-if)# no shutdown                         ! reitittimen portit ovat oletuksena kiinni!
R1(config-if)# exit

R1(config)# interface serial 0/0/0
R1(config-if)# description Link to R2
R1(config-if)# ip address 209.165.200.225 255.255.255.252
R1(config-if)# no shutdown
```

## Tärkeimmät show-komennot

| Komento | Näyttää |
|---|---|
| `show running-config` | voimassa olevat asetukset |
| `show startup-config` | tallennetut asetukset |
| `show running-config interface g0/0/0` | yhden portin asetukset |
| `show ip interface brief` | **ensimmäinen vianetsintäkomento**: IP-osoitteet ja tilat (up/down) |
| `show ipv6 interface brief` | sama IPv6:lle |
| `show interfaces [id]` | portin tila, virheet, nopeus, duplex |
| `show ip route` | reititystaulu |
| `show mac address-table` | kytkimen MAC-osoitetaulu |
| `show vlan brief` | VLANit ja niiden portit |
| `show version` | IOS-versio, laitteisto, uptime |
| `show flash` | flash-muistin tiedostot |
| `show history` | annetut komennot |
| `show cdp neighbors` | naapurilaitteet (Ciscon oma löytöprotokolla) |
| `show ip ssh` | SSH:n tila |

**Liitännän tila** `show ip interface brief` -tulosteessa:

| Status / Protocol | Tarkoittaa |
|---|---|
| up / up | toimii |
| administratively down / down | `shutdown` päällä, eli anna `no shutdown` |
| down / down | kaapeli irti tai vastapää pois päältä |
| up / down | kerroksen 2 ongelma (kapselointi, kellotus) |

## Ping ja traceroute IOS:ssä

```cisco
R1# ping 192.168.20.10
!!!!!                     ! ! = vastaus saatiin
R1# traceroute 192.168.20.10
```

| Merkki | Merkitys |
|---|---|
| `!` | ICMP echo reply saatiin |
| `.` | aikakatkaisu, vastausta ei tullut |
| `U` | kohde ei ole saavutettavissa (unreachable) |

Ensimmäinen ping epäonnistuu usein (`.!!!!`), koska ARP selvittää ensin MAC-osoitteen.

Katso myös: [VLAN ja reititys](Verkot/vlan-ja-reititys.md) · [OSI- ja TCP/IP-malli](Verkot/osi-ja-tcp-ip-malli.md)
