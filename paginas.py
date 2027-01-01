"""Páginas por assunto (/assuntos/<slug>/), geradas a partir do próprio body.html.

Fonte única: o texto dos nichos (seção "Áreas do direito"), dos prazos e das dúvidas
frequentes continua sendo editado só em src/body.html. Este módulo só reorganiza esse
conteúdo já aprovado em uma página por assunto, para busca no Google e leitura no celular.
Nenhum texto jurídico novo é criado aqui.
"""
import html, json, re, unicodedata
from urllib.parse import quote

# Mesmo script da logo em src/app.js (manter os dois iguais)
LOGO_JS = '(function(){var b=document.querySelector(".top .brand");if(!b)return;var calmo=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;\nif(!calmo){try{if(!sessionStorage.getItem("wbIntro")){b.classList.add("intro");sessionStorage.setItem("wbIntro","1");}}catch(e){b.classList.add("intro");}}\nvar t,on=null;function ajusta(){var c=window.scrollY>140;if(c!==on){on=c;b.classList.toggle("compacta",c);}}\nfunction abre(ms){clearTimeout(t);b.classList.remove("compacta");on=null;if(ms)t=setTimeout(ajusta,ms);}\naddEventListener("scroll",function(){if(!b.matches(":hover"))ajusta();},{passive:true});ajusta();\nb.addEventListener("mouseenter",function(){abre();});b.addEventListener("mouseleave",function(){abre(400);});\nb.addEventListener("focus",function(){abre();});b.addEventListener("blur",function(){abre(400);});\nb.addEventListener("touchstart",function(){abre(3000);},{passive:true});})();\n'

ASSUNTO_WA = 'assunto'   # parâmetro lido pelo app.js para já escolher o assunto no WhatsApp


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def texto(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def _nichos(body):
    cards = {m.group(1): m for m in re.finditer(
        r'<button type="button" class="nc" style="--c:([^;]+);--f:([^"]+)"[^>]*aria-controls="(np-\d+)"><span class="nc-ico ico (ico-[\w-]+)"', body)}
    cores = {m.group(3): (m.group(1), m.group(2), m.group(4)) for m in cards.values()}
    out = []
    for m in re.finditer(r'<div class="np[^"]*" id="(np-\d+)" role="region" aria-label="([^"]+)">(.*?)\n      </div>', body, re.S):
        pid, nome, blk = m.group(1), html.unescape(m.group(2)), m.group(3)
        desc = re.search(r'<h3>.*?</h3><p>(.*?)</p>', blk, re.S).group(1)
        itens = re.findall(r'<li>(.*?)</li>', re.search(r'<ul class="np-lista">(.*?)</ul>', blk, re.S).group(1))
        nota = re.search(r'<p class="np-nota">(.*?)</p>', blk, re.S)
        c, f, ico = cores.get(pid, ('#E6CD99', '#17130A', 'ico-file-text'))
        out.append(dict(id=pid, nome=nome, slug=slug(nome), desc=desc, itens=itens,
                        nota=nota.group(1) if nota else '', cor=c, fg=f, ico=ico))
    return out


def _prazos(body):
    out = []
    for m in re.finditer(r'<article class="pz-p" id="pz-\d+"[^>]*><div class="pz-cab"><p class="pz-grupo">(.*?)</p><p class="pz-big">(.*?)</p><h3>(.*?)</h3></div><div class="pz-rola"[^>]*>(.*?)</div></article>', body, re.S):
        out.append(dict(grupo=m.group(1), prazo=m.group(2), titulo=html.unescape(m.group(3)), corpo=m.group(4)))
    return out


def _documentos(body):
    """Itens de "Que documentos devo separar?": 'Prefixo: lista' vira {prefixo: lista}."""
    m = re.search(r'<summary>Que documentos devo separar\?</summary><ul>(.*?)</ul>', body, re.S)
    geral, por = [], {}
    for li in re.findall(r'<li>(.*?)</li>', m.group(1) if m else ''):
        t = texto(li)
        if ':' in t:
            k, v = t.split(':', 1)
            por[k.strip()] = v.strip()
        else:
            geral.append(t)
    return geral, por


# Prefixo usado nas dúvidas frequentes → nome do nicho
DOCS_NICHO = {'INSS': 'INSS', 'Servidor público': 'Servidor público', 'Tributário': 'Execução fiscal'}


def _explicacoes(config_js):
    m = re.search(r'explicacoesTemas:\s*(\{.*?\n  \})', config_js, re.S)
    return json.loads(m.group(1)) if m else {}


def _mapa_prazos(config_js):
    m = re.search(r'prazosAssunto:\s*(\{.*?\})', config_js, re.S)
    return json.loads(m.group(1)) if m else {}


CSS = '''
.pg-nav{margin-left:auto;display:flex;flex-wrap:wrap;gap:6px 18px;justify-content:flex-end}
.pg-nav a{color:var(--fg);text-decoration:none;font-size:.9rem;opacity:.85}
.pg-nav a:hover{opacity:1;color:var(--gold)}
.pg{padding-block:clamp(28px,6vw,64px)}
.pg .trilha{font-size:.84rem;color:var(--muted);margin-bottom:18px}
.pg .trilha a{color:inherit}
.pg-cab{display:grid;grid-template-columns:auto 1fr;gap:18px;align-items:center;margin-bottom:28px}
.pg .np-ico{color:var(--gold)}
.pg-cab .np-ico{flex:none;width:56px;height:56px}
.pg h1{font:500 clamp(2rem,5vw,3.1rem)/1.05 var(--display);margin:0}
.pg .lead{max-width:60ch;margin-top:10px}
.pg-grade{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:clamp(22px,4vw,48px);align-items:start}
@media (max-width:820px){.pg-grade{grid-template-columns:1fr}}
.pg h2{font:500 1.5rem/1.15 var(--display);margin:34px 0 14px}
.pg-lista{display:grid;gap:8px;padding-left:1.1em}
.pg-exp{gap:14px}.pg-exp li span{display:block;color:var(--muted);font-size:.93rem;line-height:1.5;margin-top:3px}
.pg details{border-top:1px solid var(--line);padding:14px 0}
.pg details:last-of-type{border-bottom:1px solid var(--line)}
.pg summary{cursor:pointer;font-weight:600;display:flex;justify-content:space-between;gap:16px}
.pg summary span{font-family:var(--mono);color:var(--gold);white-space:nowrap}
.pg details>div{margin-top:10px;display:grid;gap:8px}
.pg .pz-rod{font-size:.8rem;color:var(--muted);border-top:1px dashed var(--line);padding-top:8px}
.pg-lado{position:sticky;top:96px;display:grid;gap:14px;padding:22px;border:1px solid var(--line);border-radius:18px;background:var(--panel)}
.pg-lado .btn{width:100%}
.pg-como{display:grid;gap:10px;counter-reset:p;padding:0;list-style:none}
.pg-como li{counter-increment:p;display:grid;grid-template-columns:2rem 1fr;gap:10px}
.pg-como li::before{content:counter(p);font:600 .9rem/2rem var(--mono);text-align:center;border:1px solid var(--line);border-radius:50%;height:2rem}
.pg-outros{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0}
.pg-outros a{display:inline-block;padding:.5em .9em;border:1px solid var(--line);border-radius:999px;font-size:.88rem;color:inherit;text-decoration:none}
.pg-outros a:hover{border-color:var(--gold)}
.pg-imprimir{margin-top:12px}
@media print{header.top,.pg-lado,.pg-outros,footer,.skip,.pg-imprimir{display:none!important}body{background:#fff;color:#000}.pg details{break-inside:avoid}.pg details>div{display:grid!important}}
'''


def gerar(body, config_js, host_css, site_url, whatsapp_tel, logo_src, asset_v, wr, pasta):
    """Escreve pasta/assuntos/<slug>/index.html e pasta/assuntos/index.html; devolve a lista de URLs."""
    nichos = _nichos(body)
    prazos = _prazos(body)
    geral, docs = _documentos(body)
    mapa = _mapa_prazos(config_js)
    exps = _explicacoes(config_js)
    nome_por_slug = {n['slug']: n['nome'] for n in nichos}
    urls = []
    # Fontes com caminho absoluto, porque as páginas ficam em subpastas
    css = host_css.replace('url(fonts/', 'url(/fonts/') + CSS
    ano = __import__('datetime').date.today().year

    def pagina(titulo, descricao, url, corpo, ld):
        return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="preload" href="/fonts/public-sans-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/bodoni-moda-normal.woff2" as="font" type="font/woff2" crossorigin>
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{html.escape(titulo)}</title>
<link rel="canonical" href="{url}">
<meta name="description" content="{html.escape(descricao)}">
<meta name="theme-color" content="#141517">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(descricao)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site_url}og-image.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="icon" href="/icon.png">
<style>{css}</style>
<style>body{{margin:0}}[hidden]{{display:none!important}}img{{max-width:100%}}</style>
</head>
<body>
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/" aria-label="WBarrada Advogado, início"><img class="marca-wb" src="/logo-wb.png" alt="" width="133" height="83"><img class="marca-full" src="{logo_src}" alt="WBarrada Advogado" width="470" height="172"></a>
  <nav class="pg-nav" aria-label="Navegação"><a href="/assuntos/">Áreas</a><a href="/#orientacoes">Prazos</a><a href="/#contato">Contato</a></nav>
</div></header>
<main id="conteudo" class="pg paper"><div class="wrap">
{corpo}
</div></main>
<footer><div class="wrap"><div class="legal">
  <p>As informações deste site têm caráter exclusivamente informativo, não constituem aconselhamento jurídico e não substituem a análise individual do caso. Não há promessa ou garantia de resultado.</p>
  <p>Conteúdo em observância ao Código de Ética e Disciplina da OAB e ao Provimento nº 205/2021 do Conselho Federal da OAB. Dados pessoais tratados conforme a Lei nº 13.709/2018 (LGPD). <a href="/#privacidade">Política de Privacidade</a>.</p>
  <p>Por impedimento legal (Lei nº 8.906/1994, art. 30, I), não há atuação contra a Fazenda Pública do Município de Campos dos Goytacazes, incluídas suas autarquias e fundações.</p>
  <p>© {ano} Wanderson Corrêa Barrada · Advogado · OAB/RJ nº 164.135</p>
</div></div></footer>
<script defer src="/assuntos/assuntos.js?v={asset_v}"></script>
</body>
</html>
'''

    def breadcrumb(itens):
        return {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(itens)]}

    como = '''<ol class="pg-como">
  <li><span><b>Contato.</b> Envie uma mensagem pelo WhatsApp com o assunto e a sua preferência de atendimento.</span></li>
  <li><span><b>Confirmação.</b> O escritório combina o dia, o horário e o local ou, se for online, envia o link da videochamada.</span></li>
  <li><span><b>Consulta.</b> Análise do seu relato e dos documentos, presencialmente ou por vídeo.</span></li>
  <li><span><b>Orientação.</b> Você sai sabendo os caminhos possíveis, na via administrativa ou judicial, e os próximos passos.</span></li>
</ol>'''

    for n in nichos:
        url = f"{site_url}assuntos/{n['slug']}/"
        urls.append(url)
        meus = [p for p in prazos if mapa.get(p['titulo']) == n['nome']]
        pz = ''.join(f'<details><summary>{p["titulo"]} <span>{p["prazo"]}</span></summary><div>{p["corpo"]}</div></details>' for p in meus)
        doc_itens = list(geral) + ([docs[k] for k, v in DOCS_NICHO.items() if v == n['nome'] and k in docs])
        docs_html = ''.join(f'<li>{html.escape(d)}</li>' for d in doc_itens)
        outros = ''.join(f'<li><a href="/assuntos/{o["slug"]}/">{o["nome"]}</a></li>' for o in nichos if o is not n)
        wa = f"/?{ASSUNTO_WA}={quote(n['nome'])}#whatsapp"
        nota = f'<p class="note warn">{n["nota"]}</p>' if n['nota'] else ''
        corpo = f'''<p class="trilha"><a href="/">Início</a> › <a href="/assuntos/">Áreas</a> › {n['nome']}</p>
<div class="pg-cab"><span class="np-ico ico {n['ico']}" aria-hidden="true"></span>
<div><p class="eyebrow">Áreas</p><h1>{n['nome']}</h1><p class="lead">{n['desc']}</p></div></div>
<div class="pg-grade"><div>
<h2>Situações mais comuns</h2>
<ul class="pg-lista pg-exp">{''.join(f'<li><b>{i}</b>' + (f'<span>{html.escape(exps[texto(i)])}</span>' if texto(i) in exps else '') + '</li>' for i in n['itens'])}</ul>
{nota}
{f'<h2>Prazos ligados a este assunto</h2>{pz}<p class="note" style="margin-top:12px"><b>Atenção:</b> leis e decisões dos tribunais mudam com frequência, e cada prazo tem exceções. As informações desta página são gerais e podem estar desatualizadas. Antes de tomar qualquer decisão, consulte um advogado.</p>' if pz else ''}
<h2>O que levar à consulta</h2>
<ul class="pg-lista">{docs_html}<li>Documentos ligados à situação (contratos, cartas, notificações, decisões e comprovantes).</li></ul>
<p class="note">A lista completa de documentos é enviada depois do primeiro contato, conforme o assunto da consulta.</p>
<button type="button" class="btn ghost sm pg-imprimir" data-imprimir>Imprimir esta página</button>
<h2>Como funciona</h2>
{como}
</div>
<aside class="pg-lado" aria-label="Falar com o escritório">
<p class="eyebrow">Atendimento</p>
<p><b>Wanderson Corrêa Barrada</b><br><span class="muted">Advogado · OAB/RJ nº 164.135</span></p>
<p class="note">Presencial com hora marcada em Campos dos Goytacazes, Cordeiro e Cantagalo, ou por videochamada.</p>
<a class="btn" href="{wa}">Falar pelo WhatsApp sobre {n['nome']}</a>
<p class="note warn">Não informe CPF, senha do Meu INSS ou dados de saúde na mensagem.</p>
</aside></div>
<h2>Outros assuntos</h2>
<ul class="pg-outros">{outros}</ul>'''
        titulo = f"{n['nome']} · Wanderson Barrada, advogado em Campos, Cordeiro e Cantagalo"
        descricao = f"{texto(n['desc'])} Atendimento presencial em Campos dos Goytacazes, Cordeiro e Cantagalo/RJ, ou por videochamada. OAB/RJ nº 164.135."
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "WebPage", "name": titulo, "url": url, "description": descricao, "inLanguage": "pt-BR",
             "about": {"@type": "LegalService", "name": "Wanderson Corrêa Barrada · Advogado", "url": site_url}},
            breadcrumb([("Início", site_url), ("Áreas", site_url + "assuntos/"), (n['nome'], url)])]}
        wr(f"{pasta}/assuntos/{n['slug']}/index.html", pagina(titulo, descricao, url, corpo, ld))

    # Índice dos assuntos
    url = f"{site_url}assuntos/"
    urls.insert(0, url)
    cards = ''.join(f'''<li><a href="/assuntos/{n['slug']}/"><span class="np-ico ico {n['ico']}" aria-hidden="true"></span><b>{n['nome']}</b><span class="muted">{n['desc']}</span></a></li>''' for n in nichos)
    corpo = f'''<p class="trilha"><a href="/">Início</a> › Áreas</p>
<p class="eyebrow">Wanderson Corrêa Barrada, advogado</p><h1>Áreas</h1>
<p class="lead">Situações mais comuns, prazos e documentos úteis em cada área. Cada caso depende de análise individual.</p>
<ul class="pg-indice">{cards}</ul>'''
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": "Áreas do direito", "url": url, "inLanguage": "pt-BR"},
        breadcrumb([("Início", site_url), ("Áreas", url)])]}
    indice_css = '<style>.pg-indice{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin-top:28px}.pg-indice a{display:grid;gap:8px;padding:20px;border:1px solid var(--line);border-radius:18px;color:inherit;text-decoration:none;height:100%}.pg-indice a:hover{border-color:var(--gold)}.pg-indice .np-ico{width:36px;height:36px}</style>'
    wr(f"{pasta}/assuntos/index.html", pagina("Áreas do direito · Wanderson Barrada, advogado", "Áreas do direito, com situações comuns, prazos e documentos, por Wanderson Corrêa Barrada, advogado, OAB/RJ nº 164.135, em Campos dos Goytacazes, Cordeiro e Cantagalo/RJ.", url, corpo, ld).replace('</head>', indice_css + '\n</head>'))
    wr(f"{pasta}/assuntos/assuntos.js", "document.addEventListener('click',function(e){if(e.target.closest('[data-imprimir]'))window.print();});\n" + LOGO_JS)
    return urls, nome_por_slug
