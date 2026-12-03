<!-- tags: verkot, vianetsinta, windows, linux, powershell, helpdesk -->

# Verkon vianetsinnän komennot

> Lähde: omat CCNA- ja palvelinkurssien muistiinpanot sekä käyttötuen käytännöt.

Käyttötuessa kuulee usein, ettei verkko toimi. Alla on komennot Windowsille, Linuxille ja PowerShellille sekä järjestys, jossa ongelma rajataan nopeimmin.

## Vianetsinnän järjestys

1. **Onko koneella IP-osoite?** `ipconfig` / `ip a`
   - `169.254.x.x` → DHCP ei vastaa (kaapeli, Wi-Fi tai VLAN)
2. **Vastaako oma kone?** `ping 127.0.0.1` (TCP/IP-pino toimii)
3. **Vastaako oletusyhdyskäytävä?** `ping 192.168.1.1` (lähiverkko toimii)
4. **Vastaako internet IP-osoitteella?** `ping 8.8.8.8` (reititys toimii)
5. **Toimiiko nimipalvelu?** `nslookup google.com`
   - IP toimii mutta nimi ei → **DNS-ongelma**
6. **Missä kohtaa reitti katkeaa?** `tracert` / `traceroute`
7. **Onko palvelun portti auki?** `Test-NetConnection palvelin -Port 443`

## Komennot rinnakkain

| Tehtävä | Windows (cmd) | PowerShell | Linux |
|---|---|---|---|
| IP-asetukset | `ipconfig /all` | `Get-NetIPConfiguration` | `ip a`, `ip r` |
| Uusi DHCP-osoite | `ipconfig /release` + `/renew` | – | `sudo dhclient -r && sudo dhclient` |
| DNS-välimuistin tyhjennys | `ipconfig /flushdns` | `Clear-DnsClientCache` | `resolvectl flush-caches` |
| Ping | `ping -t 8.8.8.8` (jatkuva) | `Test-Connection 8.8.8.8` | `ping -c 4 8.8.8.8` |
| Reitti | `tracert 8.8.8.8` | `Test-NetConnection 8.8.8.8 -TraceRoute` | `traceroute 8.8.8.8` |
| Yhdistelmä ping + tracert | `pathping 8.8.8.8` | – | `mtr 8.8.8.8` |
| Nimikysely | `nslookup nimi` | `Resolve-DnsName nimi` | `dig nimi`, `nslookup nimi` |
| Portin testaus | – | `Test-NetConnection nimi -Port 3389` | `nc -zv nimi 22` |
| Avoimet yhteydet | `netstat -ano` | `Get-NetTCPConnection` | `ss -tulpn` |
| ARP-taulu | `arp -a` | `Get-NetNeighbor` | `ip neigh` |
| Reititystaulu | `route print` | `Get-NetRoute` | `ip route` |
| Koneen nimi | `hostname` | `$env:COMPUTERNAME` | `hostname` |
| Verkkokortit | `netsh interface show interface` | `Get-NetAdapter` | `ip link` |
| Wi-Fi-tiedot | `netsh wlan show interfaces` | – | `nmcli dev wifi` |

## Windows: toimialue ja käyttäjä

| Tehtävä | Komento |
|---|---|
| Kuka olen ja missä ryhmissä | `whoami /groups` |
| Ryhmäkäytäntöjen päivitys | `gpupdate /force` |
| Mitkä GPO:t koskevat minua | `gpresult /r` (raportti: `gpresult /h raportti.html`) |
| Onko kone yhteydessä toimialueeseen | `nltest /sc_verify:korhoneneero.local` |
| Kirjautumispalvelin | `echo %LOGONSERVER%` |
| Verkkoasemat | `net use` (yhdistä: `net use H: \\palvelin\jako`) |
| Etätyöpöytä | `mstsc /v:palvelin` |
| Tietokoneen tiedot | `systeminfo` |

## Esimerkki: "netti ei toimi"

```text
C:\> ipconfig
   IPv4 Address . . . : 169.254.12.7      ← APIPA → DHCP ei vastannut
   Default Gateway . . :                   ← tyhjä

→ Tarkista kaapeli/Wi-Fi → ipconfig /release → ipconfig /renew
→ Edelleen 169.254 → vika DHCP:ssä tai kytkinportin VLANissa → eskaloi verkkotiimille
```

```text
C:\> ping 8.8.8.8          → Reply from 8.8.8.8 ...      ← internet toimii
C:\> ping google.com       → could not find host          ← DNS-vika
→ ipconfig /all: tarkista DNS-palvelimet → ipconfig /flushdns
```

## Python: pikadiagnostiikka

```python
import socket, subprocess, platform

def ping(isanta):
    lippu = "-n" if platform.system() == "Windows" else "-c"
    try:
        return subprocess.run(["ping", lippu, "1", isanta],
                              capture_output=True, timeout=5).returncode == 0
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False

def dns_ok(nimi):
    try:
        socket.gethostbyname(nimi)
        return True
    except socket.gaierror:
        return False

tarkistukset = [
    ("Oma kone", ping("127.0.0.1")),
    ("Yhdyskäytävä", ping("192.168.1.1")),      # vaihda oman verkon osoitteeksi
    ("Internet (IP)", ping("8.8.8.8")),
    ("DNS", dns_ok("google.com")),
]
for nimi, ok in tarkistukset:
    print(f"{nimi:15} {'OK' if ok else 'VIKA'}")
```

Katso myös: [Verkkoprotokollat ja -palvelut](Verkot/verkkoprotokollat-ja-palvelut.md) · [Windows Server ja Active Directory](Palvelimet/windows-server-ja-active-directory.md)
