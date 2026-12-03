"""
Kansioiden näyttönimet sivustolla.

Kansiorakenne (ja siis kaikki URL:t) pysyy ennallaan, jotta vanhat linkit
eivät rikkoudu. Sivupalkki, sisällysluettelo, kategoriasivut ja etusivun
kortit näyttävät kansiot näillä siistityillä nimillä.

Käyttävät: generate_sidebar.py, generate_readme.py, generate_categories.py,
generate_category_pages.py
"""

# juuritason kansio -> (näyttönimi, lyhenne-badge, aksenttiväri)
TOP_LEVEL = {
    "Bash":       ("Bash",        "sh", "#f59e0b"),
    "Docker_":    ("Docker",      "Do", "#22d3ee"),
    "Excelit":    ("Excel",       "Xl", "#22c55e"),
    "Html":       ("HTML & CSS",  "H",  "#fb923c"),
    "Java":       ("Java",        "Jv", "#f97316"),
    "JavaScript": ("JavaScript",  "JS", "#eab308"),
    "MFK kaavat": ("MFK-kaavat",  "fx", "#38bdf8"),
    "Python":     ("Python",      "Py", "#3b82f6"),
    "SQL":        ("SQL",         "Db", "#a855f7"),
    "Vinkit":     ("Vinkit",      "Vi", "#ec4899"),
    "Verkot":     ("Verkot",      "IP", "#14b8a6"),
    "Palvelimet": ("Palvelimet",  "Sv", "#64748b"),
    "Tietoturva": ("Tietoturva",  "Ts", "#ef4444"),
}

# alikansion nimi (mikä tahansa syvyys) -> näyttönimi
SUBFOLDER = {
    "CSS": "CSS",
    "esimerkkejä": "CSS-esimerkit",
    "esim1": "Esimerkki 1: tekstin tyylit",
    "esim2 resp": "Esimerkki 2: responsiivinen sivu",
    "Esimerkit": "HTML-esimerkit",
    "formsit": "Lomakkeet",
    "Layoutit": "Asettelut",
    "layouts": "Asetteluesimerkit",
    "table": "Taulukot",
    "projektit": "Projektit",
    "Ajastin": "Ajastin",
    "loginform": "Kirjautumislomake",
    "Axios": "Axios",
    "axios": "Axios-esimerkki",
    "Socket": "Socket.IO",
    "socket_io": "Socket.IO-chat",
    "framework": "Frameworkit",
    "React": "React",
    "perusteet": "Perusteet",
    "valmiit": "Valmiit funktiot",
    "frameworks": "Frameworkit",
    "FastApi": "FastAPI",
    "fastapi": "FastAPI-esimerkkisovellus",
    "fastapi_esimerkit": "FastAPI-esimerkit",
    "projects": "Projektit",
    "join": "JOIN-liitokset",
    "komennot": "Komennot",
    "AI-ML": "AI & koneoppiminen",
    "Backend-API": "Backend & API",
    "DevOps": "DevOps & työkalut",
    "Html-CSS": "HTML & CSS",
    "Jarjestelmasuunnittelu": "Järjestelmäsuunnittelu",
    "JavaScript-React": "JavaScript & React",
    "Projekti-ideat": "Projekti-ideat",
    "Tietoturva-Verkot": "Tietoturva & verkot",
    "UX-Suunnittelu": "UX-suunnittelu",
    "Ura": "Ura & oppiminen",
}


def top_display(dirname: str) -> str:
    return TOP_LEVEL.get(dirname, (dirname,))[0]


def sub_display(dirname: str) -> str:
    return SUBFOLDER.get(dirname, dirname)


# Kategorian yleiskatsaussivu (generoidaan jokaiseen juurikansioon).
# Alaviiva-alkuinen, jotta se ei näy sisältötiedostona listauksissa.
CATEGORY_PAGE = "_index.md"
