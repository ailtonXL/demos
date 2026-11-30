import json, os, html, urllib.parse

TEMPLATE = open(os.path.join(os.path.dirname(__file__), "template-barbearia.html"), encoding="utf-8").read()
leads = json.load(open(os.path.join(os.path.dirname(__file__), "leads.json"), encoding="utf-8"))

U = "https://images.unsplash.com/photo-{}?fm=jpg&q=70&w=1600&auto=format&fit=crop"
IMG = {
  "cadeira_espelho": U.format("1702865272115-5afdbae975af"),
  "corte_tunel": U.format("1523532931495-f51ebf4bc3a2"),
  "cadeira_preta": U.format("1621645582931-d1d3e6564943"),
  "tijolo": U.format("1675599193990-33d71150902b"),
}

def horarios_html(h):
    return "\n".join(
        f'     <li><span>{html.escape(d)}</span><span>{html.escape(v)}</span></li>' for d, v in h
    )

def servicos_html(s):
    return "\n".join(
        f'    <li><h3>{html.escape(n)}</h3><p>{html.escape(t)}</p></li>' for n, t in s
    )

for l in leads:
    out = TEMPLATE
    wa = "55" + "".join(c for c in l["whatsapp"] if c.isdigit())
    msg = urllib.parse.quote(f"Olá! Vi o site da {l['nome']} e quero agendar um horário.")
    maps_q = urllib.parse.quote(f"{l['nome']}, {l['endereco']}")
    rep = {
        "{{NOME}}": html.escape(l["nome"]),
        "{{BAIRRO}}": html.escape(l["bairro"]),
        "{{SLOGAN}}": html.escape(l["slogan"]),
        "{{SOBRE}}": html.escape(l["sobre"]),
        "{{NOTA}}": l["nota"],
        "{{AVALIACOES}}": str(l["avaliacoes"]),
        "{{ENDERECO}}": html.escape(l["endereco"]),
        "{{TELEFONE}}": html.escape(l["whatsapp"]),
        "{{WA_LINK}}": f"https://wa.me/{wa}?text={msg}",
        "{{MAPS_EMBED}}": f"https://www.google.com/maps?q={maps_q}&output=embed",
        "{{MAPS_LINK}}": f"https://www.google.com/maps/search/?api=1&query={maps_q}",
        "{{HORARIOS}}": horarios_html(l["horarios"]),
        "{{SERVICOS}}": servicos_html(l["servicos"]),
        "{{ACCENT}}": l["accent"],
        "{{INICIAIS}}": html.escape(l["iniciais"]),
        "{{THEME}}": l["theme"],
        "{{FONTS}}": l["fonts"],
        "{{SERVICOS_TITULO}}": html.escape(l["servicos_titulo"]),
        "{{SOBRE_TITULO}}": html.escape(l["sobre_titulo"]),
        "{{FINAL}}": html.escape(l["final"]),
        "{{HERO}}": IMG[l["fotos"][0]],
        "{{G1}}": IMG[l["fotos"][1]],
        "{{G2}}": IMG[l["fotos"][2]],
        "{{G3}}": IMG[l["fotos"][3]],
    }
    for k, v in rep.items():
        out = out.replace(k, v)
    d = os.path.join(os.path.dirname(__file__), "..", l["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
    print("ok", l["slug"])
