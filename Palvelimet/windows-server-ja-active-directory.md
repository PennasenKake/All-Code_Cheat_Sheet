<!-- tags: palvelimet, windows-server, active-directory, ad, ntfs, iis, wsus -->

# Windows Server ja Active Directory

> Lähde: oma kurssiraportti *Windows-palvelimet* (Palvelimet ja palvelinohjelmat 1), jossa skenaariona oli Naumasen konepajan toimialue `korhoneneero.local`.

**Active Directory (AD)** on Windows-ympäristön keskitetty hakemistopalvelu. Siinä ovat käyttäjät, ryhmät ja tietokoneet, ja sen kautta hallitaan kirjautumista, oikeuksia ja ryhmäkäytäntöjä koko organisaatiossa.

## Käsitteet

| Käsite | Selitys |
|---|---|
| **AD DS** | Active Directory Domain Services, palvelinrooli joka tekee palvelimesta toimialueen ohjauskoneen |
| **Toimialue (domain)** | hallintaraja, esim. `korhoneneero.local` |
| **Metsä (forest) / puu** | yhden tai useamman toimialueen kokonaisuus. Ensimmäinen DC luo uuden metsän (*Add a new forest*). |
| **DC**, Domain Controller | palvelin, jossa AD-tietokanta on ja joka hoitaa kirjautumiset |
| **RODC** | Read-Only DC, vain luku -kopio esim. sivutoimipisteeseen |
| **OU**, Organizational Unit | kansio käyttäjien ja koneiden **ryhmittelyyn ja GPO:iden kohdistamiseen** |
| **Ryhmä (group)** | **oikeuksien antamiseen**: suojausryhmä (security) tai jakeluryhmä (distribution) |
| **Security principal** | käyttäjä, ryhmä tai kone, jolle voidaan antaa oikeuksia |
| **UPN** | kirjautumisnimi muodossa `john.doe@korhoneneero.local` |
| **NetBIOS-nimi** | lyhyt toimialuenimi, esim. `KORHONENEERO\john.doe` |
| **GPO** | ryhmäkäytäntö, ks. [Ryhmäkäytännöt](Palvelimet/ryhmakaytannot-gpo.md) |

> **OU vs. ryhmä:** OU:hun linkitetään **GPO:t**, ryhmille annetaan **käyttöoikeudet** kansioihin ja resursseihin. Käyttäjä voi olla vain yhdessä OU:ssa, mutta monessa ryhmässä.

## Toimialueen pystytys

1. Anna palvelimelle **staattinen IP-osoite** ja aseta DNS-palvelimeksi palvelin itse
2. *Server Manager → Manage → Add Roles and Features → Active Directory Domain Services*
3. *Promote this server to a domain controller → Add a new forest* → toimialuenimi
4. Asenna samalla **DNS**, sillä AD ei toimi ilman sitä. Tallenna DSRM-salasana talteen.
5. Käynnistä uudelleen ja kirjaudu nimellä `KORHONENEERO\Administrator`

PowerShellillä:

```powershell
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
Install-ADDSForest -DomainName "korhoneneero.local" -InstallDns
```

### Työaseman liittäminen toimialueeseen

1. Työaseman DNS-palvelimeksi DC:n IP-osoite (**yleisin virhe on väärä DNS**)
2. *Asetukset → Tietoja → Toimialue tai työryhmä → Muuta → Toimialue* → anna toimialueen admin-tunnukset
3. Käynnistä uudelleen

```powershell
Add-Computer -DomainName korhoneneero.local -Credential KORHONENEERO\Administrator -Restart
```

## Rakenne-esimerkki: Naumasen konepaja

```text
korhoneneero.local
├── OU Hallinto        (toimitusjohtaja, operatiivinen johtaja)
│     └── GG_Hallinto
├── OU Myynti          (2 myyjää)
│     └── GG_Myynti
├── OU Tuotanto        (yhteiskone + tuotantotunnukset)
│     └── GG_Tuotanto
├── OU Koneet          (työasemat → konekohtaiset GPO:t)
└── OU Palvelimet
```

Jako OU:ihin **toiminnon mukaan** tekee GPO:iden kohdistamisesta helppoa. Esimerkiksi tuotannon yhteiskoneelle voi antaa rajatun työpöydän ja hallinnolle verkkolevyt.

## Kansioiden jako ja oikeudet

Jaetulla kansiolla on **kaksi oikeuskerrosta**, ja voimaan tulee niistä **tiukempi**:

| | Jako-oikeudet (Share) | NTFS-oikeudet (Security) |
|---|---|---|
| Koskee | vain verkon yli tultaessa | aina, myös paikallisesti |
| Tarkkuus | Read / Change / Full Control | Read, Write, Modify, Full Control ym. ja periytyminen |
| Käytäntö | usein *Authenticated Users: Full Control* | **varsinainen rajaus tehdään tässä** |

**Toimialueen kansiorakenne:**

| Asema | Kansio | Kuka pääsee |
|---|---|---|
| **H:** koti | `\\SRV\Home$\%username%` | käyttäjä itse ja Domain Admins |
| **T:** ryhmä | `\\SRV\Ryhmat\Hallinto` | ryhmän `GG_Hallinto` jäsenet ja Domain Admins |
| **Y:** yhteinen | `\\SRV\Jaot` | Domain Users |

- **Kotikansio:** *ADUC → käyttäjä → Profile → Home folder → Connect H: to `\\SRV\Home$\%username%`*. Muuttuja `%username%` luo kansion automaattisesti oikein oikeuksin.
- `$` jaon nimen lopussa piilottaa jaon selaamiselta
- **AGDLP-periaate:** **A**ccount → **G**lobal group → **D**omain **L**ocal group → **P**ermission. Käyttäjät laitetaan globaaleihin ryhmiin, ne sisäkkäin domain local -ryhmiin, ja vasta niille annetaan oikeudet kansioon. Oikeuksia ei anneta suoraan yksittäisille käyttäjille.

## Muut palvelinroolit

| Rooli | Käyttö | Hallinta |
|---|---|---|
| **DNS** | nimipalvelu, AD:n edellytys | DNS Manager |
| **DHCP** | IP-osoitteiden jako (authorize AD:ssa) | DHCP-konsoli |
| **IIS** | intranet-verkkopalvelin | IIS Manager → Sites → Add Website (eri portti tai host-nimi kuin Default Web Site) |
| **WSUS** | Windows-päivitysten keskitetty hallinta | WSUS-konsoli + GPO *Configure Automatic Updates* |
| **Windows Server Backup** | ajastettu varmuuskopiointi valituista kansioista | *Backup Schedule*, palautus *Recover* |
| **DFS** | hajautettu tiedostojärjestelmä: yksi nimiavaruus useille palvelimille ja replikointi | DFS Management |
| **Remote Desktop** | etähallinta | *System Properties → Remote*, rajaus GPO:lla |

**Varmuuskopio** on olemassa vasta, kun **palautus on testattu**. Esimerkiksi poista testitiedosto ja palauta se *Recover*-toiminnolla.

## Kustannus- ja tietoturvanäkökulma (pienyritys)

- **Kustannukset:** Windows Server -lisenssit ja käyttäjäkohtaiset CAL-lisenssit, palvelinlaitteisto (myös varapalvelin), sähkö, varmuuskopiomedia ja ennen kaikkea ylläpitotunnit
- **Uhat:** fyysiset (tulipalo, vesivahinko, varkaus, joten palvelin lukittuun tilaan ja varmuuskopio muualle), heikot ja kierrätetyt salasanat, päivittämättömät järjestelmät, sisäpiirin väärinkäytökset ja tahattomat tietovuodot
- **Torjunta:** koulutus, vahvat salasanakäytännöt ja MFA, WSUS-päivitykset, vähimmät oikeudet ja testatut varmuuskopiot

Katso myös: [Ryhmäkäytännöt (GPO)](Palvelimet/ryhmakaytannot-gpo.md) · [PowerShell ja AD](Palvelimet/powershell-ja-active-directory.md)
