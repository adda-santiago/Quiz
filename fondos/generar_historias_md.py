# Regenera fondos/HISTORIAS.md desde lista.json y PROMPTS-HISTORIAS.md. Uso: python3 fondos/generar_historias_md.py (desde la raíz del repo)
import json,re
d=json.load(open('fondos/lista.json'))
pr=open('fondos/PROMPTS-HISTORIAS.md').read()
secs=re.findall(r'^## \d+\..*?· `([\w-]+)`',pr,re.M)
H=d['historias']; I=d['imagenes']
def fila(n,h):
    lam=[i for i in I if i['archivo'].startswith(h['id']+'-')]
    otras=[i for i in I if h['id'] in (i.get('historias') or []) and not i['archivo'].startswith(h['id']+'-')]
    est='✅ Hecha' if lam else ('📝 Prompts listos' if h['id'] in secs else '⏳ Pendiente')
    if lam: l=str(len(lam))
    elif h['id'] in secs:
        m=re.search(r'^## \d+\..*?· `'+re.escape(h['id'])+r'`\n(.*?)(?=^## |\Z)',pr,re.M|re.S); l=f"({len(re.findall(r'^\*\*'+re.escape(h['id'])+r'-\d+',m.group(1),re.M))} por hacer)"
    else: l='—'
    if otras: l+=f" (+{len(otras)} fondo{'s' if len(otras)>1 else ''})"
    return f"| {n} | {h['nombre']} | {h['ref']} | {est} | {l} | `{h['id']}` |"
out=["# Historias bíblicas — láminas para la galería","",
"Lista de todas las historias que vamos a ilustrar, en el orden en que se hacen (el orden de la Biblia).",
"Cada historia es un grupo de láminas `<id>-01.jpg`, `<id>-02.jpg`… en la carpeta `fondos/`, que aparecen en la galería de la app (Historias → nombre de la historia) y con «Diapositivas de una historia».","",
"- ✅ **Hecha**: las láminas ya están en la galería.",
"- 📝 **Prompts listos**: los prompts están en [`PROMPTS-HISTORIAS.md`](PROMPTS-HISTORIAS.md), faltan las imágenes.",
"- ⏳ **Pendiente**: todavía no hay prompts.",
"- «+ fondos»: además hay fondos generales de esa historia (ver [`PROMPTS.md`](PROMPTS.md)).",""]
hechas=[h for h in H if any(i['archivo'].startswith(h['id']+'-') for i in I)]
nl=sum(1 for i in I if i['tipo']=='historia')
out+=[f"**Avance:** {len(hechas)} de {len(H)} historias hechas · {nl} láminas de historias · {len(I)} imágenes en total en la galería.",""]
n=0
for t,nom in (('AT','Antiguo Testamento'),('NT','Nuevo Testamento')):
    out+=[f"## {nom}","","| # | Historia | Pasaje | Estado | Láminas | id |","|---|---|---|---|---|---|"]
    for h in [h for h in H if h['testamento']==t]: n+=1; out.append(fila(n,h))
    out.append("")
out+=["---","","_Esta lista se actualiza cada vez que se cargan las láminas de una historia._",""]
open('fondos/HISTORIAS.md','w').write("\n".join(out))
