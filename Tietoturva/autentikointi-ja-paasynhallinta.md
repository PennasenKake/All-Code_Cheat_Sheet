<!-- tags: tietoturva, autentikointi, mfa, rbac, salaus, hash, pki, python -->

# Autentikointi, pääsynhallinta ja salaus

> Lähde: omat harjoitusvastaukset ja muistiinpanot (Tietoturva 2023: autentikointi, pääsynvalvonta, tietokantaturvallisuus ja kryptografia).

Kuka olet, mitä saat tehdä ja mitä teit? Näihin kysymyksiin vastaavat autentikointi, auktorisointi ja seuranta. Salaus suojaa tiedon silloinkin, kun muut suojaukset pettävät.

## Neljä tietoturvafunktiota

| Funktio | Suomeksi | Kysymys | Esimerkki |
|---|---|---|---|
| **Authentication** | todennus | kuka olet? | salasana + MFA |
| **Authorization** | valtuutus, käyttöoikeudet | mitä saat tehdä? | lukuoikeus kansioon |
| **Access control** | pääsynvalvonta | miten oikeudet pannaan täytäntöön? | NTFS-oikeudet, RBAC |
| **Auditing** | seuranta, kirjanpito | mitä tapahtui? | kirjautumislokit |

Lyhenne **AAA** = Authentication, Authorization, Accounting. Esimerkiksi RADIUS- ja TACACS+-palvelimet toteuttavat sen verkkolaitteille.

## Todennustekijät

| Tekijä | Esimerkki |
|---|---|
| Jotain, mitä **tiedät** | salasana, PIN |
| Jotain, mitä **omistat** | puhelin (Authenticator-sovellus), turva-avain (FIDO2/YubiKey), toimikortti |
| Jotain, mitä **olet** | sormenjälki, kasvot |

**MFA** (monivaiheinen tunnistautuminen) vaatii vähintään kaksi **eri** tekijää. Salasana ja turvakysymys ovat molemmat "tiedät", joten ne eivät muodosta MFA:ta. Kalastelua kestävimmät tavat ovat **passkeyt ja FIDO2-avaimet**.

**Hyvä salasanakäytäntö** (NIST): pituus ennen monimutkaisuutta (salalause, vähintään 12–15 merkkiä), ei pakotettua säännöllistä vaihtoa ilman syytä, vuotaneiden salasanojen esto, salasanamanageri ja MFA.

## Pääsynvalvontamallit

| Malli | Kuka päättää | Ydinominaisuus | Esimerkki |
|---|---|---|---|
| **DAC** (harkinnanvarainen) | resurssin **omistaja** | joustava, omistaja jakaa oikeuksia | Windows NTFS, Linux `chmod` |
| **MAC** (pakotettu) | **järjestelmä** turvaluokitusten mukaan | käyttäjä ei voi muuttaa | sotilasjärjestelmät, SELinux |
| **RBAC** (roolipohjainen) | oikeudet **rooleille**, käyttäjät rooleihin | helppo hallita isossa organisaatiossa | AD-ryhmät, "Myyjä", "Admin" |
| **ABAC** (attribuuttipohjainen) | säännöt **ominaisuuksista** (kuka, mitä, milloin, mistä) | hienojakoisin | "lääkäri voi lukea oman osastonsa potilaita työaikana" |

RBAC voi toteuttaa sekä DAC- että MAC-tyyppisiä käytäntöjä: roolien oikeudet voidaan määrätä keskitetysti (MAC:n tapaan) tai delegoida omistajille.

**Periaatteet:**
- **Vähimmät oikeudet** (least privilege): vain tehtävän vaatimat oikeudet
- **Tehtävien eriyttäminen** (separation of duties): sama henkilö ei sekä hyväksy että maksa
- **Need to know**: tieto vain niille, jotka sitä tarvitsevat
- Erillinen admin-tunnus päivittäiseen käyttöön tarkoitetun tunnuksen lisäksi

## Kryptografian perusteet

| | Symmetrinen | Epäsymmetrinen (julkisen avaimen) |
|---|---|---|
| Avaimet | sama avain salaukseen ja purkuun | avainpari: julkinen + yksityinen |
| Nopeus | nopea | hidas |
| Esimerkit | **AES**, ChaCha20 | **RSA**, ECC (Ed25519) |
| Käyttö | itse datan salaus | avaintenvaihto, digitaaliset allekirjoitukset |

TLS yhdistää molemmat: epäsymmetrisellä menetelmällä sovitaan symmetrinen istuntoavain, jolla data salataan.

**Tiiviste** (hash) on yksisuuntainen "sormenjälki". Sitä ei voi purkaa takaisin, ja pieni muutos syötteessä muuttaa koko tiivisteen. Käyttökohteita ovat eheyden tarkistus (SHA-256) ja salasanojen tallennus.

**Digitaalinen allekirjoitus:** lähettäjä salaa viestin tiivisteen **yksityisellä** avaimellaan, ja vastaanottaja tarkistaa sen **julkisella** avaimella. Tämä takaa eheyden, aitouden ja kiistämättömyyden.

### PKI ja X.509-varmenteet

- **Varmenne** sitoo julkisen avaimen identiteettiin (esim. domainiin)
- **CA** (Certificate Authority) **allekirjoittaa varmenteet** ja takaa niiden aitouden. Selaimet luottavat juuri-CA:ihin.
- Luottamusketju: juuri-CA → välivarmentaja → palvelimen varmenne
- Mitätöinti: CRL / OCSP

## Salasanojen tallennus oikein

Salasanaa **ei koskaan** tallenneta selväkielisenä eikä pelkkänä nopeana tiivisteenä (MD5, SHA-256). Käytä **hidasta, suolattua** salasanatiivistettä: **Argon2**, **bcrypt**, scrypt tai PBKDF2.

```python
import hashlib, hmac, os

def tiivista(salasana: str) -> bytes:
    suola = os.urandom(16)                          # uniikki suola jokaiselle käyttäjälle
    t = hashlib.scrypt(salasana.encode(), salt=suola, n=2**14, r=8, p=1)
    return suola + t                                # tallennetaan suola tiivisteen kanssa

def tarkista(salasana: str, tallennettu: bytes) -> bool:
    suola, t = tallennettu[:16], tallennettu[16:]
    uusi = hashlib.scrypt(salasana.encode(), salt=suola, n=2**14, r=8, p=1)
    return hmac.compare_digest(uusi, t)             # vakioaikainen vertailu

h = tiivista("Kissa!Naumanen2024")
print(tarkista("Kissa!Naumanen2024", h), tarkista("vaara", h))   # True False
print(tiivista("sama") != tiivista("sama"))   # True: suola tekee tiivisteistä erilaiset
```

Tiedoston eheyden tarkistus:

```python
import hashlib
print(hashlib.sha256(b"Hei maailma").hexdigest()[:16])   # 8e33c4d20ba8724e
print(hashlib.sha256(b"Hei maailmA").hexdigest()[:16])   # 0c5b1eb1df813916  ← yksi merkki, täysin eri tiiviste
```

```bash
sha256sum lataus.iso                    # Linux
Get-FileHash lataus.iso -Algorithm SHA256   # PowerShell: vertaa julkaistuun tiivisteeseen
```

## Tietokantojen tietoturva

- Sovelluksella oma tietokantatunnus vähimmin oikeuksin, ei `sa`- tai `root`-tunnusta
- **Parametroidut kyselyt**, ks. [SQL-injektio](Tietoturva/hyokkaykset-ja-haittaohjelmat.md)
- Arkaluonteisten kenttien salaus, varmuuskopioiden salaus
- Tietokantapalvelin ei näy suoraan internetiin (palomuuri, sisäverkko)
- **Päättely** (inference): yhdistelemällä sallittuja koostekyselyjä voi päätellä yksittäisen henkilön tietoja

Katso myös: [Tietoturvan peruskäsitteet](Tietoturva/tietoturvan-peruskasitteet.md) · [PowerShell ja AD](Palvelimet/powershell-ja-active-directory.md)
