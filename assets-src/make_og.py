"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
import sys; sys.path.insert(0, str(HERE))
import importlib.util
_s = importlib.util.spec_from_file_location("b", HERE / "build.py")
src = (HERE / "build.py").read_text()
exec(src.split("I = {")[0].split("SITE =")[0] + "\n" + "\n".join(l for l in src.split("I = {")[0].splitlines() if not l.startswith(("SITE","OG_VER","PREVIEW"))))
FOLHA = folha(9)
MARCA = monograma("#E0CFAC", 2).replace("<svg ", "<svg class=\"mg\" ", 1)
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Gloock&family=Urbanist:wght@500;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#2F3626;color:#F6F0E4;font-family:Urbanist,sans-serif;position:relative}}
.f{{position:absolute;width:520px;left:-120px;top:-150px;color:#1F241A;filter:blur(6px);transform:rotate(150deg)}}
.f2{{left:auto;right:330px;top:auto;bottom:-260px;width:380px;transform:rotate(-15deg)}}
.txt{{position:absolute;left:72px;top:70px;width:600px}}
.mg{{width:96px;height:96px;color:#E0CFAC}}
h1{{font-family:Gloock,serif;font-weight:400;font-size:66px;line-height:1.02;letter-spacing:.06em;text-transform:uppercase;margin-top:22px}}
.ha{{font-size:22px;letter-spacing:.5em;text-transform:uppercase;color:#E0CFAC;margin-top:12px;font-weight:700}}
p{{font-size:30px;margin-top:30px;line-height:1.3;color:#F6F0E4}}
.selos{{display:flex;gap:14px;margin-top:30px}}
.selos span{{background:#E0CFAC;color:#1F241A;border-radius:999px;padding:10px 20px;font-size:23px;font-weight:700}}
.foto{{position:absolute;right:-40px;top:55px;width:520px;height:520px;border-radius:50%;overflow:hidden;border:0}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:50% 30%}}
.anel{{position:absolute;right:-90px;top:5px;width:620px;height:620px;color:#E0CFAC}}
</style></head><body>
<span class="f">{FOLHA}</span><span class="f f2">{FOLHA}</span>
<div class="foto"><img src="{IMG}/cachos-cobre.jpg"></div>
<svg class="anel" viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width=".5"><path d="M86.4 21.7A47 47 0 1 0 84 80.2"/><path d="M84.2 56V96M87.6 56V96"/></svg>
<div class="txt">{MARCA}<h1>Gisele<br>Rodrigues</h1><div class="ha">Hair Artist · Dublin 1</div>
<p>Curls, copper, blondes and Brazilian straightening on Talbot Street.</p>
<div class="selos"><span>5.0 on Fresha</span><span>15 years</span></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
