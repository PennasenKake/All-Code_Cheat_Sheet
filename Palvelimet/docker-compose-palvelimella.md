<!-- tags: palvelimet, docker, docker-compose, mssql, swarm, redis -->

# Docker Compose palvelimella

> Lähde: oma kurssiraportti *Linux-palvelimet* (Palvelimet ja palvelinohjelmat 2): Docker, Compose, MS SQL Server ja Swarm.

Docker ajaa sovellukset **kontteina**: eristettyinä ympäristöinä, joissa sovellus kaikkine riippuvuuksineen toimii samalla tavalla joka koneella. **Docker Compose** kuvaa yhdessä YAML-tiedostossa useita palveluja, esimerkiksi verkkopalvelimen ja tietokannan, ja käynnistää ne yhdellä komennolla.

## Asennus ja testaus

```bash
curl -fsSL https://get.docker.com | sudo sh       # virallinen asennusskripti (sis. compose-pluginin)
sudo usermod -aG docker $USER                    # docker ilman sudoa (kirjaudu uudelleen)
docker run hello-world                           # toimiiko?
docker compose version                           # uusi muoto: "docker compose" (välilyönti)
sudo systemctl status docker
```

## Peruskomennot

| Komento | Tehtävä |
|---|---|
| `docker ps` / `docker ps -a` | käynnissä olevat / kaikki kontit |
| `docker images` | ladatut imaget |
| `docker logs -f <kontti>` | kontin loki, **ensimmäinen paikka, josta katsoa vikaa** |
| `docker exec -it <kontti> bash` | komentorivi kontin sisälle |
| `docker stop` / `rm <kontti>` | pysäytä / poista |
| `docker compose up -d` | käynnistä compose-palvelut taustalle |
| `docker compose ps` | palveluiden tila |
| `docker compose logs -f db` | yhden palvelun loki |
| `docker compose down` | pysäytä ja poista kontit (volumet jäävät) |
| `docker compose down -v` | poista myös nimetyt volumet (**data katoaa**) |
| `docker system prune` | siivoa käyttämättömät |

## Esimerkki 1: staattinen sivu Nginxillä

```yaml
# docker-compose.yml
services:
  web:
    image: nginx:alpine
    ports:
      - "8000:80"              # isäntä:kontti
    volumes:
      - ./esimerkki.html:/usr/share/nginx/html/index.html:ro
    restart: unless-stopped
```

Sivu aukeaa osoitteesta `http://192.168.200.10:8000/`.

## Esimerkki 2: MS SQL Server (salasana secretinä, data isäntäkoneelle)

```yaml
services:
  db:
    image: mcr.microsoft.com/mssql/server:2022-latest
    environment:
      ACCEPT_EULA: "Y"
      MSSQL_COLLATION: Finnish_Swedish_CI_AS      # suomeen sopiva kollaatio
      MSSQL_PID: Developer
    secrets:
      - sa_password
    # Image ei lue salasanaa tiedostosta itse → luetaan secret ympäristömuuttujaan käynnistyksessä
    command: >
      /bin/bash -c "export MSSQL_SA_PASSWORD=$$(cat /run/secrets/sa_password)
      && /opt/mssql/bin/sqlservr"
    ports:
      - "1555:1433"                               # ulospäin portti 1555
    volumes:
      - ./tallennus:/var/opt/mssql                # data säilyy kontin poistamisen jälkeen
    restart: unless-stopped

secrets:
  sa_password:
    file: ./sa_password.txt
```

```bash
echo 'Vahva!Salasana2024' > sa_password.txt && chmod 600 sa_password.txt
mkdir -p tallennus && sudo chown 10001:0 tallennus   # SQL Server ajaa kontissa käyttäjänä UID 10001
docker compose up -d
docker compose logs -f db                            # odota riviä "SQL Server is now ready"
```

**SSMS-yhteys:** Server name `192.168.200.10,1555` (**pilkku**, ei kaksoispiste), Authentication *SQL Server Authentication*, käyttäjä `sa`.

| Kollaation osa | Merkitys |
|---|---|
| `Finnish_Swedish` | suomen ja ruotsin aakkosjärjestys (å, ä, ö lopussa) |
| `CI` | Case Insensitive: `a` = `A` |
| `AS` | Accent Sensitive: `a` ≠ `ä` |

### Miksi kontti jäi tilaan "Restarting (255)"

| Syy | Korjaus |
|---|---|
| **Liian heikko sa-salasana**: SQL Server vaatii vähintään 8 merkkiä ja 3/4 merkkiluokista (iso, pieni, numero, erikoismerkki). Esim. `linux` kaataa kontin. | vahva salasana |
| Kirjoitusvirhe muuttujan nimessä (`SA_PASSWOD`) | `MSSQL_SA_PASSWORD` |
| Kollaatiota `Finnish_CI_AS` ei ole olemassa | `Finnish_Swedish_CI_AS` |
| Bind-mount-hakemiston oikeudet | `chown 10001` |
| SSMS: `ip:portti`-muoto | `ip,portti` |

Vika löytyy aina komennolla `docker compose logs db`.

## Muuttujat .env-tiedostosta

```bash
# .env (lisää .gitignoreen!)
POSTGRES_PASSWORD=Vahva!Salasana2024
```

```yaml
services:
  postgres:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data      # nimetty volume (Dockerin hallitsema)
volumes:
  pgdata:
```

## Docker Swarm (klusteri)

```bash
# Kone 1 (manager), Host-only-verkon osoite
docker swarm init --advertise-addr 192.168.200.10
# → tulostaa join-komennon, aja se koneella 2:
docker swarm join --token <TOKEN> 192.168.200.10:2377

docker node ls                                         # klusterin solmut

# Palvelu, jossa kaksi Redis-instanssia, ja salasana
docker service create --name redis --replicas 2 -p 6379:6379 \
  redis:7 redis-server --requirepass 'Vahva!Redis1'
docker service ps redis                                # millä solmuilla instanssit pyörivät

redis-cli -h 192.168.200.10 -a 'Vahva!Redis1' SET Kissa Naumanen
redis-cli -h 192.168.200.10 -a 'Vahva!Redis1' GET Kissa     # "Naumanen"
```

> Huom: kaksi erillistä Redis-instanssia eivät jaa dataa keskenään. Swarmin kuormantasaus voi ohjata GET-pyynnön toiseen instanssiin, jolloin avainta ei löydy. Tuotannossa käytetään Redis-replikaatiota tai yhtä instanssia.

Katso myös: [docker](Docker_/docker.md) · [Nginx-verkkopalvelin](Palvelimet/nginx-verkkopalvelin.md)
