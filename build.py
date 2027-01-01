import base64, hashlib, os, re, shutil
# Gera dist/artifact.html (prévia em arquivo único) e dist/barrada-site/ (pacote de hospedagem).
# Uso: python3 build.py  (executar na raiz do projeto)
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
SRC='src'; LOGO=os.path.join(SRC,'assets','logo-web.png')   # 360 px, 7 KB; o original em alta fica em assets/logo.png
# Endereço público: trocar aqui ao adotar domínio próprio
SITE_URL='https://wbarrada.adv.br/'
WHATSAPP_TEL='+5522998285300'   # o mesmo do JSON-LD; o número do botão do site vem do banco (configuracoes.whatsapp)
b64 = base64.b64encode(open(LOGO,'rb').read()).decode()
b64wb = base64.b64encode(open(os.path.join(SRC,'assets','logo-wb.png'),'rb').read()).decode()
rd = lambda p: open(p, encoding='utf-8').read()
wr = lambda p, s: open(p, 'w', encoding='utf-8', newline='\n').write(s)
css = rd(os.path.join(SRC,'styles.base.css')) + rd(os.path.join(SRC,'styles.app.css'))
body = rd(os.path.join(SRC,'body.html'))
# Agenda online: agendaAtiva em config.js. Variantes marcadas com data-agenda="on" ou "off" em body.html
AGENDA = re.search(r'agendaAtiva:\s*false', rd(os.path.join(SRC,'config.js'))) is None
body = body.replace('data-agenda="%s"' % ('off' if AGENDA else 'on'), 'hidden').replace(' data-agenda="%s"' % ('on' if AGENDA else 'off'), '')
app = rd(os.path.join(SRC,'app.js'))
fonts = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400..600&family=Public+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap">'''
# Bibliotecas de terceiros guardadas no próprio site (src/vendor), sem CDN: nada de fora roda na página
VENDOR=os.path.join(SRC,'vendor')
QR_JS='qrcode-1.0.0.min.js'          # davidshimjs/qrcodejs 1.0.0 (MIT)
SB_JS='supabase-2.117.2.js'          # @supabase/supabase-js 2.117.2, dist/umd (MIT); integridade conferida com o npm
QR = '<script>' + rd(os.path.join(VENDOR,QR_JS)) + '</script>'
# CSP comum: cabeçalho (_headers, Cloudflare Pages) e <meta> (GitHub Pages, que não aceita cabeçalhos próprios)
CSP_BASE = ("default-src 'self'; script-src 'self'; "
  "style-src 'self' 'unsafe-inline'; font-src 'self'; "
  "img-src 'self' data: blob: https://*.supabase.co; connect-src 'self' https://*.supabase.co wss://*.supabase.co; "
  "object-src 'none'; base-uri 'self'; form-action 'self'")
HEADERS = f'''/*
  Content-Security-Policy: {CSP_BASE}; frame-ancestors 'none'; upgrade-insecure-requests
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
'''
# 1) artifact (demo)
art = f"<title>Barrada Advocacia</title>\n{fonts}\n<style>{css}[hidden]{{display:none!important}}</style>\n{body.replace('__LOGO__','data:image/png;base64,'+b64).replace('__LOGOWB__','data:image/png;base64,'+b64wb)}\n{QR}\n<script>window.SITE_CONFIG={{}};</script>\n<script>{app}</script>\n"
os.makedirs('dist', exist_ok=True)
wr('dist/artifact.html', art)
# 2) hosting package
d='dist/barrada-site'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
shutil.copy(LOGO, d+'/logo.png')
shutil.copy(os.path.join(SRC,'assets','logo-wb.png'), d+'/logo-wb.png')
shutil.copy(os.path.join(SRC,'assets','og-image.png'), d+'/og-image.png')
shutil.copy(os.path.join(SRC,'assets','icon.png'), d+'/icon.png')
shutil.copy(os.path.join(SRC,'assets','foto.jpg'), d+'/foto.jpg')
# A agenda em modo demonstração (config.js sem Supabase) não deve ser indexada.
# Com a agenda suspensa, o site é só institucional e pode aparecer nas buscas.
DEMO = re.search(r'supabaseUrl:\s*""', rd(os.path.join(SRC,'config.js'))) is not None
NOINDEX = '<meta name="robots" content="noindex">\n' if DEMO and AGENDA else ''
# Pacote de hospedagem: fontes próprias e CSS embutido (FCP); a prévia em arquivo único segue com o Google Fonts
HOST_CSS = rd(os.path.join(SRC,'fonts.css')) + css
shutil.copytree(os.path.join(SRC,'assets','fonts'), d+'/fonts')
wr(d+'/app.js', app)
shutil.copy(os.path.join(SRC,'config.js'), d+'/config.js')
# schema.sql e LEIA-ME.md ficam só no repositório: não são publicados no site
shutil.copytree(VENDOR, d+'/vendor')
# Em modo demonstração, a barra de aviso já vem visível: revelá-la por JS deslocaria a página (CLS)
HOST_BODY = body.replace('__LOGO__','logo.png').replace('__LOGOWB__','logo-wb.png')
# A Cloudflare e o navegador guardam JS por horas: a versão no endereço garante o arquivo novo a cada publicação
ASSET_V = hashlib.sha256((app + rd(os.path.join(SRC,'config.js')) + rd(os.path.join(VENDOR,QR_JS)) + rd(os.path.join(VENDOR,SB_JS))).encode('utf-8')).hexdigest()[:10]
if DEMO and AGENDA: HOST_BODY = HOST_BODY.replace('id="demoBar" aria-label="Aviso de demonstração" hidden>','id="demoBar" aria-label="Aviso de demonstração">')
idx = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP_BASE}; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="preload" href="fonts/public-sans-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/bodoni-moda-normal.woff2" as="font" type="font/woff2" crossorigin>
<title>Wanderson Barrada · Advogado em Campos, Cordeiro e Cantagalo</title>
{NOINDEX}<link rel="canonical" href="{SITE_URL}">
<meta name="description" content="Wanderson Corrêa Barrada, advogado, OAB/RJ nº 164.135. Atuação nas vias administrativa e judicial, em Campos dos Goytacazes, Cordeiro e Cantagalo/RJ, presencial e por videochamada.">
<meta name="theme-color" content="#141517">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="Wanderson Corrêa Barrada · Advogado">
<meta property="og:description" content="Atuação nas vias administrativa e judicial, em Campos dos Goytacazes, Cordeiro e Cantagalo/RJ.{" Agendamento online." if AGENDA else ""}">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:image" content="{SITE_URL}og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="WBarrada Advogado. Wanderson Corrêa Barrada, OAB/RJ nº 164.135">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"LegalService","name":"Wanderson Corrêa Barrada · Advogado","description":"Advocacia nas vias administrativa e judicial. OAB/RJ nº 164.135.","url":"{SITE_URL}","image":"{SITE_URL}og-image.png","email":"wcbarrada.adv@gmail.com","telephone":"{WHATSAPP_TEL}","areaServed":["Campos dos Goytacazes","Cordeiro","Cantagalo"],"sameAs":["https://www.instagram.com/wandersonbarrada.adv/","https://www.facebook.com/wcbarrada/"]}}
</script>
<link rel="icon" href="icon.png">
<link rel="apple-touch-icon" href="icon.png">
<style>{HOST_CSS}</style>
<style>body{{margin:0}}[hidden]{{display:none!important}}img{{max-width:100%}}</style>
</head>
<body>
{HOST_BODY}
<script defer src="vendor/{QR_JS}?v={ASSET_V}"></script>
<script defer src="vendor/{SB_JS}?v={ASSET_V}"></script>
<script defer src="config.js?v={ASSET_V}"></script>
<script defer src="app.js?v={ASSET_V}"></script>
</body>
</html>
'''
wr(d+'/index.html', idx)
wr(d+'/_headers', HEADERS)
wr(d+'/robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n')
# Páginas por assunto (/assuntos/<slug>/), geradas a partir do mesmo body.html (ver paginas.py)
import sys; sys.path.insert(0, ROOT); import paginas
def wr_pasta(caminho, conteudo):
    os.makedirs(os.path.dirname(caminho), exist_ok=True); wr(caminho, conteudo)
PAGINAS, _ = paginas.gerar(body, rd(os.path.join(SRC,'config.js')), HOST_CSS, SITE_URL, WHATSAPP_TEL, '/logo.png', ASSET_V, wr_pasta, d)
wr(d+'/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in [SITE_URL]+PAGINAS) + '</urlset>\n')
wr(d+'/404.html', f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="description" content="Página não encontrada no site de Wanderson Corrêa Barrada, advogado, OAB/RJ nº 164.135.">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; base-uri 'none'; form-action 'none'">
<title>Página não encontrada · WBarrada Advogado</title>
<link rel="icon" href="{SITE_URL}icon.png">
<style>body{{margin:0;min-height:100vh;display:grid;place-content:center;gap:16px;padding:24px;background:#0e0d0b;color:#f2ebdb;font:1rem/1.5 system-ui,sans-serif;text-align:center}}h1{{margin:0;font:500 2rem Georgia,serif}}p{{margin:0;color:#aba38e}}a{{color:#e4c58e}}</style>
</head>
<body>
<main>
<h1>Página não encontrada</h1>
<p>O endereço acessado não existe neste site.</p>
<p><a href="{SITE_URL}">Ir para a página inicial</a></p>
</main>
</body>
</html>
''')
open(d+'/.nojekyll','w').close()
print('ok', len(art))
