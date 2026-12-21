"""Pravi magento/poklon-kartica-magento.html iz index.html.

Pokretanje (iz foldera poklon-kartica):  python3 napravi_magento.py

Šta radi:
- uzima samo sadržaj stranice (bez <html>, <head>, <body>), jer header i footer daje Magento tema;
- sav CSS zatvara u #djak-poklon, da ne dira header, meni i footer teme;
- rem pretvara u px, jer neke teme (npr. Luma) menjaju osnovnu veličinu fonta;
- formu za firme šalje preko Magento kontakt forme (/contact/index/post/).
"""
import re
from pathlib import Path

OMOT = "#djak-poklon"
src = Path(__file__).with_name("index.html").read_text(encoding="utf-8")

css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
telo = re.search(r"<body>(.*?)</body>", src, re.S).group(1)


# ---------- CSS ----------
def rem_u_px(t):
    return re.sub(r"(?<![\w.-])(\d*\.?\d+)rem\b", lambda m: f"{float(m.group(1)) * 16:g}px", t)


def skopiraj_selektor(sel):
    sel = sel.strip()
    if sel in (":root", "body"):
        return OMOT
    if sel == "*":
        return f"{OMOT},{OMOT} *"
    if sel == "html":
        return None
    return f"{OMOT} {sel}"


def obradi(blok):
    """Prolazi kroz CSS blok i dodaje omotač svakom selektoru."""
    izlaz, i = [], 0
    while i < len(blok):
        j = blok.find("{", i)
        if j == -1:
            break
        glava = blok[i:j].strip()
        # pronađi odgovarajuću zatvorenu zagradu
        dubina, k = 1, j + 1
        while dubina:
            dubina += {"{": 1, "}": -1}.get(blok[k], 0)
            k += 1
        unutra = blok[j + 1 : k - 1]
        glava = re.sub(r"/\*.*?\*/", "", glava, flags=re.S).strip()
        if glava.startswith("@media"):
            izlaz.append(f"{glava}{{{obradi(unutra)}}}")
        elif glava.startswith("@keyframes"):
            ime = glava.split()[1]
            izlaz.append(f"@keyframes dp-{ime}{{{unutra}}}")
        else:
            selektori = [s for s in (skopiraj_selektor(x) for x in glava.split(",")) if s]
            if selektori:
                izlaz.append(f"{','.join(selektori)}{{{unutra}}}")
        i = k
    return "\n".join(izlaz)


css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
css = obradi(css)
css = re.sub(r"animation:(klizi|trepni)\b", r"animation:dp-\1", css)
css = rem_u_px(css)
# zaštita od stilova teme koji bi mogli da procure u naše elemente
css += f"""
{OMOT}{{font-size:16px;text-align:left}}
{OMOT} h1,{OMOT} h2,{OMOT} h3{{color:inherit}}
{OMOT} .dugme,{OMOT} .dugme:visited,{OMOT} .dugme:hover{{text-decoration:none;box-shadow:none;text-shadow:none;border-radius:0;line-height:1.2}}
{OMOT} ol,{OMOT} ul{{margin-top:0}}
{OMOT} .postupak li,{OMOT} .mini-koraci li,{OMOT} .prilike li{{margin:0}}
{OMOT} .prilike{{margin-bottom:32px}}
{OMOT} label{{font-weight:700}}
/* Magento okvir oko sadržaja: stranica ide od ivice do ivice. Radi na bilo kom URL ključu. */
body:has({OMOT}) .page-main{{max-width:none;padding-left:0;padding-right:0}}
body:has({OMOT}) .columns .column.main{{padding:0;float:none;width:100%}}
body:has({OMOT}) .page-title-wrapper{{display:none}}
[data-content-type="row"]:has({OMOT}),
[data-content-type="row"]:has({OMOT}) > div,
[data-content-type="html"]:has({OMOT}){{padding:0!important;margin:0!important;max-width:none!important}}
"""

# ---------- HTML ----------
telo = re.sub(r"style=\"[^\"]*\"", lambda m: rem_u_px(m.group(0)), telo)
telo = telo.replace('<header class="hero">', '<div class="hero">').replace("</header>", "</div>")
telo = telo.replace("<main>", '<div class="sadrzaj-stranice">').replace("</main>", "</div>")

# forma ide na Magento kontakt formu
telo = telo.replace(
    '<form class="forma pojava" id="upit" novalidate>',
    '<form class="forma pojava" id="upit" novalidate method="post" action="/contact/index/post/">\n'
    '          <input type="hidden" name="name" value="">\n'
    '          <input type="hidden" name="telephone" value="">\n'
    '          <input type="hidden" name="comment" value="">\n'
    '          <input type="hidden" name="hideit" value="">',
)
# e-mail polje se u Magento kontakt formi zove „email“, što već jeste
stari_submit = re.search(
    r"  /\* ---------- forma za firme ---------- \*/.*?\n  \}\);\n", telo, re.S
).group(0)
novi_submit = r"""  /* ---------- forma za firme: šalje se preko Magento kontakt forme ---------- */
  const forma = document.getElementById('upit');
  forma.addEventListener('submit', e => {
    e.preventDefault();
    const lose = [...forma.querySelectorAll('[required]')].find(p => !p.value.trim() || !p.checkValidity());
    if (lose){ lose.focus(); lose.reportValidity && lose.reportValidity(); return; }
    const v = id => document.getElementById(id).value.trim();
    forma.elements.name.value = v('f-ime') + ' (' + v('f-firma') + ')';
    forma.elements.telephone.value = v('f-tel');
    forma.elements.comment.value = [
      'UPIT ZA POKLON KARTICE (firme)',
      'Firma: ' + v('f-firma'),
      'Kontakt osoba: ' + v('f-ime'),
      'Telefon: ' + (v('f-tel') || '-'),
      'E-mail: ' + v('f-mail'),
      'Broj kartica: ' + v('f-broj'),
      'Iznos po kartici: ' + (v('f-iznos') ? v('f-iznos') + ' RSD' : '-'),
      'Napomena: ' + (v('f-poruka') || '-')
    ].join('\n');
    /* Magento traži form_key; obično ga sam doda, a ako nije, uzimamo ga iz kolačića */
    if (!forma.elements.form_key){
      const m = document.cookie.match(/(?:^|; )form_key=([^;]+)/);
      if (m){ const k = document.createElement('input'); k.type = 'hidden'; k.name = 'form_key'; k.value = decodeURIComponent(m[1]); forma.appendChild(k); }
    }
    forma.querySelector('button[type="submit"]').disabled = true;
    HTMLFormElement.prototype.submit.call(forma);
  });
"""
telo = telo.replace(stari_submit, novi_submit)
assert "Magento kontakt forme" in telo

fontovi = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    + re.search(r'<link href="https://fonts\.googleapis\.com/css2[^>]+>', src).group(0)
)

izlaz = f"""<!-- Đak Sport poklon kartica: sadržaj za Magento CMS stranicu. Napravljeno iz index.html skriptom napravi_magento.py. Ne menjajte ručno. -->
{fontovi}
<style>
{css}
</style>
<div id="djak-poklon">
{telo.strip()}
</div>
"""
assert "{{" not in izlaz, "Magento bi {{ protumačio kao direktivu"
cilj = Path(__file__).with_name("magento") / "poklon-kartica-magento.html"
cilj.parent.mkdir(exist_ok=True)
cilj.write_text(izlaz, encoding="utf-8")
print(f"Napravljeno: {cilj} ({len(izlaz.encode()) // 1024} KB)")
