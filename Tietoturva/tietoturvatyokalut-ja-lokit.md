<!-- tags: tietoturva, wireshark, nmap, lokit, siem, python -->

# Tietoturvatyökalut ja lokit

> Lähde: omat muistiinpanot (CyberOps Associate: Wireshark-labrat, Linux-palvelinkurssin tcpdump-harjoitus) ja valvomotyön käytännöt.

Puolustaja tarvitsee kolmea asiaa: **näkyvyyttä** (mitä verkossa liikkuu), **inventaarion** (mitä laitteita ja palveluja on) ja **lokit** (mitä tapahtui). Alla ovat yleisimmät työkalut ja suodattimet.

> Käytä skannaus- ja kaappaustyökaluja **vain omissa tai luvallisesti testattavissa** verkoissa. Luvaton skannaus voi olla rikos.

## Wireshark

Graafinen pakettianalysaattori. Avaa kaappaus suoraan tai `.pcap`-tiedosto, joka on kaapattu esimerkiksi `tcpdump`illa.

| Näyttösuodatin | Näyttää |
|---|---|
| `ip.addr == 192.168.1.10` | kaikki liikenne koneelle tai koneelta |
| `ip.src == 10.0.0.5 && tcp.port == 443` | yhdistelmä |
| `http` / `dns` / `dhcp` / `arp` / `icmp` | protokolla |
| `http.request.method == "POST"` | lomakelähetykset (salaamaton HTTP näyttää salasanat!) |
| `dns.qry.name contains "savonia"` | DNS-kyselyt |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | yhteyksien avaukset (paljon = skannaus tai SYN-tulva?) |
| `tcp.analysis.retransmission` | uudelleenlähetykset (verkko-ongelma) |
| `!(arp or dns)` | piilota taustakohina |

Hyödyllisiä toimintoja: *Follow → TCP Stream* (koko keskustelu), *Statistics → Conversations* (kuka puhuu kenelle) ja *Statistics → Protocol Hierarchy*.

## Nmap: verkon inventaario

```bash
nmap -sn 192.168.200.0/24          # mitkä koneet ovat päällä (ping sweep)
nmap 192.168.200.10                # 1000 yleisintä TCP-porttia
nmap -p 22,80,443,445 192.168.200.10
nmap -sV 192.168.200.10            # palvelujen versiot (päivitystarve?)
nmap -p- 192.168.200.10            # kaikki 65 535 porttia
```

Käyttötarkoitus on omien palvelimien tarkistus: ovatko **vain tarkoitetut portit** auki palomuurimuutoksen jälkeen?

## Paikalliset yhteydet ja prosessit

| Tehtävä | Linux | Windows |
|---|---|---|
| Kuuntelevat portit ja ohjelmat | `sudo ss -tulpn` | `netstat -ano` + `tasklist /FI "PID eq 1234"` |
| Avoimet yhteydet | `ss -tunap` | `Get-NetTCPConnection -State Established` |
| Prosessit | `ps aux`, `top` | `Get-Process`, Tehtävienhallinta |
| Käynnistyvät ohjelmat | `systemctl list-unit-files --state=enabled` | `Get-CimInstance Win32_StartupCommand` |
| Ajastetut tehtävät | `crontab -l`, `/etc/cron.*` | `Get-ScheduledTask` |

## Lokit

### Windows Event Log

*Tapahtumienvalvonta* (`eventvwr.msc`) → Windows Logs → **Security**

| Event ID | Tapahtuma |
|---|---|
| **4624** | onnistunut kirjautuminen |
| **4625** | **epäonnistunut kirjautuminen** (paljon peräkkäin = väsytyshyökkäys) |
| **4740** | **tili lukittui** |
| 4720 / 4726 | käyttäjä luotu / poistettu |
| 4728 / 4732 | lisätty globaaliin / paikalliseen ryhmään |
| 4672 | kirjautuminen admin-oikeuksin |
| 1102 | **lokit tyhjennettiin** (epäilyttävää) |

```powershell
# Viimeisimmät epäonnistuneet kirjautumiset
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 20 |
  Select TimeCreated, @{n='Kayttaja';e={$_.Properties[5].Value}}

# Mistä koneesta tili lukittiin (DC:llä)
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4740} -MaxEvents 5 |
  Select TimeCreated, @{n='Tili';e={$_.Properties[0].Value}}, @{n='Kone';e={$_.Properties[1].Value}}
```

### Linux

| Loki | Sisältö |
|---|---|
| `/var/log/auth.log` (Debian/Ubuntu), `/var/log/secure` (RHEL) | kirjautumiset, sudo, SSH |
| `/var/log/syslog` | yleinen järjestelmäloki |
| `/var/log/nginx/access.log`, `error.log` | verkkopalvelin |
| `journalctl` | systemd-loki kaikesta |

```bash
sudo grep "Failed password" /var/log/auth.log | tail
sudo journalctl -u ssh --since "1 hour ago"
last -n 10                 # viimeisimmät kirjautumiset
lastb | head               # epäonnistuneet (sudo)
```

**Fail2ban** estää automaattisesti IP-osoitteet, joista tulee toistuvia epäonnistuneita kirjautumisia.

### SIEM

**SIEM** kerää lokit keskitetysti eri lähteistä, yhdistää tapahtumia (korrelaatio) ja hälyttää. Esimerkkejä ovat Microsoft Sentinel, Splunk, Elastic ja Wazuh. **SOC** on tiimi, joka valvoo SIEM-hälytyksiä ympäri vuorokauden.

## Python: väsytyshyökkäyksen tunnistus lokista

```python
import re
from collections import Counter

loki = """\
Mar  3 12:00:01 papa2 sshd[811]: Failed password for root from 203.0.113.5 port 50122 ssh2
Mar  3 12:00:03 papa2 sshd[811]: Failed password for root from 203.0.113.5 port 50124 ssh2
Mar  3 12:00:05 papa2 sshd[811]: Failed password for invalid user admin from 203.0.113.5 port 50130 ssh2
Mar  3 12:01:10 papa2 sshd[902]: Accepted publickey for eero from 192.168.200.1 port 53000 ssh2
Mar  3 12:02:00 papa2 sshd[911]: Failed password for eero from 192.168.200.1 port 53010 ssh2
"""

malli = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\S+)")
epaonnistuneet = Counter(ip for _, ip in malli.findall(loki))

KYNNYS = 3
for ip, maara in epaonnistuneet.most_common():
    merkinta = "  ← EPÄILYTTÄVÄ" if maara >= KYNNYS else ""
    print(f"{ip:15} {maara}{merkinta}")
# 203.0.113.5     3  ← EPÄILYTTÄVÄ
# 192.168.200.1   1
```

Katso myös: [Palomuurit, IDS/IPS ja VPN](Tietoturva/palomuurit-ids-ips-ja-vpn.md) · [Linux: tcpdump](Palvelimet/linux-paketit-palvelut-ja-verkko.md) · [Verkon vianetsinnän komennot](Verkot/vianetsinnan-komennot.md)
