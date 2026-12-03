<!-- tags: palvelimet, linux, apt, systemctl, ufw, samba, ssh, tcpdump -->

# Linux: paketit, palvelut ja verkko

> Lähde: oma kurssiraportti *Linux-palvelimet* (Palvelimet ja palvelinohjelmat 2) ja Tietotekniikkaprojektin asennusohje.

Debian/Ubuntu-palvelimen perustyökalut: ohjelmat asennetaan `apt`:lla, palveluja ohjataan `systemctl`:llä, ja verkko, palomuuri ja tiedostojaot määritetään asetustiedostoissa.

## Paketit (apt)

```bash
sudo apt update                    # päivitä pakettilistat
sudo apt upgrade -y                # asenna päivitykset
sudo apt install nginx samba ufw   # asenna paketteja
sudo apt remove paketti            # poista (asetukset jäävät)
sudo apt purge paketti             # poista asetuksineen
sudo apt autoremove                # siivoa tarpeettomat riippuvuudet
apt list --installed | grep nginx  # onko asennettu
apt search hakusana
```

## Palvelut (systemd)

```bash
sudo systemctl status nginx        # tila ja viimeiset lokirivit
sudo systemctl start nginx         # käynnistä nyt
sudo systemctl stop nginx
sudo systemctl restart nginx       # sammuta ja käynnistä
sudo systemctl reload nginx        # lataa asetukset ilman katkoa
sudo systemctl enable nginx        # käynnisty automaattisesti bootissa
sudo systemctl enable --now ufw    # enable ja start yhdellä
systemctl list-units --type=service --state=running

journalctl -u nginx -f             # palvelun loki reaaliajassa
journalctl -p err -b               # tämän käynnistyksen virheet
sudo tail -f /var/log/nginx/error.log
```

## Verkon asetukset

**Debian, `/etc/network/interfaces`** (staattinen osoite Host-only-verkkokortille):

```ini
auto enp0s8
iface enp0s8 inet static
    address 192.168.200.10
    netmask 255.255.255.0
    network 192.168.200.0
    broadcast 192.168.200.255
    gateway 192.168.200.1
```

```bash
sudo systemctl restart networking.service
```

**Ubuntu, Netplan `/etc/netplan/01-netcfg.yaml`:**

```yaml
network:
  version: 2
  ethernets:
    enp0s8:
      addresses: [192.168.200.10/24]
      routes:
        - to: default
          via: 192.168.200.1
      nameservers:
        addresses: [1.1.1.1, 8.8.8.8]
```

```bash
sudo netplan apply
ip a; ip r                          # tarkista osoite ja reitit
```

### VirtualBoxin verkkokortit

| Tyyppi | Käyttö |
|---|---|
| **NAT** | VM pääsee internetiin, mutta isäntä ei näe VM:ää. SSH onnistuu **porttiohjauksella**, esim. Host 5555 → Guest 22. |
| **Host-only** | isäntä ja VM näkevät toisensa yksityisessä verkossa, ei internetiä. Liikenne ei kulje ulkoisen palomuurin kautta. |
| **Bridged** | VM saa osoitteen samasta verkosta kuin isäntä |
| **Internal** | vain VM:t keskenään |

## SSH

```bash
sudo apt install openssh-server
ssh eero@192.168.200.10                 # yhdistä
ssh -p 5555 eero@127.0.0.1              # NAT-porttiohjauksen kautta
scp tiedosto.txt eero@192.168.200.10:/data/     # kopioi palvelimelle

# Avaintunnistus (turvallisempi kuin salasana)
ssh-keygen -t ed25519
ssh-copy-id eero@192.168.200.10
```

Kovennus tiedostossa `/etc/ssh/sshd_config`: `PermitRootLogin no` ja `PasswordAuthentication no` (kun avaimet toimivat). Tämän jälkeen `sudo systemctl restart ssh`.

Windowsista: PuTTY (SSH) ja WinSCP (tiedostot graafisesti), tai `ssh` suoraan PowerShellistä.

## Palomuuri (ufw)

Periaate: **kaikki saapuva kielletty, sallitaan vain tarvittava.**

```bash
sudo apt install ufw
sudo ufw default deny incoming       # oletuksena estä saapuva
sudo ufw default allow outgoing      # salli lähtevä
sudo ufw allow OpenSSH               # TÄRKEÄ ennen enablea, muuten SSH-yhteys katkeaa!
sudo ufw allow Samba                 # 137,138/udp ja 139,445/tcp
sudo ufw allow 'Nginx Full'          # 80 ja 443
sudo ufw allow from 192.168.200.0/24 to any port 22   # vain tietystä verkosta
sudo ufw enable

sudo ufw status numbered             # säännöt numeroituina
sudo ufw delete 3                    # poista sääntö numerolla
sudo ufw deny http                   # testaa: estä HTTP ja kokeile selaimella
sudo ufw app list                    # valmiit sovellusprofiilit
```

> **Yleinen virhe:** `ufw default allow incoming` + `ufw deny outgoing` on väärinpäin. Se avaa kaikki portit sisään ja katkaisee palvelimen omat yhteydet ulos (päivitykset, DNS).

## Samba: Windows-yhteensopiva tiedostojako

```bash
sudo apt install samba
sudo nano /etc/samba/smb.conf
```

```ini
[public]
   path = /data
   browseable = yes
   writable = yes
   guest ok = no
   valid users = @ryhma1        ; @ = ryhmä
   create mask = 0660           ; uudet tiedostot rw-rw----
   directory mask = 0770        ; uudet hakemistot rwxrwx---
```

```bash
testparm                              # tarkista smb.conf-syntaksi
sudo smbpasswd -a kayttaja2           # Samballa on OMAT salasanat Linux-salasanasta erillään
sudo systemctl restart smbd
```

Windowsista: Resurssienhallinnan osoiteriville `\\192.168.200.10\public`, tai *Tämä tietokone → Lisää verkkosijainti*. Komentoriviltä: `net use Z: \\192.168.200.10\public /user:kayttaja2`.

## Verkkoliikenteen kaappaus (tcpdump)

```bash
sudo apt install tcpdump
sudo tcpdump -D                                  # liitännät
sudo tcpdump -i enp0s8 -c 5 -v                   # 5 pakettia yksityiskohtaisesti
sudo tcpdump -i any -n port 80                   # vain HTTP, ei nimiä (-n)
sudo tcpdump -i enp0s8 -w /data/demo.pcap        # tallenna (Ctrl+C lopettaa)
sudo tcpdump -r /data/demo.pcap | less           # lue tallenne
sudo tcpdump -tttt -r /data/demo.pcap > demo.txt # aikaleimat ihmisen luettavaksi
```

`.pcap`-tiedoston voi avata myös Wiresharkissa graafisesti.

Katso myös: [Nginx-verkkopalvelin](Palvelimet/nginx-verkkopalvelin.md) · [Linux: käyttäjät ja oikeudet](Palvelimet/linux-kayttajat-ja-oikeudet.md)
