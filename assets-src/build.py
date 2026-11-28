"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://giselerodrigues.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Monograma "G" da Gisele Rodrigues, redesenhado em vetor a partir dos destaques do Instagram:
# arco fino quase fechado com ponta no alto à direita e duas hastes verticais paralelas embaixo à direita.
G_ARCO = "M73.58 26.86A36 36 0 1 0 72 74.9"
G_PONTA = "M76.28 30.08L74.88 25.77L72.28 27.95Z"
G_HASTES = "M72.2 52V86M76.6 52V86"
def monograma(cor="currentColor", traco=1.7):
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true" fill="none" stroke="{cor}" stroke-width="{traco}" stroke-linecap="square">'
            f'<path d="{G_ARCO}"/><path d="{G_HASTES}"/><path d="{G_PONTA}" fill="{cor}" stroke="none"/></svg>')
MARCA = monograma()
ICONE = ('<svg viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="22" fill="#2F3626"/>'
         f'<g transform="translate(5 1)" fill="none" stroke="#E0CFAC" stroke-width="4.4"><path d="{G_ARCO}"/><path d="{G_HASTES}"/></g></svg>')

# Folha de monstera para as sombras (mesma folhagem dos destaques da marca).
FOLHA = ('<svg viewBox="0 0 200 210" aria-hidden="true"><defs><mask id="MID" maskUnits="userSpaceOnUse">'
         '<path d="M100 196C58 178 8 136 12 84 16 36 58 8 100 30 142 8 184 36 188 84 192 136 142 178 100 196Z" fill="#fff"/>'
         '<g stroke="#000" stroke-width="8" stroke-linecap="round">'
         '<path d="M84 52 22 40M86 80 8 84M86 108 14 128M90 136 36 166M116 52 178 40M114 80 192 84M114 108 186 128M110 136 164 166"/></g>'
         '<g fill="#000"><ellipse cx="74" cy="66" rx="5" ry="9" transform="rotate(-70 74 66)"/><ellipse cx="126" cy="66" rx="5" ry="9" transform="rotate(70 126 66)"/>'
         '<ellipse cx="72" cy="122" rx="5" ry="10" transform="rotate(-55 72 122)"/><ellipse cx="128" cy="122" rx="5" ry="10" transform="rotate(55 128 122)"/></g>'
         '</mask></defs><rect width="200" height="200" fill="currentColor" mask="url(#MID)"/>'
         '<path d="M100 196V240" stroke="currentColor" stroke-width="7"/></svg>')

def folha(i):
    return FOLHA.replace("MID", f"mf{i}")

I = {
 "MARCA": MARCA,
 "FOLHA1": folha(1), "FOLHA2": folha(2), "FOLHA3": folha(3), "FOLHA4": folha(4), "FOLHA5": folha(5),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 "CAL": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "SETA_E": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
 "SETA_D": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>',
 # fios: liso, ondulado, cacheado, crespo
 "FIO_LISO": '<svg viewBox="0 0 40 56" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 4v48M20 4v48M28 4v48"/></svg>',
 "FIO_ONDA": '<svg viewBox="0 0 40 56" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M10 4c6 8-6 16 0 24s-6 16 0 24M20 4c6 8-6 16 0 24s-6 16 0 24M30 4c6 8-6 16 0 24s-6 16 0 24"/></svg>',
 "FIO_CACHO": '<svg viewBox="0 0 40 56" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M14 4c8 2 8 9 0 10s-8 8 0 10 8 9 0 10-8 8 0 10 4 6 0 8"/><path d="M27 6c7 2 7 8 0 9s-7 8 0 9 7 8 0 9-7 8 0 9"/></svg>',
 "FIO_CRESPO": '<svg viewBox="0 0 40 56" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 4l5 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 5 4"/><path d="M25 6l5 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
svg_arquivo = lambda s: s.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', '')
(SITE_DIR / "favicon.svg").write_text(svg_arquivo(ICONE), encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(svg_arquivo(monograma("#2F3626")), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
