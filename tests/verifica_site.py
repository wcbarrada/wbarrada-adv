"""Testes automáticos do site gerado (sem dependências externas).
Uso: python3 build.py && python3 tests/verifica_site.py
Confere, em todas as páginas de dist/barrada-site: idioma, título, descrição, CSP,
zoom liberado, imagens com alt e tamanho, botões e campos com nome acessível,
links internos válidos, um h1 por página de área, termos vedados pelo Provimento 205/2021
e as explicações dos subtópicos. Sai com erro se algo falhar."""
import os, re, sys, json

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DIST = os.path.join(RAIZ, 'dist', 'barrada-site')
ROTAS_JS = {'admin', 'cliente', 'privacidade', 'agenda'}   # telas abertas pelo app.js
VEDADOS = [r'gr[áa]tis', r'gratuit', r'especialista', r'\bo melhor\b', r'garantimos', r'resultado garantido',
           r'100\s*%', r'\[VERIFICAR', r'imperd[íi]vel']
erros = []

def erro(p, msg):
    erros.append(f'{os.path.relpath(p, DIST)}: {msg}')

paginas = [os.path.join(r, f) for r, _, fs in os.walk(DIST) for f in fs if f.endswith('.html')]
if not paginas:
    sys.exit('Nenhuma página em dist/barrada-site. Rode python3 build.py antes.')

for p in paginas:
    s = open(p, encoding='utf-8').read()
    sem_script = re.sub(r'<(script|style)\b.*?</\1>', '', s, flags=re.S)
    if '<html lang="pt-BR">' not in s: erro(p, 'falta lang="pt-BR"')
    if not re.search(r'<title>[^<]{5,}</title>', s): erro(p, 'título ausente')
    if not re.search(r'<meta name="description" content="[^"]{30,}"', s): erro(p, 'descrição ausente ou curta')
    if 'http-equiv="Content-Security-Policy"' not in s: erro(p, 'CSP ausente')
    if re.search(r'user-scalable\s*=\s*no|maximum-scale\s*=\s*1(\D|$)', s): erro(p, 'zoom bloqueado')
    for img in re.findall(r'<img\b[^>]*>', s):
        if 'alt=' not in img: erro(p, f'imagem sem alt: {img[:60]}')
        if 'width=' not in img or 'height=' not in img: erro(p, f'imagem sem width/height: {img[:60]}')
    for b in re.findall(r'<button\b[^>]*>(.*?)</button>', s, re.S):
        pass
    for abre, miolo in re.findall(r'(<button\b[^>]*>)(.*?)</button>', s, re.S):
        if 'aria-label' not in abre and not re.sub(r'<[^>]+>', '', miolo).strip():
            erro(p, f'botão sem nome: {abre[:70]}')
    rotulos = set(re.findall(r'<label[^>]*\bfor="([^"]+)"', s))
    dentro = set()
    for lab in re.findall(r'<label\b.*?</label>', s, re.S):
        dentro.update(re.findall(r'\bid="([^"]+)"', lab))
    for tag, attrs in re.findall(r'<(input|select|textarea)\b([^>]*)>', s):
        if re.search(r'type="(hidden|submit|button)"', attrs) or 'aria-label' in attrs: continue
        m = re.search(r'\bid="([^"]+)"', attrs)
        if not m or (m.group(1) not in rotulos and m.group(1) not in dentro):
            erro(p, f'campo sem rótulo: <{tag}{attrs[:60]}>')
    ids = set(re.findall(r'\bid="([^"]+)"', s))
    for h in re.findall(r'href="#([^"]*)"', sem_script):
        if h and h not in ids and h not in ROTAS_JS: erro(p, f'âncora inexistente: #{h}')
    for h in re.findall(r'href="(/[^"#?]*)', sem_script):
        alvo = os.path.join(DIST, h.lstrip('/'))
        if not (os.path.isfile(alvo) or os.path.isfile(os.path.join(alvo, 'index.html'))):
            erro(p, f'link interno quebrado: {h}')
    texto = re.sub(r'<[^>]+>', ' ', sem_script)
    for v in VEDADOS:
        if re.search(v, texto, re.I): erro(p, f'termo a evitar (Provimento 205/2021): {v}')
    if '/assuntos/' in p.replace(os.sep, '/') and len(re.findall(r'<h1\b', s)) != 1:
        erro(p, 'página de área deve ter exatamente um h1')

# Explicações dos subtópicos: uma para cada item das áreas, e nenhuma sobrando
body = open(os.path.join(RAIZ, 'src', 'body.html'), encoding='utf-8').read()
cfg = open(os.path.join(RAIZ, 'src', 'config.js'), encoding='utf-8').read()
m = re.search(r'explicacoesTemas:\s*(\{.*?\n  \})', cfg, re.S)
exps = json.loads(m.group(1)) if m else {}
itens = re.findall(r'<li>(.*?)</li>', ''.join(re.findall(r'<ul class="np-lista">(.*?)</ul>', body, re.S)))
for i in itens:
    if i not in exps: erros.append(f'config.js: subtópico sem explicação: {i}')
for k, v in exps.items():
    if k not in itens: erros.append(f'config.js: explicação sem subtópico: {k}')
    if len(v) > 320: erros.append(f'config.js: explicação longa demais ({len(v)} caracteres): {k}')

if erros:
    print('\n'.join(erros)); sys.exit(f'{len(erros)} problema(s).')
print(f'OK: {len(paginas)} páginas conferidas, {len(exps)} explicações.')
