# arquivo: arrumar_ferramentas.py
# 🧰 Arrumar ferramentas (versão pronta) — Escolha o .zip do projeto com muitas ferramentas HTML (ou o que o 🧩 Montar criou): tira as igualzinhas, fica só a versão mais nova de cada (TSX A/B/C → a C), dá o nome de dentro ao "download (3)" e cria a pasta versao-pronta/ limpa (index com cartões + ferramentas/). Nada é apagado.
# Feito para o AI Studio / Mini SK (▶ Rodar). Funciona sem IA.
import os, sys, shutil, subprocess, time
WIN = os.name == "nt"
try: sys.stdout.reconfigure(errors="replace"); sys.stderr.reconfigure(errors="replace")
except Exception: pass
CASA = os.path.expanduser("~")
DOWN = os.environ.get("SK_DOWN") or next((p for p in [os.path.join(CASA, "Downloads"), os.path.join(CASA, "storage", "downloads"), "/sdcard/Download"] if os.path.isdir(p)), CASA)
def escolher(titulo, tipos=None, varios=False, pasta=False):
    """Abre a janelinha do Windows para escolher. No AI Studio do celular, usa os arquivos que você escolheu antes de rodar."""
    e = os.environ.get("SK_ESCOLHIDOS")
    if e:
        import json as _j
        l = _j.loads(e)
        if pasta: return os.path.dirname(l[0]) if l else None
        if tipos and l:
            pats = [p.lower() for t in tipos for p in t[1].split()]
            l2 = [x for x in l if "*.*" in pats or (os.path.splitext(x)[1] and ("*" + os.path.splitext(x)[1].lower()) in pats)]
            if l2: l = l2
            else: return [] if varios else None
        return l if varios else (l[0] if l else None)
    try:
        import tkinter as tk
        from tkinter import filedialog
        r = tk.Tk(); r.withdraw(); r.attributes("-topmost", True)
        if pasta: v = filedialog.askdirectory(title=titulo, initialdir=DOWN)
        elif varios: v = list(filedialog.askopenfilenames(title=titulo, initialdir=DOWN, filetypes=tipos or [("Todos", "*.*")]))
        else: v = filedialog.askopenfilename(title=titulo, initialdir=DOWN, filetypes=tipos or [("Todos", "*.*")])
        r.destroy()
        return v or None
    except Exception:
        return None
def abrir_pasta(p):
    try:
        if WIN: os.startfile(p)
        elif shutil.which("termux-open"): subprocess.run(["termux-open", p])
    except Exception: pass
def garantir(pacote, modulo=None):
    try:
        return __import__(modulo or pacote)
    except ImportError:
        print("Instalando", pacote, "(só desta vez)...")
        subprocess.run([sys.executable, "-m", "pip", "install", "--user", "--quiet", pacote])
        return __import__(modulo or pacote)

import re, zipfile, glob
TEXTO = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".md", ".json", ".html", ".htm", ".txt", ".vue")
PULAR = re.compile(r"(^|/)(node_modules|dist|build|\.git|\.cache|\.next|coverage|attached_assets)(/|$)")
def pegar_projeto(titulo):
    """Escolhe o .zip (ou a pasta) do projeto. Devolve (nome, {caminho: texto}, pasta_ou_None)."""
    z = escolher(titulo + " — escolha o .zip (Cancelar = escolher pasta)", [("ZIP", "*.zip")])
    pasta = None
    if not z:
        pasta = escolher("Ou escolha a PASTA do projeto", pasta=True)
    if not z and not pasta:
        zs = sorted(glob.glob(os.path.join(DOWN, "*.zip")), key=os.path.getmtime)
        if not zs: print("Não achei .zip em", DOWN); print("PRONTO"); sys.exit()
        z = zs[-1]; print("Usei o .zip mais novo:", z)
    arqs = {}
    if z:
        nome = os.path.splitext(os.path.basename(z))[0]
        with zipfile.ZipFile(z) as zz:
            ns = [n for n in zz.namelist() if not n.endswith("/")]
            raiz = ns[0].split("/")[0] + "/" if ns and all("/" in n and n.split("/")[0] == ns[0].split("/")[0] for n in ns) else ""
            for n in ns:
                c = n[len(raiz):]
                if c and c.lower().endswith(TEXTO) and not PULAR.search(c):
                    try: arqs[c] = zz.read(n).decode("utf-8", "replace")
                    except Exception: pass
    else:
        nome = os.path.basename(pasta.rstrip("/\\"))
        for r, ds, fs in os.walk(pasta):
            for f in fs:
                c = os.path.relpath(os.path.join(r, f), pasta).replace("\\", "/")
                if c.lower().endswith(TEXTO) and not PULAR.search(c):
                    try: arqs[c] = open(os.path.join(r, f), encoding="utf-8", errors="replace").read()
                    except Exception: pass
    print("Projeto:", nome, "-", len(arqs), "arquivo(s) de código/texto")
    return nome, arqs, (z or pasta)
def linha_de(texto, pos): return texto.count("\n", 0, pos) + 1

import json, hashlib, html as H
nome, A, origem = pegar_projeto("Arrumar ferramentas (versão pronta)")
MOLDE = '<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>__TITULO__</title>\n<link rel="manifest" href="manifest.json"><meta name="theme-color" content="#0f172a">\n<style>html,body{overscroll-behavior:none}:root{--bg:#0f172a;--bg2:#16213a;--tx:#e6edf8;--mu:#94a3b8;--ln:#334155;--ac:#2563eb}@media (prefers-color-scheme:light){:root{--bg:#f8fafc;--bg2:#fff;--tx:#0f172a;--mu:#64748b;--ln:#cbd5e1}}\nbody{margin:0;background:var(--bg);color:var(--tx);font:15px/1.4 system-ui,sans-serif}header{padding:10px 14px;background:var(--bg2);border-bottom:1px solid var(--ln);position:sticky;top:0;z-index:2}h1{font-size:18px;margin:0 0 6px}\n#busca{width:100%;box-sizing:border-box;font-size:16px;padding:8px 10px;border-radius:9px;border:1px solid var(--ln);background:var(--bg);color:var(--tx)}main{padding:10px 14px 40px;max-width:900px;margin:0 auto}\n.c{display:block;width:100%;text-align:left;background:var(--bg2);color:var(--tx);border:1px solid var(--ln);border-radius:12px;padding:12px;margin:8px 0;font:inherit;cursor:pointer}.c b{font-size:16px}.c small{display:block;color:var(--mu);margin-top:3px}\n#tela{position:fixed;inset:0;background:var(--bg);display:none;flex-direction:column;z-index:5}#tela.on{display:flex}.bar{display:flex;gap:8px;align-items:center;padding:6px 8px;background:var(--bg2);border-bottom:1px solid var(--ln)}\n.bar button,.bar label{font:15px system-ui;padding:8px 12px;border-radius:9px;border:1px solid var(--ln);background:var(--bg);color:var(--tx);cursor:pointer}#nome{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#quadros{flex:1;position:relative}#quadros iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:#fff}</style></head><body>\n<header><h1>🧰 __TITULO__</h1><input id="busca" type="search" placeholder="🔍 Procurar ferramenta"></header>\n<main id="lista"></main>\n<div id="tela"><div class="bar"><button id="volta">← Voltar</button><b id="nome"></b><label id="lb-arq" hidden>📂 Arquivo<input type="file" id="arq" hidden></label><button id="rec" title="Recarregar">⟳</button></div><div id="quadros"></div></div>\n<script src="ferramentas/__ID__.js"></script>\n<script>\n(function(){var L=window.CB_FERRAMENTAS||[],vivos={},atual=null,$=function(i){return document.getElementById(i)};\nfunction esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}\nfunction pintar(){var q=$("busca").value.trim().toLowerCase();$("lista").innerHTML=L.map(function(t,i){return(!q||(t.nome+" "+(t.desc||"")).toLowerCase().indexOf(q)>=0)?\'<button class="c" data-i="\'+i+\'"><b>\'+esc(t.icone||"🧰")+" "+esc(t.nome)+"</b><small>"+esc(t.desc||"")+"</small></button>":""}).join("")||"<p>Nenhuma ferramenta.</p>"}\nfunction semChiclete(h){var t="<style>html,body{overscroll-behavior:none}<\\/style>",m=/<head[^>]*>/i.exec(h);return m?h.slice(0,m.index+m[0].length)+t+h.slice(m.index+m[0].length):t+h}\nfunction abrir(i){atual=L[i];$("nome").textContent=(atual.icone||"")+" "+atual.nome;for(var k in vivos)vivos[k].style.display=(k==atual.id?"":"none");if(!vivos[atual.id]){var f=document.createElement("iframe");f.setAttribute("allow","clipboard-read; clipboard-write; microphone; camera; fullscreen");f.srcdoc=semChiclete(atual.html);$("quadros").appendChild(f);vivos[atual.id]=f}$("lb-arq").hidden=!atual.alimenta;$("tela").className="on";try{history.pushState({t:1},"")}catch(e){}}\nfunction fechar(){$("tela").className=""}\n$("lista").onclick=function(e){var c=e.target.closest("[data-i]");if(c)abrir(+c.dataset.i)};$("busca").oninput=pintar;$("volta").onclick=function(){fechar();try{history.back()}catch(e){}};\naddEventListener("popstate",fechar);$("rec").onclick=function(){var f=atual&&vivos[atual.id];if(f)f.srcdoc=f.srcdoc};\n$("arq").onchange=function(e){var f=e.target.files[0];e.target.value="";if(!f||!atual)return;try{vivos[atual.id].contentWindow.__hub.abrir(f,"A")}catch(er){alert("Esta ferramenta não aceitou o arquivo: "+er.message)}};\npintar();if("serviceWorker" in navigator&&/^https?:$/.test(location.protocol))navigator.serviceWorker.register("sw.js").catch(function(){});})();\n</script>\n</body></html>\n'
RUIM = re.compile(r"^(download|downloads|file|arquivo|untitled|sem[\s_-]?t[ií]tulo|sem[\s_-]?nome|pasted.*|code|c[oó]digo|index|page|p[aá]gina|novo|new|copy|c[oó]pia|documento|teste|test|[a-f0-9]{8,}|\d+)$", re.I)
def limpo_nome(n):
    n = re.sub(r"\s*\(\d+\)\s*$", "", n).strip()
    n = re.sub(r"[-_ ]\d{1,2}[-_]\d{1,2}([-_][a-z]{1,2})?([-_ ]\d)?$", "", n, flags=re.I).strip()
    return re.sub(r"(\w)[-_](?=\w)", r"\1 ", n).strip()
def titulo_de(h):
    m = re.search(r"<title[^>]*>\s*([^<]{2,90}?)\s*</title>", h, re.I)
    return re.sub(r"\s+", " ", H.unescape(m.group(1))).strip() if m else ""
def slug(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40] or "ferramenta"
def peso(s):
    m = re.search(r"(\d{1,2})[-_/](\d{1,2})(?:[-_]([a-z]{1,2}))?", s, re.I)
    return (int(m.group(2)) * 10**6 + int(m.group(1)) * 10**4 + (int(m.group(3), 36) if m.group(3) else 0)) if m else 0
fichas = []
for c, t in A.items():
    if re.match(r"(saida|_antigo|versao-pronta|node_modules)/", c): continue
    if re.match(r"(.*/)?ferramentas/[^/]+\.js$", c) and "CB_FERRAMENTAS" in t:
        i = t.find(".push(")
        try: f = json.loads(t[i + 6:t.rindex(")")])
        except Exception: continue
        fichas.append({"de": c, "nome": f.get("nome") or "", "icone": f.get("icone") or "🧰", "desc": f.get("desc") or "", "alimenta": bool(f.get("alimenta")), "html": f.get("html") or "", "arq": os.path.basename(c)[:-3]})
    elif c.lower().endswith((".html", ".htm")) and not re.search(r"(^|/)(index|hub)\.html?$", c, re.I):
        fichas.append({"de": c, "nome": "", "icone": "🧰", "desc": "", "alimenta": False, "html": t, "arq": os.path.splitext(os.path.basename(c))[0]})
print("Achei", len(fichas), "ferramenta(s) (HTML soltos + ferramentas/*.js)")
if not fichas: print("Nada para arrumar. Ponha os HTML no projeto (ou rode o 🧩 Montar)."); print("PRONTO"); sys.exit()
# 1) igualzinhas: fica a de caminho mais curto
vistos, iguais, unicas = {}, [], []
for f in sorted(fichas, key=lambda f: (len(f["de"]), f["de"])):
    k = hashlib.sha1(re.sub(r"\s+", " ", f["html"]).strip().encode("utf-8", "replace")).hexdigest()
    if k in vistos: iguais.append((f["de"], vistos[k])); continue
    vistos[k] = f["de"]; unicas.append(f)
# 2) nome: o de dentro quando o do arquivo é aleatório; sem "-10-12-a" e "(2)"
for f in unicas:
    bruto = f["nome"] or f["arq"]
    base_nome = limpo_nome(bruto)
    if not base_nome or RUIM.match(re.sub(r"\s+", "", base_nome)): base_nome = titulo_de(f["html"]) or base_nome or f["arq"]
    f["mostra"] = base_nome
    f["familia"] = slug(limpo_nome(f["arq"])) if not RUIM.match(limpo_nome(f["arq"]).replace(" ", "")) else slug(base_nome)
    f["peso"] = peso(f["arq"] + " " + (f["nome"] or ""))
# 3) de cada família, fica a mais nova (data/letra no nome); empate = a maior
fam = {}
for f in unicas: fam.setdefault(f["familia"], []).append(f)
fica, velhas = [], []
for k, l in fam.items():
    l.sort(key=lambda f: (f["peso"], len(f["html"])), reverse=True)
    fica.append(l[0]); velhas += [(x["de"], l[0]["de"]) for x in l[1:]]
fica.sort(key=lambda f: f["mostra"].lower())
# 4) a pasta limpa
saida = os.path.join(DOWN, "versao-pronta"); 
if os.path.isdir(saida): shutil.rmtree(saida)
os.makedirs(os.path.join(saida, "ferramentas"))
ids, usados = [], set()
for f in fica:
    i = slug(f["mostra"]); n = 2
    while i in usados: i = slug(f["mostra"]) + "-" + str(n); n += 1
    usados.add(i); ids.append(i)
    ficha = {"id": i, "nome": f["mostra"], "icone": f["icone"], "desc": f["desc"], "alimenta": f["alimenta"], "html": f["html"]}
    js = "/* %s — versão pronta (veio de %s) */\n(window.CB_FERRAMENTAS = window.CB_FERRAMENTAS || []).push(%s);\n" % (f["mostra"].replace("*/", ""), f["de"].replace("*/", ""), json.dumps(ficha, ensure_ascii=False).replace("</script", "<\\/script"))
    open(os.path.join(saida, "ferramentas", i + ".js"), "w", encoding="utf-8").write(js)
open(os.path.join(saida, "ferramentas", "ordem.txt"), "w", encoding="utf-8").write("\n".join(ids) + "\n")
tit = H.escape(nome)
idx = MOLDE.replace("__TITULO__", tit).replace('<script src="ferramentas/__ID__.js"></script>', "\n".join('<script src="ferramentas/%s.js"></script>' % i for i in ids))
open(os.path.join(saida, "index.html"), "w", encoding="utf-8").write(idx)
json.dump({"name": nome, "short_name": nome[:12], "start_url": "./index.html", "scope": "./", "display": "standalone", "background_color": "#0f172a", "theme_color": "#0f172a", "icons": []}, open(os.path.join(saida, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(saida, "sw.js"), "w", encoding="utf-8").write("const C='vp-%d';self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['./','./index.html'%s])).then(()=>self.skipWaiting()))});self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(C).then(k=>k.put(e.request,c))}return r}).catch(()=>caches.match(e.request).then(r=>r||caches.match('./index.html'))))});\n" % (int(time.time()), "".join(",'./ferramentas/%s.js'" % i for i in ids)))
rel = ["# 🧰 Versão pronta — " + nome, "", "## ✅ Ficaram (%d)" % len(fica)] + ["- %s  ← %s" % (f["mostra"], f["de"]) for f in fica]
rel += ["", "## 🔁 Versões mais velhas que ficaram de fora (%d)" % len(velhas)] + ["- %s (ficou: %s)" % x for x in velhas]
rel += ["", "## 🟰 Igualzinhas que ficaram de fora (%d)" % len(iguais)] + ["- %s = %s" % x for x in iguais]
open(os.path.join(saida, "RELATORIO.md"), "w", encoding="utf-8").write("\n".join(rel) + "\n")
print("\n✅ Ficaram %d de %d (tirei %d versões velhas e %d igualzinhas)." % (len(fica), len(fichas), len(velhas), len(iguais)))
for f in fica[:80]: print("  🧰", f["mostra"])
print("\nPasta:", saida, "— abra versao-pronta/index.html. O que ficou de fora está no RELATORIO.md (nada foi apagado do projeto).")
abrir_pasta(saida)
print("PRONTO")
