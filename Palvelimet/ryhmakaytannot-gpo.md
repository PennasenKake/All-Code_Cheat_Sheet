<!-- tags: palvelimet, windows-server, active-directory, gpo, ryhmakaytanto -->

# Ryhmäkäytännöt (GPO)

> Lähde: oma kurssiraportti *Windows-palvelimet* (Palvelimet ja palvelinohjelmat 1).

**Group Policy Object (GPO)** on asetuskokoelma, joka kohdistetaan toimialueen käyttäjiin tai tietokoneisiin. Sillä hoidetaan esimerkiksi verkkolevyt, taustakuva, etätyöpöytäoikeudet, päivitykset ja salasanakäytäntö kaikille kerralla, koneelle erikseen kirjautumatta.

## Perusperiaatteet

- GPO luodaan ja **linkitetään** *Group Policy Management* -konsolissa (`gpmc.msc`) toimialueeseen tai OU:hun
- Jokaisessa GPO:ssa on kaksi puolta:
  - **Computer Configuration** vaikuttaa koneen käynnistyessä ja koskee OU:ssa olevia **koneita**
  - **User Configuration** vaikuttaa kirjautuessa ja koskee OU:ssa olevia **käyttäjiä**
- Molemmissa on kaksi osaa: **Policies** (pakotettu, käyttäjä ei voi muuttaa) ja **Preferences** (oletus, esim. Drive Maps)
- **Security Filtering** rajaa GPO:n vain tietylle ryhmälle linkitetyn OU:n sisällä

### Käsittelyjärjestys: LSDOU

```text
Local → Site → Domain → OU (→ ali-OU)
```

**Myöhemmin käsitelty voittaa**, eli lähimpänä objektia oleva OU:n GPO voittaa toimialueen asetuksen. Poikkeukset:
- **Enforced** (pakotettu) GPO voittaa aina, eikä sitä voi ohittaa alempana
- **Block Inheritance** OU:ssa estää ylempien GPO:iden periytymisen (paitsi Enforced)

## Asetusreittejä

| Tavoite | Polku GPO-editorissa |
|---|---|
| **Verkkolevyt** (H:, T:, Y:) | User Config → **Preferences** → Windows Settings → **Drive Maps** → New → Mapped Drive |
| **Pakotettu taustakuva** | User Config → Policies → Admin Templates → Desktop → Desktop → **Desktop Wallpaper** (kuva jaetussa kansiossa UNC-polulla) |
| **Etätyöpöytä sallittu** | Computer Config → Policies → Admin Templates → Windows Components → Remote Desktop Services → RD Session Host → Connections → **Allow users to connect remotely** |
| **NLA pakolliseksi** | … → RD Session Host → Security → **Require user authentication … Network Level Authentication** |
| **Ketkä saavat RDP:n** | Computer Config → Policies → Windows Settings → Security Settings → **Restricted Groups** → *Remote Desktop Users* → oma AD-ryhmä |
| **Windows-päivitykset WSUSista** | Computer Config → Policies → Admin Templates → Windows Components → Windows Update → **Configure Automatic Updates** + **Specify intranet Microsoft update service location** |
| **Salasanakäytäntö** | Computer Config → Policies → Windows Settings → Security Settings → Account Policies → **Password Policy** (*Default Domain Policy*) |
| **Tilin lukitus** | … → Account Policies → **Account Lockout Policy** |
| **USB-muistit estoon** | Computer Config → Policies → Admin Templates → System → Removable Storage Access |
| **Ohjauspaneelin esto** | User Config → Policies → Admin Templates → Control Panel → **Prohibit access to Control Panel** |

## Esimerkki: RDP palvelimille vain ylläpitäjille

1. Luo AD-ryhmä `RDP_Yllapito` ja lisää siihen ylläpitäjät
2. Luo GPO `Palvelimet - RDP` ja linkitä se **OU Palvelimet** -yksikköön
3. Computer Config → Restricted Groups → *Remote Desktop Users* → jäseneksi `RDP_Yllapito`
4. Salli yhteydet ja vaadi NLA (polut yllä)
5. Aja palvelimella `gpupdate /force`, ja testaa tavallisella käyttäjällä (estetty) sekä ylläpitäjällä (onnistuu)

## Esimerkki: ryhmäkohtainen T:-asema yhdellä GPO:lla

Drive Maps → Mapped Drive → `\\SRV\Ryhmat\Myynti`, kirjain **T:** → *Common*-välilehti → **Item-level targeting** → *Security Group = GG_Myynti*. Toista jokaiselle ryhmälle samassa GPO:ssa, jolloin kaikki asemat ovat yhdessä paikassa.

## Komennot ja vianetsintä

```powershell
gpupdate /force                   # päivitä käytännöt heti (oletus noin 90 min välein)
gpresult /r                       # mitkä GPO:t koskevat tätä käyttäjää ja konetta
gpresult /h C:\temp\gpo.html      # HTML-raportti
rsop.msc                          # Resultant Set of Policy, graafisesti

# GPMC:n PowerShell-moduuli
Get-GPO -All | Select DisplayName, GpoStatus
New-GPO -Name "Taustakuva" | New-GPLink -Target "OU=Tuotanto,DC=korhoneneero,DC=local"
Get-GPResultantSetOfPolicy -ReportType Html -Path C:\temp\rsop.html
```

| Ongelma | Tarkista |
|---|---|
| GPO ei vaikuta | onko linkitetty oikeaan OU:hun ja onko objekti siinä OU:ssa? Käyttäjä- vai koneasetus? |
| Vaikuttaa väärin | LSDOU-järjestys, Enforced, Block Inheritance, Security Filtering |
| Verkkolevy ei näy | jako- ja NTFS-oikeudet, UNC-polku, kirjautuminen uudelleen |
| Koneasetus ei päivity | koneen uudelleenkäynnistys tai `gpupdate /force` |

Katso myös: [Windows Server ja Active Directory](Palvelimet/windows-server-ja-active-directory.md) · [PowerShell ja AD](Palvelimet/powershell-ja-active-directory.md)
