<!-- tags: palvelimet, linux, kayttajat, oikeudet, chmod, bash -->

# Linux: käyttäjät, ryhmät ja oikeudet

> Lähde: oma kurssiraportti *Linux-palvelimet* (Palvelimet ja palvelinohjelmat 2).

Linuxissa jokaisella tiedostolla ja hakemistolla on **omistaja**, **ryhmä** ja oikeudet kolmelle taholle. Palvelimen ylläpidossa käyttäjien, ryhmien ja oikeuksien hallinta on päivittäistä työtä: kuka saa lukea, kirjoittaa ja suorittaa mitäkin.

## Käyttäjät ja ryhmät

```bash
sudo useradd -m kayttaja2          # -m luo kotihakemiston /home/kayttaja2
sudo adduser kayttaja3             # Debian/Ubuntu: interaktiivinen, kysyy salasanan
sudo passwd kayttaja2              # aseta tai vaihda salasana
sudo groupadd ryhma1               # uusi ryhmä
sudo usermod -aG ryhma1 kayttaja2  # lisää ryhmään (-a = append, ILMAN sitä muut ryhmät poistuvat!)
sudo usermod -aG sudo eero         # anna sudo-oikeudet
sudo gpasswd -d kayttaja2 ryhma1   # poista ryhmästä
sudo userdel -r kayttaja3          # poista käyttäjä ja kotihakemisto

id kayttaja2                       # käyttäjän UID, GID ja ryhmät
groups eero                        # ryhmät
whoami                             # kuka olen
su - kayttaja2                     # vaihda käyttäjää
cat /etc/passwd                    # kaikki käyttäjät
cat /etc/group                     # kaikki ryhmät
getent group ryhma1                # ryhmän jäsenet
```

> Ryhmämuutokset tulevat voimaan vasta **uudelleenkirjautumisen** jälkeen.

## Oikeuksien lukeminen

```text
$ ls -l /data
drwxrwx--- 2 root ryhma1 4096 maalis 3 12:00 data
│└┬┘└┬┘└┬┘   │    │
│ │  │  │    │    └ ryhmä
│ │  │  │    └ omistaja
│ │  │  └ muut (others)
│ │  └ ryhmä (group)
│ └ omistaja (user)
└ tyyppi: d = hakemisto, - = tiedosto, l = linkki
```

| Oikeus | Tiedostolle | Hakemistolle | Numero |
|---|---|---|---|
| `r` | lukea sisältö | listata tiedostot | 4 |
| `w` | muokata | luoda ja poistaa tiedostoja | 2 |
| `x` | suorittaa ohjelmana | **siirtyä hakemistoon** (`cd`) | 1 |

Numeromuoto lasketaan yhteen jokaiselle taholle: `rwx = 7`, `rw- = 6`, `r-x = 5`, `r-- = 4`

| Numero | Merkkimuoto | Tyypillinen käyttö |
|---|---|---|
| `755` | `rwxr-xr-x` | ohjelmat ja julkiset hakemistot |
| `644` | `rw-r--r--` | tavalliset tiedostot |
| `770` | `rwxrwx---` | ryhmän yhteinen hakemisto |
| `660` | `rw-rw----` | ryhmän yhteinen tiedosto |
| `600` | `rw-------` | yksityinen tiedosto (esim. SSH-avain) |

## Oikeuksien muuttaminen

```bash
chmod 770 /data                 # numeromuoto
chmod g+rwx /data               # lisää ryhmälle rwx
chmod o-rwx /data               # poista muilta kaikki
chmod -R g+rw /data             # -R = rekursiivisesti alihakemistoihin
chmod +x skripti.sh             # tee suoritettavaksi

sudo chown eero tiedosto.txt            # vaihda omistaja
sudo chgrp ryhma1 /data                 # vaihda ryhmä
sudo chown -R www-data:www-data /var/www/sivu   # omistaja:ryhmä rekursiivisesti (Nginx)
```

### Erikoisoikeudet

| Oikeus | Komento | Vaikutus |
|---|---|---|
| **setgid** hakemistossa | `chmod g+s /data` | uudet tiedostot perivät hakemiston ryhmän, mikä on kätevä yhteiskansioissa |
| **sticky bit** | `chmod +t /tmp` | vain tiedoston omistaja voi poistaa sen |
| setuid | `chmod u+s ohjelma` | ohjelma ajetaan omistajan oikeuksin (vältä) |

`umask` määrää uusien tiedostojen oletusoikeudet. Esimerkiksi `umask 022` antaa tiedostoille 644 ja hakemistoille 755.

## Esimerkki: ryhmän yhteinen hakemisto

Tehtävä: ryhmän `ryhma1` jäsenet saavat lukea ja kirjoittaa hakemistoon `/data`. Muut eivät saa.

```bash
sudo mkdir /data
sudo chgrp ryhma1 /data
sudo chmod 2770 /data              # 2 = setgid, 770 = omistaja ja ryhmä rwx, muut ei mitään
echo "testi" | sudo tee /data/testi.txt

# Pikakuvake käyttäjien kotihakemistoihin
sudo ln -s /data /home/kayttaja2/data   # ln -s = symbolinen linkki
sudo ln -s /data /home/kayttaja3/data

ls -ld /data                       # -d näyttää hakemiston itsensä, ei sisältöä
```

## sudo

```bash
sudo komento          # aja yksi komento pääkäyttäjänä
sudo -i               # root-kuori (varoen)
sudo visudo           # muokkaa /etc/sudoers turvallisesti (syntaksitarkistus)
sudo -l               # mitä minulla on oikeus ajaa
```

Periaate: **vähimmät oikeudet**. Älä kirjaudu rootina, vaan käytä `sudo`a ja anna ryhmille vain tarvittavat oikeudet.

## Tiedostot ja hakemistot: pikakomennot

| Komento | Tehtävä |
|---|---|
| `pwd` | missä olen |
| `ls -la` | listaa myös piilotiedostot oikeuksineen |
| `cd /polku`, `cd ..`, `cd ~` | siirry |
| `mkdir -p a/b/c` | luo hakemistopuu |
| `touch tiedosto` | luo tyhjä tiedosto |
| `echo "teksti" > t.txt` / `>>` | kirjoita tiedostoon / lisää perään |
| `cp -r`, `mv`, `rm -r` | kopioi, siirrä, poista |
| `cat`, `less`, `head`, `tail -f` | näytä sisältö / seuraa lokia |
| `nano tiedosto` | muokkaa (Ctrl+O tallenna, Ctrl+X poistu) |
| `find / -name "*.conf"` | etsi |
| `grep -r "teksti" /etc` | etsi sisällöstä |
| `df -h`, `du -sh *` | levytila |
| `clear` / Ctrl+L | tyhjennä näkymä |
| `systemctl poweroff` / `reboot` | sammuta / käynnistä uudelleen |

Katso myös: [Linux: paketit, palvelut ja verkko](Palvelimet/linux-paketit-palvelut-ja-verkko.md) · [Bash Cheat Sheet](Bash/bash_cheat_sheet.md)
