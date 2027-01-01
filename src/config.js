/* Configuração do site.
   Sem supabaseUrl/supabaseAnonKey, o site roda em modo demonstração. */
window.SITE_CONFIG = {
  agendaAtiva: false,         // false = agendamento suspenso; true = agenda online de volta (rodar build.py depois)
  supabaseUrl: "https://pgwgsniiwgvsghvlrlas.supabase.co",
  supabaseAnonKey: "sb_publishable_SfWxULLOdb0KqzhiGR6yZA_MbS9WmyB",   // chave pública (a segurança está nas regras do banco)
  foto: "foto.jpg",                   // ex.: "foto.jpg" (retrato 4:5, mínimo 800 x 1000 px, na mesma pasta)
  privacidadeAtualizada: "01/01/2027",    // data exibida na Política de Privacidade
  /* Prazos → assunto da agenda (aprovado em 22/11/2026).
     A chave é o título do prazo, igual ao da seção "Prazos que costumam passar despercebidos".
     O valor é uma opção do seletor "Assunto da consulta". */
  prazosAssunto: {
    "Desistir de compra feita fora da loja": "Consumidor",
    "Defeito fácil de ver em produto ou serviço": "Consumidor",
    "Seguro negado": "Consumidor",
    "Negócio feito por engano, golpe ou ameaça": "Imobiliário e contratos",
    "Prejuízo causado por outra pessoa": "Outro assunto",
    "Dívida com documento e aluguel atrasado": "Imobiliário e contratos",
    "Cheque sem fundo": "Outro assunto",
    "Imóvel alugado vendido sem oferta ao inquilino": "Imobiliário e contratos",
    "Renovação de aluguel de ponto comercial": "Imobiliário e contratos",
    "Aviso para sair do imóvel alugado": "Imobiliário e contratos",
    "Problema grave na construção": "Imobiliário e contratos",
    "Imóvel com metragem menor": "Imobiliário e contratos",
    "Imóvel com defeito escondido": "Imobiliário e contratos",
    "Anular decisão de assembleia de condomínio": "Imobiliário e contratos",
    "Pensão alimentícia atrasada": "Família",
    "Abrir o inventário": "Inventário",
    "INSS negou ou cortou o benefício": "INSS",
    "Revisão de aposentadoria ou pensão": "INSS",
    "Direitos de quem saiu do emprego": "Trabalhista",
    "Cobrar valores do governo": "Servidor público",
    "Correção de precatório e RPV": "Precatórios e RPV",
    "Imposto recolhido a mais": "Outro assunto"
  },
  /* Explicações curtas dos subtópicos das áreas (balões do site e páginas /assuntos/).
     A chave é o texto do item, igual ao de body.html. Texto informativo, sem promessa de resultado (Provimento 205/2021). */
  explicacoesTemas: {
      "Compra e venda de imóveis": "Análise de documentos do imóvel e do vendedor, contrato e escritura. Para imóvel acima de 30 salários mínimos, a lei exige escritura pública (Código Civil, art. 108).",
      "Locações": "Contratos de aluguel residencial e comercial, reajuste, despejo, renovação e devolução do imóvel. A base é a Lei do Inquilinato (Lei 8.245/1991).",
      "Usucapião": "Forma de adquirir a propriedade pela posse prolongada, contínua e sem oposição, com prazos que variam conforme o caso (Código Civil, arts. 1.238 a 1.244). Pode ser feita na Justiça ou no cartório de imóveis.",
      "Adjudicação compulsória": "Para quem pagou o imóvel e não recebeu a escritura do vendedor. Pode ser pedida na Justiça ou, cumpridos os requisitos, no cartório de imóveis (Lei 6.015/1973, art. 216-B).",
      "Reintegração de posse": "Medida para recuperar a posse de imóvel ocupado indevidamente (esbulho). Quando a perda da posse tem menos de ano e dia, o pedido de liminar segue rito mais rápido (Código de Processo Civil, arts. 558 e 560).",
      "Regularização de imóveis e matrículas": "Acertos na matrícula, como retificação de área, averbação de construção e registro de títulos antigos. Em núcleos urbanos informais, pode haver Reurb (Lei 13.465/2017).",
      "Assessoria a condomínios e conflitos de vizinhança": "Convenção, regimento, cobrança de taxas e conflitos como barulho, infiltração e obras. A base está no Código Civil (direitos de vizinhança, arts. 1.277 e seguintes; condomínio edilício, arts. 1.331 e seguintes).",
      "Elaboração e revisão de contratos": "Redação e leitura crítica de contratos antes da assinatura, para deixar claros direitos, prazos, multas e garantias de cada parte.",
      "Divórcio": "Não há prazo mínimo de casamento nem necessidade de apontar culpa. Quando há acordo, em certos casos pode ser feito em cartório.",
      "Pensão alimentícia": "Fixação, revisão ou cobrança de alimentos. O valor considera a necessidade de quem recebe e a possibilidade de quem paga (Código Civil, art. 1.694).",
      "Guarda e convivência": "Definição de com quem o filho mora e de como será a convivência com cada genitor. A guarda compartilhada é a regra quando ambos estão aptos (Código Civil, art. 1.584, § 2º).",
      "Reconhecimento de paternidade": "Para quem quer ver a paternidade registrada, de forma voluntária ou por ação de investigação, em regra com exame de DNA (Lei 8.560/1992).",
      "Filiação socioafetiva": "Reconhecimento de vínculo de pai ou mãe baseado no afeto e na convivência, e não no sangue. Pode ser feito na Justiça e, em certos casos, no cartório.",
      "Holding familiar e planejamento sucessório": "Organização do patrimônio ainda em vida, com instrumentos como doação, testamento e empresa da família. Cada caso exige análise tributária e familiar própria.",
      "Inventário judicial": "Necessário quando os herdeiros não estão de acordo e, em regra, quando há herdeiro menor ou incapaz (Código de Processo Civil, art. 610). O inventário deve ser aberto em até 2 meses do falecimento (CPC, art. 611).",
      "Inventário extrajudicial (em cartório)": "Feito por escritura no cartório, quando os herdeiros são capazes e estão de acordo, sempre com advogado (Código de Processo Civil, art. 610, §§ 1º e 2º). Costuma ser mais rápido que o judicial.",
      "Testamento": "Documento em que a pessoa define o destino de seus bens após a morte. Havendo herdeiros necessários, metade do patrimônio fica reservada a eles (Código Civil, art. 1.846).",
      "Auxílio por incapacidade temporária (auxílio-doença)": "Para o segurado que fica temporariamente incapaz para o trabalho por doença ou acidente (Lei 8.213/1991, art. 59). Em regra, exige 12 contribuições, com exceções previstas em lei.",
      "Auxílio-acidente": "Indenização mensal para o segurado que fica com sequela permanente que reduz sua capacidade de trabalho após acidente (Lei 8.213/1991, art. 86). Pode ser recebido junto com o salário.",
      "Aposentadoria urbana": "Depois da Reforma da Previdência (Emenda Constitucional 103/2019), exige idade mínima e tempo de contribuição. Quem já contribuía antes de novembro de 2019 pode ter regras de transição mais vantajosas.",
      "Aposentadoria especial": "Para quem trabalhou exposto a agentes nocivos à saúde, como ruído, calor ou produtos químicos (Lei 8.213/1991, art. 57). A prova principal é o PPP, fornecido pela empresa.",
      "BPC/LOAS": "Benefício de um salário mínimo para pessoa idosa a partir de 65 anos ou pessoa com deficiência, em situação de baixa renda familiar (Lei 8.742/1993, art. 20). Não é aposentadoria, não exige contribuição e não paga 13º.",
      "Pensão por morte": "Paga aos dependentes do segurado que faleceu, como cônjuge, companheiro e filhos (Lei 8.213/1991, art. 74). A duração para o cônjuge varia conforme a idade e o tempo de união (art. 77).",
      "Salário-maternidade": "Pago por 120 dias em caso de parto, adoção ou guarda para adoção (Lei 8.213/1991, art. 71). Também cabe para seguradas desempregadas, dentro do período de qualidade de segurado.",
      "Revisão de benefício": "Pedido para corrigir erro no cálculo ou no enquadramento de um benefício já concedido. Em regra, o prazo é de 10 anos (Lei 8.213/1991, art. 103).",
      "Aumento abusivo da mensalidade": "Reajustes anuais e por faixa etária têm limites. Para maiores de 60 anos, é vedado reajuste só pela mudança de idade (Estatuto da Pessoa Idosa, art. 15, § 3º).",
      "Cancelamento indevido do plano": "No plano individual, a operadora só pode cancelar por fraude ou atraso superior a 60 dias no último ano, com aviso prévio até o 50º dia (Lei 9.656/1998, art. 13, parágrafo único, II). Planos coletivos seguem regras próprias.",
      "Negativa de cobertura": "Recusa de exame, cirurgia, medicamento ou internação. O rol da ANS é a referência básica, e a lei admite cobertura fora dele em certas condições (Lei 14.454/2022).",
      "Concessionárias de água, luz, telefonia, internet e outros serviços": "Cobranças indevidas, cortes e falhas na prestação de serviços essenciais. O Código de Defesa do Consumidor exige serviço adequado e contínuo (art. 22).",
      "Nome negativado sem motivo": "Inclusão indevida em cadastros como SPC e Serasa. O consumidor deve ser avisado por escrito antes da inclusão (Código de Defesa do Consumidor, art. 43, § 2º).",
      "Extravio de bagagem e cobranças indevidas": "Bagagem perdida ou danificada em voo e valores cobrados sem base. Quem paga quantia indevida pode ter direito à devolução em dobro, salvo engano justificável (Código de Defesa do Consumidor, art. 42, parágrafo único).",
      "Empréstimo fraudulento ou não contratado": "Contrato feito em seu nome sem autorização, com descontos ou parcelas que você não reconhece. O banco responde por fraudes de terceiros em suas operações (Súmula 479 do STJ).",
      "Descontos indevidos no benefício ou na conta": "Descontos de associações, seguros ou tarifas que você não autorizou. É possível pedir a suspensão e a devolução do que foi descontado.",
      "Rescisão e verbas rescisórias": "Saldo de salário, férias, 13º, aviso prévio e FGTS no fim do contrato. O pagamento deve ocorrer em até 10 dias do término (CLT, art. 477, § 6º), e a ação deve ser proposta em até 2 anos (Constituição, art. 7º, XXIX).",
      "Horas extras e jornada": "A jornada normal é de até 8 horas por dia e 44 por semana, e a hora extra tem adicional mínimo de 50% (Constituição, art. 7º, XIII e XVI).",
      "Acidente de trabalho": "Acidente no trabalho ou doença ligada a ele. Após a alta do auxílio acidentário, o empregado tem garantia de emprego de 12 meses (Lei 8.213/1991, art. 118).",
      "Progressão e promoção funcional": "Avanço na carreira do servidor conforme o plano de cargos do órgão. Diferenças não pagas prescrevem em 5 anos (Decreto 20.910/1932).",
      "Gratificações e diferenças remuneratórias": "Vantagens previstas em lei e não pagas, ou pagas a menor. Em regra, é possível cobrar os últimos 5 anos (Decreto 20.910/1932).",
      "Terço constitucional de férias": "Adicional de um terço sobre a remuneração das férias, garantido também ao servidor público (Constituição, art. 7º, XVII, e art. 39, § 3º).",
      "Processo administrativo disciplinar (PAD)": "Defesa do servidor acusado de infração funcional. É garantido o direito ao contraditório e à ampla defesa (Constituição, art. 5º, LV).",
      "Mandado de segurança": "Ação rápida contra ato ilegal de autoridade que fere direito comprovado por documentos. O prazo é de 120 dias a partir do ato (Lei 12.016/2009, art. 23).",
      "Cumprimento individual de sentença coletiva": "Quem é beneficiado por uma ação coletiva (de sindicato, associação ou Ministério Público) pode cobrar sua parte individualmente. Há prazo para isso, que deve ser conferido em cada caso.",
      "Impugnação de cálculos": "Conferência dos valores apresentados, como índice de correção, juros e período. Nas condenações da Fazenda Pública, desde dezembro de 2021 se aplica a taxa Selic (Emenda Constitucional 113/2021, art. 3º).",
      "Expedição de RPV e precatório": "Dívidas do poder público reconhecidas na Justiça são pagas por RPV (valores menores, pagamento mais rápido) ou precatório (Constituição, art. 100). O limite da RPV varia entre União, estados e municípios.",
      "IPTU": "Imposto municipal sobre imóvel urbano. A cobrança judicial prescreve em 5 anos da constituição definitiva do crédito (Código Tributário Nacional, art. 174).",
      "ISS": "Imposto municipal sobre serviços (Lei Complementar 116/2003). Cobranças em duplicidade, de quem não presta o serviço no município ou de profissional já baixado podem ser contestadas.",
      "ITBI": "Imposto municipal na compra de imóvel. O STJ decidiu que a base é o valor da transação declarado pelo contribuinte, que se presume correto, e não um valor fixado unilateralmente pelo município (Tema 1.113)."
  },
  /* Temas de prazos que recebem a nota do art. 30, I junto aos botões */
  prazosTemasGoverno: ["Governo e impostos"]
};
