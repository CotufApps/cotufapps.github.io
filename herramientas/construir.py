import sys, os, re, markdown
src, out = sys.argv[1], sys.argv[2]
pages = {
 "legal/lector/privacidad": ("privacidad-lector.md","es"),
 "legal/lector/condiciones": ("condiciones-lector-v1.md","es"),
 "legal/lector/condiciones/v1": ("condiciones-lector-v1.md","es"),
 "en/legal/lector/privacy": ("privacidad-lector-en.md","en"),
 "en/legal/lector/terms": ("condiciones-lector-v1-en.md","en"),
 "en/legal/lector/terms/v1": ("condiciones-lector-v1-en.md","en"),
}
CSS="body{font:17px/1.6 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem;color:#222}h1{line-height:1.2}table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:.3rem .5rem;vertical-align:top}a{color:#0b57d0}@media(prefers-color-scheme:dark){body{background:#121212;color:#ddd}a{color:#8ab4f8}}"
def page(title, body, lang):
    return f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>'
for path,(f,lang) in pages.items():
    txt=open(os.path.join(src,f),encoding="utf-8").read()
    lines=txt.splitlines()
    while lines and (lines[0].startswith(">") or not lines[0].strip()): lines.pop(0)
    md="\n".join(lines)
    title=re.search(r"^# (.+)$",md,re.M).group(1)
    html=markdown.markdown(md,extensions=["tables","sane_lists"])
    html=re.sub(r"(https://[^\s<)]+)",lambda m:m.group(1) if 'href' in m.string[max(0,m.start()-6):m.start()] else f'<a href="{m.group(1)}">{m.group(1)}</a>',html)
    d=os.path.join(out,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w",encoding="utf-8").write(page(title,html,lang))
idx='<h1>Cotufapps</h1><p>Aplicaciones móviles que funcionan en tu teléfono, sin servidores.</p><h2>Lector con voz</h2><ul><li><a href="/legal/lector/privacidad/">Política de privacidad</a></li><li><a href="/legal/lector/condiciones/">Condiciones de uso</a></li><li><a href="/en/legal/lector/privacy/">Privacy policy (English)</a></li><li><a href="/en/legal/lector/terms/">Terms of use (English)</a></li></ul>'
open(os.path.join(out,"index.html"),"w",encoding="utf-8").write(page("Cotufapps",idx,"es"))
open(os.path.join(out,".nojekyll"),"w").close()
