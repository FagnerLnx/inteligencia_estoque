# PRD - LogiNexo: Monitor de Inventário
## Product Requirements Document

---

## 1. VISÃO GERAL DO PRODUTO

### 1.1 Nome do Produto
**LogiNexo - Monitor de Inventário: Setor Automotivo/Consumo**

**Tagline:** "Conectando Dados a Decisões Logísticas"

### 1.2 Propósito
Transformar dados públicos dispersos (IBGE, FGV, balanços corporativos, relatórios setoriais) em inteligência de mercado acionável sobre gestão de inventário, permitindo que indústrias e operadores logísticos comparem seu desempenho com benchmarks setoriais e tomem decisões baseadas em dados concretos.

### 1.3 Problema que Resolve
**Dores identificadas:**
- Gestores de logística não sabem se seus indicadores de inventário estão competitivos
- Falta de visibilidade sobre performance do setor (giro de estoque, acuracidade, perdas)
- Dados públicos existem mas estão dispersos e não são acionáveis
- Empresas tomam decisões de inventário "no escuro", sem referência de mercado
- Benchmarking tradicional é caro e demorado (consultorias cobram R$10k+)

**Impacto do problema:**
- Estoque parado (capital imobilizado desnecessariamente)
- Perdas por obsolescência acima da média do setor
- Investimentos em tecnologia/processos sem saber se são prioritários
- Dificuldade em justificar orçamentos para melhorias logísticas

---

## 2. PÚBLICO-ALVO

### 2.1 Perfil do Cliente Ideal (ICP)

**Segmento Primário: Indústrias de Médio Porte**
- **Setor:** Automotivo (autopeças, componentes) e Bens de Consumo (alimentos, bebidas, higiene)
- **Localização:** Grande São Paulo (ABC Paulista, Guarulhos, Osasco, Barueri)
- **Porte:** Faturamento R$50M - R$500M/ano
- **Operação:** CD próprio ou terceirizado, 3.000m² - 15.000m²
- **SKUs gerenciados:** 500 - 5.000 itens ativos

**Segmento Secundário: Operadores Logísticos (3PL)**
- **Tipo:** Empresas que gerenciam estoques de múltiplos clientes
- **Localização:** Mesmas regiões acima
- **Porte:** 10.000m² - 50.000m² de área operacional
- **Necessidade:** Demonstrar eficiência competitiva para conquistar/reter clientes

### 2.2 Persona Principal: Gerente/Coordenador de Logística

**Perfil demográfico:**
- Idade: 32-50 anos
- Formação: Tecnólogo/Bacharel em Logística, Administração ou Engenharia
- Cargo: Gerente de Logística, Coordenador de Supply Chain, Analista Sênior de Estoque
- Experiência: 8-20 anos em operações logísticas

**Perfil comportamental:**
- Responsável por apresentar indicadores mensais/trimestrais para Diretoria
- Pressionado a reduzir custos sem comprometer disponibilidade
- Busca dados para justificar investimentos em WMS, automação, treinamentos
- Consome conteúdo: LinkedIn (artigos técnicos), webinars ILOS/IMAM, podcasts de supply chain

**Objetivos profissionais:**
- Melhorar KPIs de inventário (giro, acuracidade, cobertura)
- Reduzir perdas por obsolescência/vencimento
- Comprovar eficiência da operação vs mercado
- Subir para posição de Gerente/Diretor de Supply Chain

**Desafios do dia a dia:**
- "Meu giro de estoque está bom comparado ao mercado?"
- "A acuracidade de 96% é competitiva ou estou atrasado?"
- "Como convencer a diretoria a investir R$200k em WMS?"
- "Preciso de dados de mercado para minha apresentação na sexta"

### 2.3 Persona Secundária: Diretor de Operações/Supply Chain

**Perfil demográfico:**
- Idade: 40-60 anos
- Formação: MBA, Pós-graduação em Gestão
- Cargo: Diretor de Operações, Diretor de Supply Chain, COO

**Objetivos profissionais:**
- Reduzir capital de giro imobilizado em estoque
- Benchmarking estratégico vs concorrentes
- Tomada de decisão sobre insourcing/outsourcing de armazenagem

**Como usa o produto:**
- Recebe resumo executivo do Gerente de Logística
- Consulta em decisões estratégicas trimestrais/semestrais
- Usa dados em Board Meetings e planejamento orçamentário

---

## 3. OBJETIVOS DE NEGÓCIO

### 3.1 Objetivos Primários (Fase 1 - Validação: Meses 1-3)

**Objetivo 1: Validar disposição de pagamento**
- Meta: 5 clientes pagantes até o 3º mês
- Métrica: Taxa de conversão de proposta > 20%
- Validação: Pelo menos 2 renovações após 1º mês

**Objetivo 2: Validar qualidade dos insights**
- Meta: NPS > 8/10 nos primeiros 5 clientes
- Métrica: Pelo menos 3 depoimentos espontâneos sobre valor gerado
- Validação: Zero cancelamentos por "falta de valor percebido"

**Objetivo 3: Estabelecer autoridade de mercado**
- Meta: 500 seguidores no LinkedIn em 3 meses
- Métrica: 10% de engajamento em posts com insights
- Validação: 3+ solicitações de orçamento via conteúdo orgânico

### 3.2 Objetivos Secundários (Fase 2 - Escala: Meses 4-12)

**Objetivo 4: Crescimento de receita**
- Meta: 20 clientes ativos (MRR: R$6k - R$20k dependendo do tier)
- Métrica: Churn < 10% ao mês
- Validação: LTV > 12 meses

**Objetivo 5: Eficiência operacional**
- Meta: Produzir relatório mensal em < 8h de trabalho
- Métrica: Automatizar 70% da coleta de dados
- Validação: Capacidade de entregar 20 relatórios/mês sozinho

---

## 4. REQUISITOS FUNCIONAIS

### 4.1 MVP - Relatório Mensal (Versão 1.0)

**Formato de Entrega:**
- Documento PDF profissional, 8-12 páginas
- Enviado por email até dia 10 de cada mês
- Referente aos dados do mês anterior (ex: relatório de fevereiro enviado dia 10/março)

**Estrutura do Relatório:**

#### **Seção 1: Resumo Executivo (1 página)**
- 3-5 insights principais do mês (bullet points)
- 1 gráfico de destaque
- Recomendação principal ("Ação do Mês")

#### **Seção 2: Giro de Estoque Setorial (2-3 páginas)**
**Dados apresentados:**
- Giro de estoque médio: Automotivo vs Bens de Consumo
- Comparativo trimestral (evolução últimos 3 meses)
- Benchmarking por porte de empresa (pequeno/médio/grande)
- Análise de tendência: aceleração ou desaceleração

**Fontes de dados:**
- Balanços públicos de empresas listadas (B3)
- Relatórios setoriais IBGE/FGV
- Estudos ILOS, IMAM, CNI

**Insights gerados:**
- "Setor automotivo apresentou giro 12% menor que trimestre anterior - sinal de aumento de estoque de segurança"
- "Empresas com faturamento R$100M-R$300M têm giro 1,8x maior que acima de R$500M"

#### **Seção 3: Acuracidade de Inventário (2 páginas)**
**Dados apresentados:**
- Acuracidade média por setor (%)
- Distribuição: quantas empresas atingem >95%, >98%, >99%
- Impacto financeiro de divergências (estimativa de perdas)
- Correlação: acuracidade x adoção de WMS/tecnologia

**Fontes de dados:**
- Relatórios de auditorias setoriais
- Estudos de caso publicados
- Pesquisas ABML, CSCMP Brasil

**Insights gerados:**
- "Apenas 23% das empresas automotivas atingem >98% de acuracidade - investimento em RFID cresceu 40%"
- "Cada 1% de melhoria na acuracidade reduz perdas em média R$150k/ano em empresas médias"

#### **Seção 4: Perdas e Obsolescência (2 páginas)**
**Dados apresentados:**
- Taxa média de perdas por setor (% do estoque total)
- Principais causas: vencimento, dano, roubo, obsolescência
- Comparativo regional (ABC vs Interior vs Nacional)
- Sazonalidade das perdas

**Fontes de dados:**
- Relatórios de sustentabilidade corporativa
- Estudos sobre perdas no setor (ABIA, Anfavea)
- Dados IBGE sobre desperdício

**Insights gerados:**
- "Perdas por obsolescência no setor de consumo subiram 18% - ciclo de vida dos produtos encurtou"
- "Empresas do ABC têm 30% mais perdas por roubo que média nacional"

#### **Seção 5: Indicadores Complementares (1-2 páginas)**
**Dados apresentados:**
- Cobertura de estoque média (dias)
- Tempo médio de inventário cíclico
- Adoção de tecnologias (WMS, RFID, automação)
- Investimentos em logística interna por setor

**Insights gerados:**
- "Cobertura média caiu de 45 para 38 dias - empresas reduzindo capital de giro"
- "Investimento em WMS cresceu 60% no automotivo - ROI médio de 14 meses"

#### **Seção 6: Tendências e Recomendações (1 página)**
- Análise de tendências de longo prazo (6-12 meses)
- Recomendações práticas para gestores
- Próximos passos sugeridos

**Exemplo:**
- "Tendência: Giro acelerando = momento de revisar políticas de estoque mínimo"
- "Recomendação: Auditar acuracidade trimestralmente para acompanhar mercado"

---

### 4.2 Conteúdo de Prospecção: Newsletter Quinzenal LinkedIn

**Objetivo:** Gerar autoridade e leads através de micro-insights

**Formato:**
- Post nativo LinkedIn (não link externo)
- 1.200-1.800 caracteres
- 1 dado concreto + 1 insight acionável
- CTA suave ao final

**Estrutura padrão:**

```
🔍 [TÍTULO CHAMATIVO COM DADO IMPACTANTE]

[Contexto em 2-3 linhas]

📊 O que os dados mostram:
• [Dado 1 - específico e surpreendente]
• [Dado 2 - comparativo]
• [Dado 3 - tendência]

💡 O que isso significa para sua operação:
[Insight prático e acionável em 3-4 linhas]

⚠️ Atenção:
[Alerta ou oportunidade identificada]

---
Esses dados fazem parte do Monitor de Inventário LogiNexo, 
que entrega inteligência de mercado mensal para gestores 
de logística. Quer saber mais? Me chama no direct.

#SupplyChain #Logística #GestãoDeEstoque
```

**Frequência:** A cada 15 dias (2x por mês)

**Temas alternados:**
- Semana 1: Giro de estoque
- Semana 3: Acuracidade ou Perdas

---

## 5. REQUISITOS NÃO-FUNCIONAIS

### 5.1 Qualidade dos Dados
- **Precisão:** Dados verificados em pelo menos 2 fontes independentes
- **Atualidade:** Dados com no máximo 60 dias de defasagem
- **Transparência:** Fontes citadas em rodapé de cada gráfico/tabela

### 5.2 Design e Apresentação
- **Profissionalismo:** Layout limpo, identidade visual consistente
- **Legibilidade:** Fonte mínima 10pt, gráficos auto-explicativos
- **Formato:** PDF otimizado (< 5MB), compatível com qualquer leitor

### 5.3 Entrega
- **Pontualidade:** Relatório entregue até dia 10 de cada mês, sem exceção
- **Confiabilidade:** Email com confirmação de leitura
- **Suporte:** Resposta a dúvidas sobre relatório em até 48h

### 5.4 Confidencialidade
- **Dados agregados:** Nunca expor dados individuais de empresas privadas
- **Anonimização:** Benchmarks sempre em faixas (pequeno/médio/grande)
- **LGPD:** Não coletar dados pessoais de clientes além do necessário para faturamento

---

## 6. MODELO DE NEGÓCIO

### 6.1 Estrutura de Precificação

**Tier 1: ESSENCIAL - R$ 297/mês**
- Relatório mensal padrão (PDF)
- Dados setoriais gerais (Automotivo + Consumo)
- Envio por email
- Sem suporte dedicado (FAQ e email geral)

**Target:** PMEs, Analistas que pagam do próprio bolso, Operadores Logísticos pequenos

**Tier 2: PROFISSIONAL - R$ 597/mês**
- Tudo do Essencial +
- Análise comparativa personalizada (empresa vs setor)
- 1 reunião trimestral de 30min para discutir insights
- Prioridade no suporte (resposta em 24h)

**Target:** Gerentes de Logística com budget aprovado, Indústrias médias

**Tier 3: PREMIUM - R$ 997/mês**
- Tudo do Profissional +
- Relatório customizado com KPIs específicos da empresa
- Reunião mensal de 1h (análise + recomendações)
- Alertas em tempo real (eventos críticos de mercado)
- Acesso antecipado a novos relatórios/estudos

**Target:** Diretores de Supply Chain, Indústrias grandes, Consultorias estratégicas

### 6.2 Método de Pagamento
- **Recorrência:** Assinatura mensal (não exige contrato anual)
- **Formas:** PIX, Boleto, Cartão de Crédito (via plataforma de pagamento)
- **Faturamento:** Pessoa Física inicialmente (MEI futuro)
- **Cancelamento:** Aviso prévio de 30 dias

### 6.3 Projeção de Receita (12 meses)

**Cenário Conservador:**
- Mês 3: 5 clientes (3 Essencial + 2 Profissional) = R$ 2.085/mês
- Mês 6: 10 clientes (5 Essencial + 4 Profissional + 1 Premium) = R$ 4.870/mês
- Mês 12: 20 clientes (8 Essencial + 10 Profissional + 2 Premium) = R$ 10.330/mês

**Cenário Otimista:**
- Mês 12: 35 clientes (12 Essencial + 18 Profissional + 5 Premium) = R$ 19.335/mês

---

## 7. CASOS DE USO

### 7.1 Caso de Uso Primário: Justificar Investimento em WMS

**Ator:** Gerente de Logística da IndústriaX (setor automotivo, R$120M faturamento)

**Situação:**
- Acuracidade atual: 94%
- Diretoria questiona: "Vale a pena investir R$250k em WMS?"
- Gerente precisa de dados para fundamentar decisão

**Como o LogiNexo resolve:**
1. Gerente recebe relatório mensal mostrando:
   - Acuracidade média do setor: 96,5%
   - Empresas com WMS: 98,2% de acuracidade
   - Custo de divergências de 2%: ~R$180k/ano em perdas
2. Calcula ROI: R$250k investimento ÷ R$90k economia anual = payback 2,8 anos
3. Apresenta na reunião com gráficos do relatório LogiNexo
4. Diretoria aprova projeto baseado em benchmarking setorial

**Resultado:** Cliente renova assinatura + indica para 2 colegas do setor

---

### 7.2 Caso de Uso Secundário: Negociar Budget Anual

**Ator:** Coordenador de Supply Chain da EmpresaY (bens de consumo, R$80M faturamento)

**Situação:**
- Fechamento de budget 2027
- CFO quer cortar 15% do orçamento de logística
- Coordenador precisa defender investimentos

**Como o LogiNexo resolve:**
1. Usa dados do relatório:
   - Giro de estoque da empresa: 8,2x/ano
   - Média do setor (mesmo porte): 6,5x/ano
   - Isso representa R$2,3M menos capital imobilizado que concorrentes
2. Apresenta: "Estamos 26% mais eficientes que média - corte pode comprometer essa vantagem"
3. CFO mantém budget e reconhece eficiência da área

**Resultado:** Cliente passa de Tier 1 para Tier 2 (quer reuniões trimestrais)

---

### 7.3 Caso de Uso Terciário: Operador Logístico Conquistar Cliente

**Ator:** Diretor Comercial de 3PL LogisticZ

**Situação:**
- Disputando contrato com grande indústria farmacêutica
- Concorrente alega ter "melhores indicadores de mercado"
- Precisa comprovar eficiência operacional

**Como o LogiNexo resolve:**
1. Apresenta em proposta comercial:
   - Acuracidade média 3PL no Brasil: 95,8%
   - Acuracidade da LogisticZ: 98,1%
   - Giro de estoque 3PL: 12x/ano vs LogisticZ: 15x/ano
2. Usa gráficos do relatório em apresentação
3. Ganha contrato de R$400k/ano

**Resultado:** Cliente Premium (R$ 997/mês) + case de sucesso para marketing

---

## 8. JORNADA DO USUÁRIO

### 8.1 Descoberta
**Canal:** LinkedIn (posts orgânicos quinzenais)

**Exemplo de jornada:**
1. Gerente vê post: "83% das indústrias automotivas têm giro de estoque abaixo de 7x - sua empresa está nessa estatística?"
2. Comenta perguntando sobre fonte dos dados
3. Fagner responde e oferece enviar "amostra do relatório mensal"
4. Gerente pede amostra

### 8.2 Consideração
**Material:** Amostra gratuita (versão resumida do último relatório)

**Conteúdo da amostra:**
- 4 páginas (vs 10 páginas da versão completa)
- 1 seção completa (ex: Giro de Estoque)
- Resumo executivo
- CTA: "Relatório completo disponível por R$ 297/mês"

**Tempo médio:** 3-7 dias até tomada de decisão

### 8.3 Conversão
**Ação:** Proposta comercial via WhatsApp/Email

**Conteúdo:**
- 3 tiers de preço
- Exemplos de insights do último mês
- Garantia: "Cancele a qualquer momento, sem multa"
- Pagamento: Link de checkout (Stripe/Hotmart/Kiwify)

### 8.4 Onboarding
**Primeira experiência:**
1. Cliente paga
2. Recebe email de boas-vindas em até 2h
3. Próximo relatório enviado em até 10 dias
4. Email perguntando feedback após 15 dias

### 8.5 Retenção
**Estratégias:**
- Email personalizado todo mês: "Olá [Nome], acabei de enviar o relatório de [Mês]. Destaque: [insight mais relevante]"
- Check-in trimestral (Tier 2 e 3): "Como os insights têm ajudado nas suas decisões?"
- Programa de indicação: "Indique um colega, ganhe 1 mês grátis"

---

## 9. MÉTRICAS DE SUCESSO

### 9.1 Métricas de Produto (Qualidade)

**M1: Net Promoter Score (NPS)**
- Meta: > 8/10 (promotores)
- Medição: Survey enviado a cada 3 meses
- Pergunta: "De 0 a 10, você recomendaria o LogiNexo para um colega?"

**M2: Engagement com Relatório**
- Meta: > 60% dos clientes abrem email em até 48h
- Meta: > 30% fazem download do PDF
- Ferramenta: Tracker de emails (Mailchimp, SendGrid)

**M3: Feedback Qualitativo**
- Meta: Pelo menos 1 depoimento por mês
- Exemplo: "Usei os dados na reunião de diretoria e aprovaram meu projeto"

### 9.2 Métricas de Negócio (Crescimento)

**M4: MRR (Monthly Recurring Revenue)**
- Meta Mês 3: R$ 2.000
- Meta Mês 6: R$ 5.000
- Meta Mês 12: R$ 10.000

**M5: Taxa de Conversão**
- Meta: > 20% de amostras grátis → clientes pagantes
- Fórmula: (Novos clientes / Amostras enviadas) x 100

**M6: Churn Rate**
- Meta: < 10% ao mês (90% de retenção)
- Aceitável: Churn nos primeiros 2 meses (teste do produto)
- Crítico: Churn após 6+ meses (problema de valor)

**M7: Customer Lifetime Value (LTV)**
- Meta: > 12 meses de permanência média
- Cálculo: Receita média por cliente x Tempo médio de assinatura

**M8: CAC (Custo de Aquisição de Cliente)**
- Meta: < R$ 100 por cliente (orgânico via LinkedIn)
- Cálculo: Tempo investido x custo/hora ÷ clientes adquiridos

### 9.3 Métricas de Marketing (Autoridade)

**M9: Seguidores LinkedIn**
- Meta Mês 3: 500 seguidores
- Meta Mês 6: 1.000 seguidores
- Meta Mês 12: 2.500 seguidores

**M10: Engajamento Posts**
- Meta: > 10% (curtidas + comentários / alcance)
- Benchmark: 5% é média do LinkedIn B2B

**M11: Inbound Leads**
- Meta: 3+ solicitações de orçamento por mês via LinkedIn
- Origem: Posts orgânicos, não anúncios pagos

---

## 10. PREMISSAS E RESTRIÇÕES

### 10.1 Premissas

**P1: Acesso a Dados Públicos**
- IBGE, FGV, B3 mantêm dados abertos e atualizados
- Balanços corporativos permanecem públicos (Lei das S.A.)

**P2: Disposição de Pagamento**
- Gestores de logística têm budget discricionário de R$ 300-1.000/mês
- Empresas veem inteligência de mercado como investimento, não gasto

**P3: Disponibilidade de Tempo**
- Fagner consegue dedicar 15-20h/mês ao produto (paralelamente ao CLT)
- Produção do relatório se torna mais eficiente com automação progressiva

**P4: Ciclo de Vendas Curto**
- B2B médio porte decide em 1-2 semanas (não precisa licitação)
- Ticket baixo (< R$ 1.000) permite decisão unilateral do gestor

### 10.2 Restrições

**R1: Recursos Financeiros**
- Budget inicial: R$ 0 (bootstrapped)
- Sem verba para anúncios pagos (crescimento orgânico apenas)
- Ferramentas gratuitas/freemium até atingir R$ 5k MRR

**R2: Recursos Humanos**
- Fagner trabalha sozinho (sem equipe)
- Máximo 20 clientes simultaneamente na Fase 1
- Automação necessária para escalar além disso

**R3: Recursos Tecnológicos**
- Sem desenvolvimento de software na Fase 1 (apenas PDF + email)
- Uso de ferramentas no-code/low-code
- Dashboard online apenas na Fase 2 (após validação)

**R4: Escopo Geográfico**
- Foco inicial: Grande São Paulo (ABC, Guarulhos, Capital)
- Dados nacionais mas aplicação regional
- Expansão geográfica apenas após PMF (Product-Market Fit)

**R5: Escopo Setorial**
- Apenas Automotivo e Bens de Consumo inicialmente
- Outros setores (pharma, eletrônicos, químico) na Fase 2

---

## 11. RISCOS E MITIGAÇÕES

### 11.1 Risco de Mercado

**R1: Clientes não percebem valor suficiente para pagar**
- **Probabilidade:** Média
- **Impacto:** Alto (morte do produto)
- **Mitigação:** 
  - Validar com 10 potenciais clientes ANTES de produzir 1º relatório
  - Perguntar: "Pagaria R$ 300/mês por isso?" e observar linguagem corporal
  - Oferecer 1º mês grátis para primeiros 3 clientes (feedback intenso)

**R2: Concorrência de consultorias grandes**
- **Probabilidade:** Baixa (mercado é de nicho)
- **Impacto:** Médio
- **Mitigação:**
  - Posicionamento: "Inteligência acessível" vs consultoria de R$ 50k
  - Foco em PMEs que grandes consultorias ignoram
  - Velocidade: relatório mensal vs estudos trimestrais/anuais

**R3: Dados públicos se tornam restritos/pagos**
- **Probabilidade:** Baixa
- **Impacto:** Alto
- **Mitigação:**
  - Diversificar fontes (nunca depender de 1 única)
  - Construir base própria de dados (scraping legal, parcerias)
  - Relacionamento com entidades setoriais (ABML, ILOS)

### 11.2 Risco Operacional

**R4: Não conseguir produzir relatório no prazo**
- **Probabilidade:** Média (sobrecarga com CLT)
- **Impacto:** Alto (quebra de confiança)
- **Mitigação:**
  - Template robusto (70% do relatório é estrutura fixa)
  - Automação progressiva de coleta (web scraping, APIs)
  - Buffer de 5 dias: começar produção dia 1º, entregar dia 10

**R5: Qualidade dos dados questionada**
- **Probabilidade:** Baixa (fontes confiáveis)
- **Impacto:** Crítico (credibilidade zero)
- **Mitigação:**
  - Dupla checagem: cruzar 2+ fontes para cada dado
  - Transparência total: citar fonte em cada gráfico
  - Disclaimer: "Dados agregados, não substituem auditoria interna"

### 11.3 Risco Financeiro

**R6: Crescimento lento = inviabilidade financeira**
- **Probabilidade:** Alta (produto novo)
- **Impacto:** Médio (frustração, mas não falência)
- **Mitigação:**
  - Manter CLT como fonte principal de renda
  - Meta realista: 5 clientes em 3 meses (R$ 1.500 MRR)
  - Considerar consultoria pontual para clientes Premium (receita extra)

---

## 12. ROADMAP DE DESENVOLVIMENTO

### 12.1 Fase 0: Pré-Lançamento (4 semanas)

**Semana 1-2: Estruturação**
- [ ] Criar template do relatório (Google Docs/Canva)
- [ ] Definir fontes de dados principais (listar URLs, APIs)
- [ ] Mapear 20 potenciais clientes no LinkedIn
- [ ] Escrever 4 posts de aquecimento (agendar publicação)

**Semana 3-4: Validação**
- [ ] Produzir relatório MOCKUP (dados reais, análise completa)
- [ ] Enviar para 10 contatos e perguntar: "Pagaria R$ 300/mês?"
- [ ] Coletar feedback: o que falta? o que é desnecessário?
- [ ] Ajustar relatório baseado em feedbacks
- [ ] Definir tier de preço inicial (testar 297, 597 ou 997)

### 12.2 Fase 1: Validação de Mercado (3 meses)

**Mês 1: Primeiros Clientes**
- [ ] Publicar 2 posts no LinkedIn com insights
- [ ] Oferecer amostra grátis para 15 leads qualificados
- [ ] Meta: 3 clientes pagantes (qualquer tier)
- [ ] Produzir e entregar 1º relatório oficial
- [ ] Coletar feedback intenso (call de 30min com cada cliente)

**Mês 2: Ajustes e Crescimento**
- [ ] Implementar melhorias baseadas em feedback do Mês 1
- [ ] Publicar 2 novos posts + 1 case de sucesso (anonimizado)
- [ ] Meta: 5 clientes totais (2 novos)
- [ ] Testar tier 2 (R$ 597) com 1 cliente
- [ ] Começar automação de coleta de dados (scrapers simples)

**Mês 3: Consolidação**
- [ ] Meta: 8 clientes totais
- [ ] Medir: NPS, taxa de renovação, engajamento
- [ ] Decisão GO/NO-GO: continuar ou pivotar?
- [ ] Se GO: planejar Fase 2 (escala)
- [ ] Se NO-GO: analisar por que falhou e ajustar ou encerrar

### 12.3 Fase 2: Escalonamento (Meses 4-12)

**Mês 4-6: Automação e Eficiência**
- [ ] Automatizar 70% da coleta de dados (Python scripts)
- [ ] Reduzir tempo de produção para < 8h/relatório
- [ ] Meta: 15 clientes
- [ ] Contratar freelancer para design (se MRR > R$ 5k)

**Mês 7-9: Expansão de Oferta**
- [ ] Lançar relatório setorial adicional (ex: setor químico)
- [ ] Criar produto complementar (webinar trimestral)
- [ ] Meta: 25 clientes
- [ ] Explorar parcerias (associações setoriais)

**Mês 10-12: Profissionalização**
- [ ] Migrar para MEI/empresa
- [ ] Desenvolver dashboard online (MVP)
- [ ] Meta: 35 clientes, R$ 15k+ MRR
- [ ] Decisão: dedicação full-time ou manter CLT?

---

## 13. CRITÉRIOS DE SUCESSO (GO/NO-GO)

### 13.1 Após 3 Meses (Decisão Crítica)

**Critérios para CONTINUAR (GO):**
- ✅ Mínimo 5 clientes pagantes ativos
- ✅ Taxa de renovação > 70% (máx 1-2 cancelamentos)
- ✅ NPS médio > 7/10
- ✅ Pelo menos 2 depoimentos positivos espontâneos
- ✅ Inbound leads acontecendo (mesmo que poucos)

**Critérios para PAUSAR/PIVOTAR (NO-GO):**
- ❌ Menos de 3 clientes após esforço genuíno de vendas
- ❌ Taxa de renovação < 50%
- ❌ Feedback consistente: "Não vejo valor nisso"
- ❌ Zero inbound leads (problema de posicionamento/conteúdo)

**Ações se NO-GO:**
1. Análise profunda: problema é produto ou distribuição?
2. Entrevistas com cancelados: por que saíram?
3. Decisão: 
   - Pivotar para outro formato (consultoria 1-on-1?)
   - Mudar público-alvo (tentar varejo? e-commerce?)
   - Encerrar e focar 100% em CLT

---

## 14. CONCLUSÃO E PRÓXIMOS PASSOS

### 14.1 Resumo Executivo do PRD

O **LogiNexo - Monitor de Inventário** transforma dados públicos dispersos em inteligência de mercado acionável para gestores de logística em indústrias e operadores logísticos. O produto resolve a dor de benchmarking caro e demorado, oferecendo insights mensais por R$ 297-997/mês através de relatórios em PDF.

**Diferenciais:**
- ✅ Acessível (10x mais barato que consultoria tradicional)
- ✅ Recorrente (insights mensais vs estudos anuais)
- ✅ Acionável (dados + análise + recomendações)
- ✅ Credível (fontes públicas transparentes + expertise de 15 anos)

**Modelo de Validação:**
- Fase 0 (1 mês): Criar mockup + validar com 10 prospects
- Fase 1 (3 meses): Conquistar 5-8 clientes, testar PMF
- Fase 2 (9 meses): Escalar para 25-35 clientes, automatizar

**Decisão GO/NO-GO em 3 meses** baseada em: clientes ativos, retenção, NPS e inbound leads.

### 14.2 Próximos Passos Imediatos (Esta Semana)

**Passo 1: Criar Template do Relatório**
- Ferramenta: Google Docs ou Canva
- Estrutura: 10 páginas conforme Seção 4.1 deste PRD
- Incluir: Marca LogiNexo, tagline, paleta de cores

**Passo 2: Mapear Fontes de Dados**
- Listar URLs: IBGE, FGV, B3, relatórios setoriais
- Testar acesso: dados estão atualizados? são gratuitos?
- Criar planilha de controle: "Fonte | Dado | Frequência de Atualização"

**Passo 3: Produzir Mockup do 1º Relatório**
- Tema: "Monitor de Inventário - Janeiro 2026"
- Usar dados reais (mesmo que de meses anteriores)
- Objetivo: ter algo concreto para mostrar a prospects

**Passo 4: Identificar 10 Potenciais Clientes**
- Perfil: Gerentes de Logística no LinkedIn (ABC Paulista)
- Critério: Empresas de médio porte, setores automotivo/consumo
- Ação: Conectar + interagir com conteúdo deles (aquecer relacionamento)

**Passo 5: Escrever 1º Post LinkedIn**
- Tema: Insight sobre giro de estoque (usar dado real do mockup)
- CTA: "Quer saber mais sobre sua posição vs mercado? Comenta aqui"
- Publicar em até 7 dias

---

## 15. APÊNDICES

### 15.1 Glossário de Termos

**Giro de Estoque:** Número de vezes que o estoque é renovado em um período (quanto maior, melhor a eficiência).  
Fórmula: Custo das Mercadorias Vendidas ÷ Estoque Médio

**Acuracidade de Inventário:** Percentual de precisão entre estoque físico e estoque sistêmico.  
Fórmula: (Itens Corretos ÷ Itens Totais) x 100

**Cobertura de Estoque:** Número de dias que o estoque atual consegue suprir a demanda.  
Fórmula: Estoque Atual ÷ Demanda Média Diária

**NPS (Net Promoter Score):** Métrica de satisfação do cliente (0-10). Promotores (9-10), Neutros (7-8), Detratores (0-6).

**MRR (Monthly Recurring Revenue):** Receita recorrente mensal (soma de todas as assinaturas ativas).

**Churn Rate:** Taxa de cancelamento mensal.  
Fórmula: (Clientes Cancelados ÷ Clientes Início do Mês) x 100

**CAC (Customer Acquisition Cost):** Custo para adquirir 1 cliente.  
Fórmula: Investimento em Marketing/Vendas ÷ Novos Clientes

**LTV (Lifetime Value):** Receita total gerada por 1 cliente durante todo relacionamento.  
Fórmula: Ticket Médio x Tempo Médio de Retenção

---

### 15.2 Referências e Inspirações

**Produtos Similares (Internacional):**
- Supply Chain Dive (newsletter + insights de mercado)
- FreightWaves SONAR (inteligência de frete e logística)
- Gartner Supply Chain Reports (benchmarking B2B)

**Diferencial do LogiNexo:**
- Foco Brasil (dados locais, moeda local)
- Preço acessível (não enterprise)
- Nicho específico: inventário em indústria/3PL

**Fontes de Dados Principais:**
- IBGE: Pesquisa Industrial Mensal (PIM), Comércio (PMC)
- FGV: Índices de Preços, Sondagens Empresariais
- B3: Balanços de empresas listadas (seção "Relações com Investidores")
- Antaq: Movimentação portuária
- ANTT: Dados de transporte rodoviário
- CNI/FIESP: Sondagens industriais regionais
- ILOS/IMAM: Estudos e pesquisas de logística

---

### 15.3 Template de Proposta Comercial

**Assunto Email:** "LogiNexo - Inteligência de Inventário para [Nome da Empresa]"

**Corpo:**

Olá [Nome],

Vi que você atua como [Cargo] na [Empresa] e imagino que gestão de inventário seja um desafio constante por aí, certo?

Criei o **LogiNexo** justamente para resolver isso: transformo dados públicos (IBGE, FGV, balanços setoriais) em **inteligência de mercado acionável** sobre inventário.

**O que você recebe todo mês:**
📊 Giro de estoque médio do setor automotivo/consumo  
📈 Benchmarking de acuracidade (sua empresa vs mercado)  
💡 Análise de perdas e obsolescência  
🎯 Insights práticos para reuniões com diretoria  

**3 opções de assinatura:**
- **Essencial**: R$ 297/mês (relatório padrão)
- **Profissional**: R$ 597/mês (+ análise personalizada + reunião trimestral)
- **Premium**: R$ 997/mês (+ customização + reunião mensal)

Fiz uma **amostra do último relatório** (4 páginas) para você ter ideia do conteúdo. Quer que eu envie?

Abs,  
Fagner Oliveira  
LogiNexo - Conectando Dados a Decisões Logísticas  
(11) 94591-9369

---

**FIM DO PRD v1.0**  
Data: Fevereiro 2026  
Responsável: Fagner Peçanha de Oliveira  
Próxima Revisão: Após validação com 10 prospects (Semana 4)

