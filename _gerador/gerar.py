import json, os, sys, html, urllib.parse

AQUI = os.path.dirname(os.path.abspath(__file__))

def ler(*caminho):
    return open(os.path.join(AQUI, *caminho), encoding="utf-8").read()

def modelo(l):
    """Lê o modelo. Se ele tiver blocos "secao:", monta a página na ordem de l["secoes"]."""
    pagina, *blocos = ler(f"template-{l.get('modelo', 'barbearia')}.html").split("<!-- secao:")
    if not blocos:
        return pagina
    secoes = dict(b.split(" -->\n", 1) for b in blocos)
    return pagina.replace("{{SECOES}}", "".join(secoes[s] for s in l["secoes"]))

leads = json.load(open(os.path.join(os.path.dirname(__file__), "leads.json"), encoding="utf-8"))

# Com slugs na linha de comando, gera só esses demos: python gerar.py slug1 slug2
escolhidos = sys.argv[1:]
faltando = set(escolhidos) - {l["slug"] for l in leads}
if faltando:
    sys.exit(f"slug não encontrado: {', '.join(sorted(faltando))}")
if escolhidos:
    leads = [l for l in leads if l["slug"] in escolhidos]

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
        f'    <li><h3>{html.escape(n)}</h3><p>{html.escape(t)}</p>'
        # O preço é opcional.
        + "".join(f'<strong class="preco">{html.escape(p)}</strong>' for p in preco)
        + "</li>"
        for n, t, *preco in s
    )

FLUTUANTE = """<a class="wa" href="{{WA_LINK}}" target="_blank" rel="noopener" aria-label="Agendar pelo WhatsApp">
 <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.6 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1a17 17 0 0 1-1.7-.6c-3-1.3-5-4.3-5.1-4.5-.2-.2-1.2-1.6-1.2-3.1s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.1.1.7-.1 1.4z"/></svg>
</a>"""

def unidades_html(l):
    if "unidade2" not in l:
        return ""
    primeira = {"nome": l["unidade1"], "endereco": l["endereco"], "horarios": l["horarios"]}
    partes = []
    for u in (primeira, l["unidade2"]):
        q = urllib.parse.quote(f"{l['nome']}, {u['endereco']}")
        nome = html.escape(u["nome"])
        partes.append(
            f'    <article>\n     <h3>{nome}</h3>\n'
            f'     <ul class="hours">\n{horarios_html(u["horarios"])}\n     </ul>\n'
            f'     <address>{html.escape(u["endereco"])}</address>\n'
            f'     <a class="btn alt" href="https://www.google.com/maps/search/?api=1&query={q}" target="_blank" rel="noopener">Abrir no mapa</a>\n'
            f'     <div class="map"><iframe src="https://www.google.com/maps?q={q}&output=embed" loading="lazy" title="Mapa da unidade {nome}"></iframe></div>\n'
            f'    </article>'
        )
    return "\n".join(partes)

for l in leads:
    out = modelo(l)
    tem_foto = "foto" in l.get("secoes", [])
    wa = "55" + "".join(c for c in l["whatsapp"] if c.isdigit())
    msg = urllib.parse.quote(f"Olá! Vi o site da {l['nome']} e quero agendar um horário.")
    maps_q = urllib.parse.quote(f"{l['nome']}, {l['endereco']}")
    wa_link = l.get("wa_link", f"https://wa.me/{wa}?text={msg}")
    rep = {
        # Campos opcionais: sem eles, o demo usa o padrão de WhatsApp.
        # FLUTUANTE vem antes de WA_LINK, porque contém esse campo.
        "{{MOVIMENTO}}": ler("movimento.html"),
        "{{FLUTUANTE}}": "" if l.get("sem_whatsapp") else FLUTUANTE,
        "{{ROBOTS}}": '<meta name="robots" content="noindex">\n' if l.get("noindex") else "",
        "{{META_CTA}}": html.escape(l.get("meta_cta", f"Agende pelo WhatsApp {l['whatsapp']}.")),
        "{{CTA_LINK}}": l.get("cta_link", wa_link),
        "{{CTA}}": html.escape(l.get("cta", "Agendar pelo WhatsApp")),
        "{{CTA_CURTO}}": html.escape(l.get("cta_curto", "Agendar")),
        "{{H1}}": html.escape(l.get("h1", l["nome"])),
        "{{TEMA_CSS}}": ler("temas", f"{l['theme']}.css") if "theme" in l else "",
        "{{ARTE}}": f'  <div class="arte">\n{ler("temas", l["arte"])}  </div>\n' if "arte" in l else "",
        "{{FOTO}}": IMG[l["foto"]] if tem_foto else "",
        "{{AVISO}}": f"Prévia gratuita criada para {html.escape(l['nome'])}. Não é o site oficial."
        + (" A foto é ilustrativa." if tem_foto else ""),
        "{{NOTA_SERVICOS}}": html.escape(l.get("nota_servicos", "Valores e horários livres pelo WhatsApp.")),
        "{{UNIDADES}}": unidades_html(l),
        "{{CONTATO}}": html.escape(l.get("contato", f"WhatsApp {l['whatsapp']}")),
        "{{REGISTRO}}": html.escape(l.get("registro", "")),
        "{{WA_NUMERO}}": wa,
        "{{NOME}}": html.escape(l["nome"]),
        "{{BAIRRO}}": html.escape(l["bairro"]),
        "{{SLOGAN}}": html.escape(l["slogan"]),
        "{{SOBRE}}": html.escape(l["sobre"]),
        "{{NOTA}}": l["nota"],
        "{{AVALIACOES}}": str(l["avaliacoes"]),
        "{{ENDERECO}}": html.escape(l["endereco"]),
        "{{TELEFONE}}": html.escape(l["whatsapp"]),
        "{{WA_LINK}}": wa_link,
        "{{MAPS_EMBED}}": f"https://www.google.com/maps?q={maps_q}&output=embed",
        "{{MAPS_LINK}}": f"https://www.google.com/maps/search/?api=1&query={maps_q}",
        "{{HORARIOS}}": horarios_html(l["horarios"]),
        "{{SERVICOS}}": servicos_html(l["servicos"]),
        "{{FONTS}}": l.get("fonts", ""),
        "{{SERVICOS_TITULO}}": html.escape(l["servicos_titulo"]),
        "{{SOBRE_TITULO}}": html.escape(l["sobre_titulo"]),
        "{{FINAL}}": html.escape(l["final"]),
    }
    for k, v in rep.items():
        out = out.replace(k, v)
    assert "{{" not in out, f"campo sem valor em {l['slug']}"
    d = os.path.join(AQUI, "..", l["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(out)
    print("ok", l["slug"])
