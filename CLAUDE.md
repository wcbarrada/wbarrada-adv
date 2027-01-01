# CLAUDE.md — Site WBarrada Advogado

## Contexto
Site profissional de advocacia de **Wanderson Corrêa Barrada (OAB/RJ nº 164.135)**, com atendimento em Campos dos Goytacazes, Cordeiro, Cantagalo e por videochamada. O site não destaca área principal (pedido do usuário em 06/11/2026): a apresentação é centrada no advogado, e casos fora do seu campo podem ser indicados a colegas.

Funções do site: página institucional, agenda online com reserva e pagamento da consulta, assistente de WhatsApp, Área do cliente e Área do advogado.

## Protocolo de trabalho (instruções do Projeto "Home Page")
- Responder em PT-BR, com tom técnico e impessoal, sem preâmbulos. Usar listas, tabelas e **negrito** só para decisões, riscos e pendências.
- Fases:
  - **0** Triagem;
  - **1** Diagnóstico;
  - **2** Arquitetura, que termina aguardando aprovação;
  - **3** Implementação, **somente com autorização expressa**;
  - **4** Verificação: WCAG 2.2 AA, Core Web Vitals, SEO, OWASP, LGPD e testes.
- Integridade:
  - Não inventar versões, preços, limites de planos ou métricas. Dado não confirmado recebe `[VERIFICAR]`, a ser resolvido em fonte oficial com citação.
  - Distinguir o que é dado do usuário, o que é premissa e o que é recomendação.
  - Nunca colocar chaves ou segredos no código. A chave `anon` do Supabase é pública; a `service_role` nunca vai para o front-end.
- Stack mínima suficiente, com cada escolha justificada em uma linha.
- Toda resposta termina com a seção "Limitações e pendências".

## Restrições éticas e legais (obrigatórias)
- **Provimento CFOAB nº 205/2021, art. 3º, I**: proibida qualquer referência, direta ou indireta, a valores, forma de pagamento, gratuidade ou descontos na **publicidade**.
  - Valor e pagamento só aparecem após a identificação do cliente, na etapa 4 da agenda e na Área do cliente.
  - Nas páginas públicas não pode haver "R$", "PIX", "cartão", "grátis" nem "pagamento".
  - "Descontos indevidos no benefício" é nome de área de atuação e está permitido.
- Também proibidos: expressões de autoengrandecimento, promessa de resultado e menção a casos concretos ou resultados (arts. 3º, IV; 4º, § 2º; 5º, § 3º; 6º).
- **Lei nº 8.906/1994, art. 30, I**: o advogado é servidor do Município de Campos dos Goytacazes. Nenhum texto pode oferecer atuação contra esse Município.
- **LGPD**: política de privacidade publicada (`#privacidade`). Minimizar dados, sem dados de saúde no formulário e sem rastreamento.

## Estrutura
```
src/                  fonte (editar aqui)
  body.html           marcação de todas as telas (site, privacidade, cliente, admin)
  styles.base.css     tokens e estilos do site
  styles.app.css      agenda, áreas restritas e seções da v3
  app.js              lógica: dados (Demo/Supabase), agenda, cliente, admin, WhatsApp
  config.js           Supabase URL/anon key, foto, data da política (vazio = modo demonstração)
  LEIA-ME.md          guia de instalação para o usuário final
  assets/logo.svg     logo vetorial (fonte); logo.png é gerado dele (940 × 345, fundo transparente)
  vendor/             bibliotecas de terceiros guardadas no site (supabase-js 2.117.2 e qrcodejs 1.0.0, com licenças)
supabase/
  schema.sql          tabelas, RLS, funções (criar/cancelar agendamento, anexar comprovante), bucket
  tests/              mock-supabase.sql + rls.sql (matriz de RLS por papel)
tests/e2e/            Playwright (Python): e2e, axe (WCAG), teclado, XSS, INP, SEO
docs/                 fase2-arquitetura.md, fase4-verificacao.md
build.py              gera dist/ (não editar dist/ manualmente)
paginas.py            gera as páginas por assunto (/assuntos/<slug>/) a partir do body.html; chamado pelo build.py
dist/                 gerado pelo build, fora do repositório desde 01/01/2027: artifact.html (prévia) e barrada-site/ (hospedagem)
```

## Comandos
```bash
python3 build.py                                  # gera dist/
npx serve -l 4173 dist/barrada-site               # servidor local (modo demonstração sem config.js)
pip install playwright && npm i axe-core          # dependências de teste
BASE_URL=http://localhost:4173/ python3 tests/e2e/e2e.py
BASE_URL=http://localhost:4173/ AXE_PATH=node_modules/axe-core/axe.min.js python3 tests/e2e/axe_run.py
BASE_URL=http://localhost:4173/ python3 tests/e2e/must.py   # regressão dos itens Must; exige build com agendaAtiva: true
# RLS: num Postgres de teste (não no projeto real)
psql -d teste -f supabase/tests/mock-supabase.sql -f supabase/schema.sql -f supabase/tests/rls.sql
```
- Lighthouse no Windows: usar `--chrome-flags="--headless=new --disable-backgrounding-occluded-windows --disable-renderer-backgrounding --disable-background-timer-throttling --disable-features=CalculateNativeWinOcclusion"`. Sem elas, o Speed Index variou de 3 s a 16 s na mesma versão do site.
- Contas do modo demonstração: `cliente@demo.com` e `admin@demo.com`, ambas com o código `123456`. Os dados ficam no `localStorage`.
- `mock-supabase.sql` cria os papéis `anon` e `authenticated`. Se eles já existirem, remova a primeira linha.

## Onde trabalhar (decisão do usuário em 07/11/2026)
- **Fonte única: o GitHub** (`wcbarrada/wbarrada-adv`). A branch `main` publica o site a cada envio (`.github/workflows/pages.yml`).
- **Trabalhar em sessões na nuvem** do Claude Code (ambiente **Cloud**), abertas pelo aplicativo do Claude, pelo navegador (claude.ai/code) ou pelo celular. Elas não dependem de nenhum computador ligado. O Claude GitHub App está instalado só neste repositório.
- Não usar Remote Control para trabalhar no site: ele depende do PC de origem ligado. Não guardar o código no OneDrive. No PC da Prefeitura, nenhuma cópia local.
- **Não há mais cópias locais** (decisão do usuário em 13/11/2026): as pastas do PC da Prefeitura e do PC de casa foram excluídas. O repositório no GitHub é a única cópia do código.
- **Ao concluir uma alteração autorizada** (Fase 3), sem pedir ao usuário que rode comandos:
  1. commit na branch da sessão e `git push`;
  2. abrir pull request para a `main` com resumo em português;
  3. informar ao usuário o que muda no site e **pedir confirmação para publicar**, porque o merge publica;
  4. com a confirmação, fazer o merge (squash) e conferir no Actions se a publicação terminou;
  5. nunca deixar trabalho só numa branch sem avisar o usuário.
- Os testes extras do `rls.sql` que existiam só na pasta do PC de casa foram perdidos com a exclusão (13/11/2026). A matriz do repositório tem 88 casos (8 de permissão de funções incluídos em 01/01/2027); casos novos são escritos a partir do `schema.sql`.

## Arquitetura
- HTML, CSS e JavaScript puros, sem etapa de build JavaScript. Navegação por hash: `#cliente`, `#admin` e `#privacidade` são telas próprias; as demais âncoras rolam o site.
- Camada de dados com a mesma interface em `DemoAPI()` (localStorage) e `SupabaseAPI()`. A escolha é automática conforme o `config.js`.
- Regras de negócio validadas no banco:
  - `criar_agendamento` é `SECURITY DEFINER` e checa a grade de horários, os bloqueios, a antecedência mínima e o horizonte da agenda.
  - A restrição `sem_sobreposicao` (tipo `exclude using gist`) impede sobreposição de horários.
  - Reservas não pagas expiram no prazo configurado.
- O valor da consulta é copiado da tabela `modalidades` no momento da reserva; o cliente não consegue enviá-lo.
- PIX estático no padrão BR Code (EMV com CRC16, conferido contra o exemplo do BACEN). A confirmação do pagamento é **manual**, feita no painel.
- Hospedagem prevista: Cloudflare Pages (estático, com `_headers` para CSP). Banco: Supabase (Postgres, Auth e Storage).

## Estado atual
- **Foto do "Sobre" (01/01/2027):** a imagem carregada sob demanda recebe os atributos `width`/`height` (800 × 1000); o CSS precisa de `height:auto` junto do `aspect-ratio`, senão a altura vira 1000 px e o `object-fit:cover` amplia e corta o rosto. Foi o que aconteceu na publicação do PR #29.
- **Velocidade e testes automáticos (01/01/2027, aprovado pelo usuário):** a logo do site usa `src/assets/logo-web.png` (360 px, 7 KB, antes 67 KB); o original em alta resolução continua em `src/assets/logo.png` para impressos. As duas fontes do topo são pré-carregadas (`preload`). A foto do "Sobre" só carrega perto de aparecer na tela. A página 404 ganhou descrição e CSP. O workflow `.github/workflows/testes.yml` roda em cada PR e em cada envio para `main`: gera o site, confere a sintaxe dos scripts, roda `tests/verifica_site.py` (idioma, título, descrição, CSP, zoom, alt e tamanho das imagens, botões e campos com nome, links e âncoras, um h1 por página de área, termos a evitar pelo Provimento 205/2021, uma explicação para cada subtópico) e roda os testes de RLS do banco num PostgreSQL 16. PR com "X" vermelho não deve ser publicado. Para rodar localmente: `python3 build.py && python3 tests/verifica_site.py`.
- **Logo (01/01/2027, refeita a pedido do usuário):** duas camadas da mesma imagem, `logo-wb.png` (só o monograma, recortado de `logo.png`) embaixo e a logo inteira em cima, com largura fixa (o cabeçalho não se mexe). Na primeira visita da sessão, o WB sobe e o nome se revela da esquerda para a direita, uma vez só. Ao rolar a página, fica só o WB; volta inteira no topo, ao passar o mouse, focar ou tocar. Com "reduzir movimento", sem animação. Script em `src/app.js` e, igual, em `LOGO_JS` de `paginas.py`. A versão anterior (fecha e abre com mudança de largura) foi recusada por ele.
- **Quadro das áreas com altura automática (01/01/2027):** `.np-caixa` não tem mais altura fixa; os quadros ficam sobrepostos na mesma célula da grade, então a altura é a do maior e não há salto ao trocar de área. Antes, em tela baixa, a lista ficava espremida numa linha.
- **Carrossel sincronizado (01/01/2027):** ao deslizar ou usar as setas, o quadro de baixo passa para a área em destaque sozinho.
- **Balões:** o trecho do `app.js` depois do bloco principal não enxerga a variável `SITE`; use `window.SITE_CONFIG`. Foi por isso que os balões não apareceram na primeira publicação.
- **Título "Áreas" (01/01/2027, decisão do usuário):** a seção e as páginas `/assuntos/` mostram só "Áreas", com a linha "Cada caso depende de análise individual." Ele recusou "Assuntos atendidos", "Orientações por tema" e qualquer chamada para consulta. Só o `<title>` e as meta tags usam "Áreas do direito". O endereço `/assuntos/` não muda.
- **Balões dos subtópicos (01/01/2027, pedido do usuário):** cada item das listas das áreas abre uma explicação curta ao passar o mouse, tocar ou usar o teclado (`aria-expanded`, Esc fecha). Se o texto passar de 5 linhas, aparece uma setinha que rola sozinha com o mouse em cima (sem animação com "reduzir movimento"). Os textos ficam em `explicacoesTemas` no `config.js`, com a chave igual ao texto do item em `body.html`; as páginas `/assuntos/` mostram os mesmos textos sob cada item. Texto informativo, sem promessa de resultado; base legal só onde conferida.
- **Carrossel no celular (01/01/2027):** até 760 px cada card ocupa a largura toda, sem mostrar pedaço do próximo.
- **Topo revisto (01/01/2027, acabamento aprovado pelo usuário):** o número da OAB no topo é link para o Cadastro Nacional dos Advogados (`https://cna.oab.org.br/`, endereço conferido no site oficial da OAB), para o visitante conferir a inscrição. O texto do lead trocou "rigor técnico e transparência" por uma descrição do método (documentos, lei, caminhos e riscos), mais sóbria (Provimento 205/2021). O botão fixo do WhatsApp (`#waFloat`) já existia e segue igual. Foto e balança animada no topo continuam descartadas (decisão de 23/11/2026); o painel de prazos fica.
- Revisão comparativa com sete sites de escritórios em 06/11/2026: hero com o nome do advogado, Áreas sem hierarquia e em ordem alfabética, bloco "Como trabalho", seções claras (classe `.paper`), aviso contra golpes e mais assuntos no WhatsApp. Não adotar contadores de processos, prêmios, rankings ou "excelência" (Prov. 205/2021). **Versão aprovada pelo usuário em 06/11/2026.** Faltam dados do usuário para trajetória (formação) e horário de atendimento.
- **Agenda suspensa de novo em 01/01/2027, por decisão do usuário** (`agendaAtiva: false`), até a abertura. O banco real não tinha horários cadastrados (grade vazia), e quem entrava na agenda era mandado ao WhatsApp. Itens para reabrir, nesta ordem: (1) grade de horários e modalidade Cordeiro em `#admin`; (2) feriados de 2027 em bloqueios; (3) link do cartão; (4) teste completo com uma conta comum; (5) plano do Supabase que não pause o banco (D4); (6) `agendaAtiva: true`, build e revisão. O `#admin` continua acessível com a agenda suspensa.
- Histórico: agenda reativada a pedido do usuário em 09/11/2026 (`agendaAtiva: true`); estava suspensa desde 06/11/2026. Horários, valores e regras são configurados pelo usuário em `#admin`, não no código. A Política de Privacidade informa servidores nos Estados Unidos (região us-west-2).
- **Processo com advogado constituído (decisão do usuário em 09/11/2026):** não atende nem orienta; só avalia se o colega deixar o caso. A FAQ reflete isso. Na agenda e no WhatsApp, o assunto "Processo em andamento" exige a situação (lista: Defensoria, Juizado sem advogado, sem advogado constituído, renúncia, revogação, falecimento ou impedimento, processo encerrado, administrativo sem advogado; "tenho advogado atuando" bloqueia) e o número (CNJ com dígito verificador; protocolo livre no administrativo). Situação e número vão no campo `assunto` da reserva.
- Histórico da suspensão: `build.py` oculta os elementos marcados com `data-agenda="on"` e mostra os marcados com `data-agenda="off"`; `#agenda` redireciona para `#whatsapp`. Para reativar: `agendaAtiva: true`, rodar o build e revisar o local nas modalidades. Os testes `e2e.py`, `axe_run.py` e `d2.py` exercitam a agenda: rodar contra um build com `agendaAtiva: true`.
- **Banco real conectado em 09/11/2026** (projeto `wbarrada-adv`, plano Free, região us-west-2, SMTP próprio ligado), com a agenda ainda oculta. PIX, valor e política só para usuários identificados: privilégios por coluna no banco, e `getPublicData` escolhe as colunas conforme a sessão. Rotina `aplicar_retencao` agendada no pg_cron; os comprovantes vencidos entram em `comprovantes_a_excluir` e o painel do advogado os apaga. Login real em `#admin` confirmado; `profiles` validado no banco (só nome, CPF e telefone são editáveis pelo cliente); Site URL e Redirect URL corrigidas. `revoke`/`grant` de `bloqueios` aplicado no banco real em 18/11/2026: teste com a chave pública confirmou que o visitante não lê mais o motivo e continua lendo data e modalidade. `supabase/conferir-banco-real.sql` rodado no banco real em 18/11/2026: `false | 3 | false | false | true`, igual ao esperado (cadastro e bloqueios conferidos). Caminho do cliente testado no banco real em 09/11/2026 (reserva, valor e PIX após identificação, comprovante, confirmação no painel, limpeza pela fila), mas com a conta do advogado: falta repetir com uma conta comum. Antes de abrir ao público: decidir a região, criar a modalidade Cordeiro, trocar os endereços antigos.
- O domínio passa pela **Cloudflare** (`server: cloudflare`, cache de 4 h em JS; injeta `cloudflareinsights` e `email-decode` no HTML). O `build.py` versiona `config.js` e `app.js` por hash. Cabeçalhos de segurança em produção desde 09/11/2026 pela regra "Cabecalhos de seguranca" (Rules > Response Header Transform Rules): CSP igual à do `build.py` com `frame-ancestors 'none'`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy` e HSTS de 1 ano com subdomínios. Ao mudar a CSP no `build.py`, mudar também nessa regra. RUM e Web Analytics estão desligados no domínio; a origem do `cloudflareinsights` injetado não foi identificada, e ele fica bloqueado pela CSP.
- **Execução das funções restrita (01/01/2027, decisão do usuário):** bloco no fim do `schema.sql`. O visitante (`anon`) só executa `horarios_ocupados`; `criar_agendamento`, `cancelar_agendamento`, `anexar_comprovante` e `is_admin` ficam só para `authenticated`; `handle_new_user` (gatilho) e `rls_auto_enable` (gatilho de evento criado pelo próprio Supabase, que liga o RLS em tabela nova) não são executáveis pela API. O `mock-supabase.sql` passou a imitar o Supabase, que dá EXECUTE a `anon` em toda função nova. Teste local: 88 de 88 com o bloco; sem o bloco, 6 falham. **Aplicado no banco real em 01/01/2027, com autorização do usuário** (migração `restringe_execucao_funcoes_2027_01_01`): conferido por `has_function_privilege` e pelo alerta de segurança do Supabase, que passou de 7 funções abertas ao visitante para só `horarios_ocupados`.
- Testes de banco na sessão na nuvem: o contêiner tem PostgreSQL 16; criar um cluster com `initdb` como usuário `postgres` (fora do scratchpad), rodar `mock-supabase.sql`, `schema.sql` e `rls.sql`. Se os papéis `anon` e `authenticated` já existirem no cluster, retirar a primeira linha do mock.
- Testes de banco no Windows sem psql nem Docker (sem uso enquanto não houver cópia local): `pip install pgserver tzdata`, copiar `tzdata/zoneinfo` para `pginstall/share/postgresql/timezone` e rodar `mock-supabase.sql`, `schema.sql` e `rls.sql` com o `psql` do pacote.
- **Decisões do usuário em 21/11/2026:** atua em todas as áreas, exceto a criminal; quer redirecionar aos poucos para **previdenciário e trabalhista** (trabalhista hoje para empregado e empregador; no futuro, só empregado). O local do atendimento presencial não fica registrado no site: é informado ao combinar a consulta (as modalidades no banco real já dizem "Local informado na confirmação"). Redes do escritório: Instagram `@wandersonbarrada.adv` (renomeado pelo usuário em 22/11/2026; o nome antigo `@wbarrada.adv` ficou livre) e Facebook `/wcbarrada` (no site e no JSON-LD); as contas pessoais (`@wanderson.barrada` e `/wandersoncorreabarrada`) não entram no site. Carrossel diário no estilo visual. A abrangência ("todas as áreas, exceto a criminal") não é escrita no site, a pedido do usuário. Google Search Console: domínio `wbarrada.adv.br` verificado pelo provedor de DNS (21/11/2026).
- **Logo (25/11/2026):** adotado o desenho vetorial do PR #9 com "ADVOGADO" no singular. O plural "Advogados" sugere sociedade de advogados, que não existe; não usar no site nem nas peças enquanto não houver sociedade registrada.
- **Versão de 23/11/2026 (aprovada pelo usuário):**
  - Topo: painel de prazos com letras que viram, antes do nome. A balança animada e a foto no topo foram descartadas.
  - Paleta neutra (grafite e branco); dourado só em destaques.
  - **Assuntos atendidos:**
    - 11 nichos definidos pelo usuário, na ordem de procura (substitui a ordem alfabética de 06/11/2026);
    - cartões em degradê do champanhe ao grafite;
    - caixa de detalhes de altura fixa, que troca ao passar o mouse em "Ver detalhes".
  - Nos nichos Servidor público, Precatórios e RPV e Execução fiscal, a nota "Não há atuação contra o Município de Campos dos Goytacazes". Nomes de empresas não entram (usar "concessionárias de água, luz, telefonia, internet").
  - **Prazos:**
    - agrupados por tema, abrindo com o mouse;
    - texto em linguagem simples;
    - rodapé com o artigo, a data de publicação no DOU e a data da conferência no Planalto;
    - aviso de que podem estar desatualizados.
  - Lista, painel e dúvidas frequentes têm altura fixa, para o rodapé não se mover.
  - Título do WhatsApp: "Dúvidas antes de agendar?".
  - Prazos que dependem do STJ (DPVAT, condomínio, monitória do cheque) ficam fora até a conferência na fonte oficial; o site do STJ não abre nas sessões na nuvem.
  - A EC 136/2025 mudou a correção de precatórios e RPVs (IPCA + 2% a.a., limitado à SELIC); o item antigo da SELIC foi substituído.
  - A Lei 7.357/1985 aparece no Planalto com "DOU de 3.9.1986" `[VERIFICAR]`.
- **Rodada de conversão (aprovada em 22/11/2026, PR sem merge até a confirmação):**
  - Agenda sem horários mostra saída pelo WhatsApp.
  - Seletores de assunto seguem os 11 nichos.
  - Servidor público, Precatórios e RPV e Execução fiscal exigem "Contra quem é a questão?" só na tela; `criar_agendamento` não valida esse campo.
  - Prazos têm "Agendar consulta sobre este assunto" e "Tirar dúvida pelo WhatsApp". O mapeamento prazo → assunto fica em `config.js` (`prazosAssunto`); "Imposto recolhido a mais" vai para "Outro assunto".
  - No celular, o painel mostra um prazo por vez e os botões do topo ficam na primeira tela.
  - `trackEvent` grava só no `dataLayer` local; Pixel e GA4 só depois do consentimento e da atualização da política.
  - O og-image é estático e ainda traz "Previdenciário e Direito Público": a arte nova será entregue pelo usuário.
- Endereços de rua retirados das páginas e do JSON-LD em 06/11/2026: o atendimento presencial não será no endereço usado nas petições. Endereço definitivo pendente (provavelmente sede da OAB). As descrições das modalidades no banco real foram conferidas em 21/11/2026 e não trazem mais endereço.
- v3 publicada como prévia. Fases 0 a 2 apresentadas. **Fase 4 executada: reprovada** (ver `docs/fase4-verificacao.md`).
- **Fase 3 autorizada em 23/10/2026.** Itens Must 1–4 e 6–9 implementados. O item 5 (SMTP) é configuração no painel do Supabase. Pendente: nova rodada da Fase 4. Matriz de RLS conferida em 13/11/2026: 80 de 80 em Postgres 16 local (ver `docs/fase4-verificacao.md`).
- Hospedagem atual: GitHub Pages com o domínio `https://wbarrada.adv.br/` (DNS no registro.br, modo avançado) via `.github/workflows/pages.yml` (CSP por `<meta>`). `_headers` continua sendo gerado para o Cloudflare Pages.
- Itens Should de acessibilidade e SEO corrigidos em 05/11/2026, exceto `telephone` e `postalCode` no JSON-LD (dados pendentes). Indexação liberada pelo usuário em 06/11/2026: o build só adiciona `noindex` quando a agenda está ativa em modo demonstração (`supabaseUrl` vazio e `agendaAtiva: true`). Ao adotar domínio próprio, trocar `SITE_URL` em `build.py`.
- **Bibliotecas no próprio site (01/01/2027):** `supabase-js` 2.117.2 (arquivo `dist/umd/supabase.js` do pacote do npm, integridade sha512 conferida com o registro) e `qrcodejs` 1.0.0 (repositório original davidshimjs/qrcodejs) ficam em `src/vendor/` e são copiados para `dist/barrada-site/vendor/`. A CSP passou a `script-src 'self'`, sem CDN. Para atualizar uma biblioteca: baixar a versão nova, conferir a integridade, trocar o arquivo e o nome em `build.py` (`SB_JS`, `QR_JS`). **Ao publicar, remover `https://cdnjs.cloudflare.com` e `https://cdn.jsdelivr.net` da regra "Cabecalhos de seguranca" da Cloudflare**, se ela estiver ativa (mais permissiva, ela não quebra o site, mas deixa de proteger).
- `supabase/schema.sql` e `src/LEIA-ME.md` não são mais publicados no site (01/01/2027); o `robots.txt` deixou de citá-los.
- O pacote de hospedagem usa fontes próprias (`src/fonts.css`, `src/assets/fonts/`), sem Google Fonts e sem `preload`, que atrasou o FCP nos testes com rede lenta simulada. O CSS é embutido no `index.html` e os scripts usam `defer`, para reduzir o FCP. `dist/artifact.html` ainda carrega do Google.

- **Páginas por assunto (01/01/2027, aprovadas pelo usuário como primeiro item do acabamento):** o `build.py` chama `paginas.py`, que lê do `body.html` os 11 nichos, os prazos (ligados ao assunto por `prazosAssunto` do `config.js`) e a lista de documentos das dúvidas frequentes, e gera `/assuntos/` (índice) e `/assuntos/<slug>/` para cada nicho. **Fonte única continua sendo o `body.html`**: não escrever texto jurídico em `paginas.py`. Cada página tem `canonical`, descrição, JSON-LD (`WebPage` + `BreadcrumbList`), botão que abre o WhatsApp do site com o assunto já escolhido (`/?assunto=<rótulo>#whatsapp`, lido pelo `app.js`) e versão para impressão. O `sitemap.xml` lista as 13 URLs. Cada painel de nicho da página inicial tem o link "Ver a página sobre …". Documentos por assunto: só INSS, Servidor público e Execução fiscal têm lista própria nas dúvidas frequentes; os outros assuntos esperam a lista do usuário (acrescentar em "Que documentos devo separar?", no formato `Assunto: itens`; para um nicho novo, incluir o prefixo em `DOCS_NICHO`).

## Decisões do usuário (Fase 2, tomadas em 05/11/2026)
| # | Tema | Decisão |
|---|---|---|
| D1 | Pagamento antecipado da consulta | Obrigatório só na agenda online; o WhatsApp fica como caminho sem pagamento prévio |
| D2 | Acesso à Área do cliente | Código enviado por e-mail, sem senha (exige SMTP próprio). Implementado para clientes e advogado; não testado no Supabase real |
| D3 | Confirmação de pagamento | Manual no MVP; gateway com webhook depois |
| D4 | Plano do Supabase | Free nos testes; Pro (US$ 25/mês em 05/11/2026) ao abrir para clientes |
| D5 | Domínio | `wbarrada.adv.br`, registrado em 05/11/2026 |

## Backlog da Fase 3 (originado da Fase 4)
**Must**
1. Grade de modalidades em 3 colunas e texto cortado no celular. Causa: `renderMods()` define `style.gridTemplateColumns` direto no elemento. Usar classe ou media query.
2. `tr.row` do painel inacessível por teclado: usar `<button>` na linha ou `tabindex="0"` com Enter e Espaço.
3. O cliente lê `obs_admin` pela API: mover para tabela própria ou revogar o privilégio da coluna.
4. Reservas sem limite por cliente: limitar a 2 ativas em `criar_agendamento`.
5. SMTP próprio no Supabase: o padrão envia apenas 2 e-mails por hora.
6. Criar `_headers` com CSP, `frame-ancestors 'none'`, `X-Content-Type-Options`, `Referrer-Policy` e `Permissions-Policy`.
7. Bucket `comprovantes` com `file_size_limit` de 5 MB e `allowed_mime_types` restritos a JPEG, PNG e PDF.
8. `link_reuniao` e `link_cartao`: aceitar somente `https:`, com validação no banco e na exibição.
9. Dados iniciais da modalidade online dizem "…confirmação do pagamento": remover a palavra "pagamento".

**Should**
- Acessibilidade:
  - mover o foco para o título ao trocar de etapa;
  - `role="alert"` nas mensagens `.msg`;
  - contraste dos cartões `.past`;
  - rótulo em `#nmT`;
  - link "Ir para o conteúdo" funcional em todas as telas.
- Desempenho:
  - LCP de 3,0 s e CLS de 0,176 no celular;
  - fontes no próprio site com `preload` e CSS crítico embutido;
  - tamanho fixo para `svg.arc`.
- SEO: `robots.txt`, `sitemap.xml`, `canonical`, `og:image` absoluto em 1200 × 630, JSON-LD com `url`, `telephone`, `image` e `postalCode`, página 404.
- LGPD:
  - registrar o consentimento com data e versão da política;
  - ~~CPF opcional~~ — feito em 01/01/2027 por decisão do usuário (cadastro e "Meus dados" só conferem o CPF quando preenchido; o banco já aceitava vazio);
  - ~~informar a região do Supabase e o uso do Google Fonts (ou eliminá-lo)~~ — feito (fontes próprias; política de 01/01/2027 cita os provedores, a transferência internacional e o direito de reclamar à ANPD).
  - Política de 01/01/2027: confirmar qual inciso do art. 33 da LGPD ampara a transferência aos EUA (ex.: cláusulas contratuais dos provedores) `[VERIFICAR]`. Se a hospedagem for para a Cloudflare Pages, trocar "GitHub e Cloudflare" por "Cloudflare" no texto. **Antes de reabrir a agenda:** gravar o aceite da política com data e versão (coluna no banco).
- ~~Bibliotecas de CDN com SRI ou cópias locais~~ — feito em 01/01/2027 (cópias em `src/vendor/`). Pendente: testes incluídos no repositório e CI.

**Could**
- Botões "×" com no mínimo 24 px.
- Borda dos campos `--line-2` em `#76694f`.
- `scroll-padding-top`.
- Título da aba por tela.
- Carregar QR Code e Supabase sob demanda.
- ~~Logo em SVG~~ — feito em 25/11/2026 (`src/assets/logo.svg`, com "ADVOGADO" no singular).
- Trilha de auditoria.
- Captcha.

## Pendências de conteúdo
Foto definitiva adotada em 22/11/2026 (`src/assets/foto.jpg`, 800 × 1000, retrato de frente fornecido pelo usuário, também usado no Facebook e no carrossel); evitar fotos com relógio ou outros bens em destaque (Prov. 205/2021, art. 6º, parágrafo único). Link de cartão (InfinitePay) pendente. Valores, WhatsApp e chave PIX já estão no banco real.

## Prazos de guarda (aprovados pelo usuário em 06/11/2026)
Comprovantes e dados de consultas pagas: 5 anos após a consulta. Cadastro sem consulta realizada: 6 meses após o último uso. Reservas não pagas ou expiradas, com o resumo: 6 meses. Rotina de exclusão criada e agendada em 09/11/2026 (`aplicar_retencao`, em `supabase/schema.sql`).
