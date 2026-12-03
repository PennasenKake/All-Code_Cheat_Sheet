<!-- tags: palvelimet, powershell, active-directory, helpdesk, windows -->

# PowerShell ja Active Directory

> Lähde: omat Windows-palvelinkurssin muistiinpanot ja käyttötuen yleisimmät tehtävät.

Graafinen *Active Directory Users and Computers* (ADUC, `dsa.msc`) riittää yksittäisiin muutoksiin. PowerShell on nopeampi, kun tehtäviä on paljon tai ne toistuvat. Komennot vaativat **ActiveDirectory-moduulin**, joka kuuluu RSAT-työkaluihin tai on DC:llä valmiina.

```powershell
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory | Measure-Object     # lähes 150 komentoa
Get-Help Get-ADUser -Examples
```

## Käyttötuen arkikomennot

| Tehtävä | Komento |
|---|---|
| Käyttäjän tiedot | `Get-ADUser jdoe -Properties *` |
| Onko tili lukittu? | `Get-ADUser jdoe -Properties LockedOut \| Select Name, LockedOut` |
| Avaa lukitus | `Unlock-ADAccount jdoe` |
| Kaikki lukitut tilit | `Search-ADAccount -LockedOut` |
| Nollaa salasana | `Set-ADAccountPassword jdoe -Reset -NewPassword (Read-Host -AsSecureString "Uusi")` |
| Pakota vaihto kirjautuessa | `Set-ADUser jdoe -ChangePasswordAtLogon $true` |
| Tili päälle / pois | `Enable-ADAccount jdoe` / `Disable-ADAccount jdoe` |
| Käyttäjän ryhmät | `Get-ADPrincipalGroupMembership jdoe \| Select Name` |
| Ryhmän jäsenet | `Get-ADGroupMember GG_Myynti \| Select Name` |
| Lisää ryhmään | `Add-ADGroupMember GG_Myynti -Members jdoe` |
| Poista ryhmästä | `Remove-ADGroupMember GG_Myynti -Members jdoe -Confirm:$false` |
| Salasanan viimeisin vaihto / vanheneminen | `Get-ADUser jdoe -Properties PasswordLastSet, PasswordExpired` |
| Viimeisin kirjautuminen | `Get-ADUser jdoe -Properties LastLogonDate` |
| Etsi nimellä | `Get-ADUser -Filter "Name -like '*Smith*'"` |
| Kone AD:ssa | `Get-ADComputer KONE1 -Properties OperatingSystem, LastLogonDate` |

> Käytä oikeuksia vain ohjeiden ja tikettien mukaisesti: tarkista pyytäjän henkilöllisyys ennen salasanan nollausta ja kirjaa muutos tikettiin.

## Luonti ja massamuutokset

```powershell
# Uusi OU ja ryhmä
New-ADOrganizationalUnit -Name "Myynti" -Path "DC=korhoneneero,DC=local"
New-ADGroup -Name "GG_Myynti" -GroupScope Global -GroupCategory Security `
            -Path "OU=Myynti,DC=korhoneneero,DC=local"

# Uusi käyttäjä
New-ADUser -Name "Alice Smith" -GivenName Alice -Surname Smith `
  -SamAccountName asmith -UserPrincipalName asmith@korhoneneero.local `
  -Path "OU=Myynti,DC=korhoneneero,DC=local" `
  -AccountPassword (Read-Host -AsSecureString "Alkusalasana") `
  -ChangePasswordAtLogon $true -Enabled $true `
  -HomeDrive "H:" -HomeDirectory "\\SRV\Home$\asmith"
```

Käyttäjät CSV-tiedostosta:

```powershell
# kayttajat.csv:  Etunimi;Sukunimi;Tunnus;OU;Ryhma
Import-Csv .\kayttajat.csv -Delimiter ";" | ForEach-Object {
    $ou = "OU=$($_.OU),DC=korhoneneero,DC=local"
    New-ADUser -Name "$($_.Etunimi) $($_.Sukunimi)" -GivenName $_.Etunimi -Surname $_.Sukunimi `
      -SamAccountName $_.Tunnus -UserPrincipalName "$($_.Tunnus)@korhoneneero.local" `
      -Path $ou -AccountPassword (ConvertTo-SecureString "Vaihda!Heti2024" -AsPlainText -Force) `
      -ChangePasswordAtLogon $true -Enabled $true
    Add-ADGroupMember -Identity $_.Ryhma -Members $_.Tunnus
}
```

## Raportit

```powershell
# Tilit, joilla ei ole kirjauduttu 90 päivään
Search-ADAccount -AccountInactive -TimeSpan 90.00:00:00 -UsersOnly |
  Select Name, LastLogonDate | Sort LastLogonDate

# Käytöstä poistetut tilit
Search-ADAccount -AccountDisabled -UsersOnly | Select Name

# Ryhmän jäsenet CSV:ksi
Get-ADGroupMember GG_Hallinto | Select Name, SamAccountName |
  Export-Csv hallinto.csv -NoTypeInformation -Encoding UTF8
```

## PowerShellin perusteet lyhyesti

| Asia | Esimerkki |
|---|---|
| Komennon muoto | **Verbi-Substantiivi**: `Get-Service`, `Set-ADUser` |
| Putki | olioita, ei tekstiä: `Get-Process \| Sort CPU -Desc \| Select -First 5` |
| Suodatus | `Where-Object { $_.Status -eq "Running" }` (lyhyesti `?`) |
| Muuttuja | `$kayttaja = Get-ADUser jdoe` |
| Vertailu | `-eq -ne -gt -lt -like -match` |
| Ominaisuudet | `Get-ADUser jdoe \| Get-Member` |
| Etäkomento | `Invoke-Command -ComputerName KONE1 { Get-Service spooler }` |
| Palvelut | `Get-Service spooler`, `Restart-Service spooler` (tulostusjono jumissa) |
| Skriptien ajo | `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` |

Katso myös: [Windows Server ja Active Directory](Palvelimet/windows-server-ja-active-directory.md) · [Ryhmäkäytännöt (GPO)](Palvelimet/ryhmakaytannot-gpo.md) · [Verkon vianetsinnän komennot](Verkot/vianetsinnan-komennot.md)
