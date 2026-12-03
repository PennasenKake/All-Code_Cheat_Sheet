<!-- tags: palvelimet, linux, nginx, react, web -->

# Nginx-verkkopalvelin

> Lähde: oma kurssiraportti *Linux-palvelimet* (Palvelimet ja palvelinohjelmat 2), jossa julkaistiin buildattu React-sivusto Nginxillä.

Nginx on kevyt ja nopea verkkopalvelin ja käänteinen välityspalvelin (reverse proxy). Tyypillisiä käyttötapoja on kaksi: staattisen sivuston, kuten **buildatun Reactin**, tarjoilu ja liikenteen ohjaaminen taustapalvelulle, esimerkiksi Node- tai FastAPI-sovellukselle.

## Asennus ja hallinta

```bash
sudo apt install nginx -y
sudo systemctl enable --now nginx
sudo nginx -t                       # TARKISTA asetukset aina ennen reloadia
sudo systemctl reload nginx
sudo tail -f /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log
```

Selaimeen `http://<palvelimen-ip>/` avaa sivun "Welcome to nginx!".

## Tiedostorakenne

| Polku | Sisältö |
|---|---|
| `/etc/nginx/nginx.conf` | pääasetukset |
| `/etc/nginx/sites-available/` | sivustojen asetukset |
| `/etc/nginx/sites-enabled/` | käytössä olevat sivustot (symboliset linkit) |
| `/var/www/html/` | oletussivusto |
| `/var/log/nginx/` | lokit |

```bash
sudo ln -s /etc/nginx/sites-available/oma /etc/nginx/sites-enabled/   # ota sivusto käyttöön
sudo rm /etc/nginx/sites-enabled/default                              # poista oletus käytöstä
```

## React-sivusto (SPA) ja oma 404-sivu

Reactin build-kansio kopioidaan palvelimelle. Koska React Router hoitaa reitit selaimessa, Nginxin pitää palauttaa `index.html` kaikille poluille, joita tiedostoina ei ole.

```nginx
# /etc/nginx/sites-available/react
server {
    listen 80;
    listen [::]:80;
    server_name 192.168.200.10;

    root /var/www/kivatkirsut/build;
    index index.html;

    # 1) Onko pyydetty tiedosto olemassa (JS, CSS, kuvat)? → tarjoile se
    # 2) Muuten → index.html, ja React Router näyttää oikean sivun
    location / {
        try_files $uri $uri/ /index.html;
    }

    # Staattisille tiedostoille, joita ei löydy (esim. /kuva-puuttuu.png), oma 404
    location ~* \.(js|css|png|jpg|svg|ico)$ {
        try_files $uri =404;
        expires 7d;
    }

    error_page 404 /404.html;
    location = /404.html {
        root /var/www/virhesivut;
        internal;
    }
}
```

```bash
sudo mkdir -p /var/www/kivatkirsut /var/www/virhesivut
sudo cp -r build /var/www/kivatkirsut/
sudo chown -R www-data:www-data /var/www/kivatkirsut /var/www/virhesivut   # Nginx ajaa käyttäjänä www-data
sudo nginx -t && sudo systemctl reload nginx
```

> **Miksi React-sivu "katosi" ja tilalle tuli 404?** Jos asetuksissa on lohko `location ~* ^.+$ { return 404; }`, se täsmää **jokaiseen** polkuun, myös `/`-polkuun ja JS-tiedostoihin. Regex-lohkot voittavat tavallisen `location /` -lohkon, joten kaikki pyynnöt saavat 404:n. SPA:ssa 404-tilanteet näyttää React Router (oma `*`-reitti). Nginxin oma 404 kannattaa rajata vain staattisiin tiedostoihin, kuten yllä.

### Oikeusongelmat

Nginx tarvitsee **suoritusoikeuden (`x`) jokaiseen polun hakemistoon**. Jos sivusto on esimerkiksi `/data/weppisivut/…`-polussa ja `/data` on `770`, tuloksena on `403 Forbidden`. Pidä sivustot `/var/www`:ssä tai anna `o+x` polun hakemistoille.

## Käänteinen välityspalvelin (backend)

```nginx
server {
    listen 80;
    server_name api.esimerkki.fi;

    location /api/ {
        proxy_pass http://127.0.0.1:8000/;      # esim. FastAPI/Node portissa 8000
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # WebSocket (esim. Socket.IO)
    location /socket.io/ {
        proxy_pass http://127.0.0.1:3001;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

## HTTPS (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d esimerkki.fi -d www.esimerkki.fi   # hakee varmenteen ja muokkaa asetukset
sudo certbot renew --dry-run                               # testaa automaattinen uusiminen
```

Vaatii julkisen domainin, joka osoittaa palvelimeen, ja portit 80 ja 443 auki (`sudo ufw allow 'Nginx Full'`).

## Yleiset virheet

| Oire | Syy | Korjaus |
|---|---|---|
| 502 Bad Gateway | backend ei ole käynnissä tai portti väärin | `systemctl status`, tarkista `proxy_pass` |
| 403 Forbidden | oikeudet tai index-tiedosto puuttuu | `chown www-data`, `x`-oikeus polulle |
| 404 React-alisivuilla päivitettäessä | `try_files` puuttuu | `try_files $uri $uri/ /index.html;` |
| Muutos ei näy | asetuksia ei ladattu tai selaimen välimuisti | `nginx -t && systemctl reload nginx`, Ctrl+F5 |
| Sivu ei aukea muualta | palomuuri | `sudo ufw allow 'Nginx HTTP'` |

Katso myös: [Docker Compose palvelimella](Palvelimet/docker-compose-palvelimella.md) · [Linux: paketit, palvelut ja verkko](Palvelimet/linux-paketit-palvelut-ja-verkko.md)
