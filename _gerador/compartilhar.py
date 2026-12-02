"""Prepara cada demo para ser compartilhado por link (DM, WhatsApp).

Gera, em cada pasta de demo:
- og.jpg: captura 1200x630 da abertura, usada na prévia do link;
- favicon.svg: inicial do negócio nas cores da marca;
e coloca no <head> as tags og:*, twitter:card, theme-color e o ícone.

Uso (com o servidor local dos demos rodando na porta 8765):
    python compartilhar.py              # todos os demos
    python compartilhar.py slug1 slug2  # só alguns
Rode depois de gerar.py, porque gerar.py reescreve o index.html.
"""
import html
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ailtonxl.github.io/demos"
LOCAL = "http://localhost:8765"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
IGNORAR = {"_gerador", "beleza-assets"}

# Cor de fundo e da letra do ícone (as mesmas do botão principal de cada demo).
MARCAS = {
    "alfaiatte-barbearia": ("#163A33", "#F2C94C"),
    "aura-meireles": ("#3A1454", "#FFD23F"),
    "barbearia-blades": ("#16191C", "#FF5A1F"),
    "barbearia-guedes": ("#4B0F1E", "#F4B8A6"),
    "barbearia-manaira": ("#C0351A", "#FFFFFF"),
    "beauty-conceito": ("#4B2E83", "#FFC999"),
    "biel-barber-club": ("#14204D", "#FFFFFF"),
    "brisa-studio": ("#74142C", "#FFD5A8"),
    "dr-josinaldo-filho": ("#1E3FAE", "#FFFFFF"),
    "dra-samara-luize": ("#12583F", "#FFFFFF"),
    "dra-sheila-moura": ("#7A2E3B", "#F7D7C8"),
    "ediane-nails": ("#43122F", "#EDB3B5"),
    "essenza": ("#432239", "#F7DCE2"),
    "gg-barbershop": ("#241611", "#F9D58F"),
    "hans-barbearia": ("#191C20", "#FFFFFF"),
    "julyana-nails": ("#3F0F49", "#CDAEEB"),
    "karol-lash": ("#32160B", "#FFE0BF"),
    "lavinia-lash": ("#1B5844", "#F2B88D"),
    "odontoclinica-cg": ("#12235C", "#FFFFFF"),
    "rh-barbearia": ("#17392E", "#D7AE5E"),
    "saloes-fortaleza": ("#3A1454", "#FFD23F"),
    "shaver-barbearia": ("#C91F36", "#FFFFFF"),
    "studio-f-conceito": ("#0D4D40", "#FFB5D0"),
    "suprema-odontologia": ("#23394D", "#FFFFFF"),
}

INICIO, FIM = "<!--compartilhar-->", "<!--/compartilhar-->"


def meta(texto, nome):
    m = re.search(r'<meta name="%s" content="([^"]*)"' % nome, texto)
    return m.group(1) if m else ""


def inicial(titulo):
    nome = re.sub(r"^(Dra?\.|Studio|Barbearia)\s+", "", titulo.split(",")[0].strip())
    return html.escape(nome[:1].upper() or "•")


def favicon(slug, titulo):
    fundo, letra = MARCAS.get(slug, ("#222222", "#FFFFFF"))
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        f'<rect width="64" height="64" rx="14" fill="{fundo}"/>'
        f'<text x="32" y="45" text-anchor="middle" font-family="Georgia,serif" '
        f'font-size="40" font-weight="700" fill="{letra}">{inicial(titulo)}</text></svg>\n'
    )
    with open(os.path.join(RAIZ, slug, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
    return fundo


def captura(slug):
    pasta = tempfile.mkdtemp()
    png = os.path.join(pasta, "og.png")
    subprocess.run(
        [CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
         "--window-size=1200,630", "--virtual-time-budget=6000",
         f"--user-data-dir={pasta}", f"--screenshot={png}", f"{LOCAL}/{slug}/"],
        check=True, capture_output=True, timeout=120,
    )
    Image.open(png).convert("RGB").save(
        os.path.join(RAIZ, slug, "og.jpg"), quality=82, optimize=True, progressive=True)


def cabecalho(slug, texto, cor):
    titulo = re.search(r"<title>([^<]*)</title>", texto).group(1)
    desc = meta(texto, "description")
    bloco = (
        f"{INICIO}\n"
        f'<meta property="og:type" content="website">\n'
        f'<meta property="og:title" content="{titulo}">\n'
        f'<meta property="og:description" content="{desc}">\n'
        f'<meta property="og:url" content="{SITE}/{slug}/">\n'
        f'<meta property="og:image" content="{SITE}/{slug}/og.jpg">\n'
        f'<meta property="og:image:width" content="1200">\n'
        f'<meta property="og:image:height" content="630">\n'
        f'<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="theme-color" content="{cor}">\n'
        f'<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
        f"{FIM}\n"
    )
    texto = re.sub(re.escape(INICIO) + r".*?" + re.escape(FIM) + r"\n?", "", texto, flags=re.S)
    return texto.replace("</head>", bloco + "</head>", 1)


def main(slugs):
    for slug in slugs:
        caminho = os.path.join(RAIZ, slug, "index.html")
        with open(caminho, encoding="utf-8") as f:
            texto = f.read()
        titulo = html.unescape(re.search(r"<title>([^<]*)</title>", texto).group(1))
        cor = favicon(slug, titulo)
        texto = cabecalho(slug, texto, cor)
        with open(caminho, "w", encoding="utf-8", newline="") as f:
            f.write(texto)
        captura(slug)
        print("ok", slug)


if __name__ == "__main__":
    todos = sorted(d for d in os.listdir(RAIZ)
                   if d not in IGNORAR and os.path.isfile(os.path.join(RAIZ, d, "index.html")))
    main(sys.argv[1:] or todos)
