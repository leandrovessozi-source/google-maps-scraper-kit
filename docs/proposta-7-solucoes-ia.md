# Proposta: 7 soluções de IA e automação para PMEs

Baseada no carrossel "7 soluções" (slides 3 a 9). Cada solução tem o problema, o que se entrega, como construir, o escopo do MVP, o prazo e o modelo de cobrança.

> Valores e prazos são **referências de mercado para o Brasil (2026)**. Ajuste ao seu custo-hora e à região.

---

## 1. Visão geral: uma plataforma, sete produtos

Em vez de 7 projetos separados, monte **uma base técnica única** e venda módulos em cima dela. Assim, o segundo cliente custa bem menos que o primeiro.

| Camada | Ferramenta sugerida | Para quê |
|---|---|---|
| Orquestração | **n8n** (self-hosted) | Fluxos, gatilhos, integrações |
| Canal | **WhatsApp**: Evolution API (rápido) ou Meta Cloud API (oficial) | SDR, cobrança, pesquisa |
| Banco de dados | **Supabase** (Postgres + Auth + Storage) | Leads, clientes, pagamentos, respostas |
| IA | **API do Claude** (Anthropic) | Conversa, qualificação, triagem, textos, análise |
| Painéis | **Metabase** ou Looker Studio | Dashboard e relatórios |
| Pagamentos | **Asaas** ou Mercado Pago (Pix/boleto + webhooks) | Cobrança |
| Documentos | **Autentique**, ZapSign ou Clicksign | Assinatura eletrônica |
| Hospedagem | VPS (Hetzner, Contabo, Hostinger) + Docker | Tudo junto, custo baixo |

**Princípio:** cada cliente ganha um "tenant" (um id de empresa) no mesmo banco, e os fluxos do n8n são templates parametrizados.

---

## 2. As 7 soluções

### 2.1 Dashboard de resultados
- **Problema:** o dono não sabe quanto vendeu, quanto investiu nem de onde veio o cliente.
- **Entrega:** um painel único com faturamento, investimento em mídia, CAC, ROAS, ticket médio e origem dos clientes.
- **Como construir:**
  1. Conectores no n8n: Meta Ads, Google Ads, planilha ou ERP de vendas, CRM e WhatsApp.
  2. Normalizar os dados no Supabase (tabelas `vendas`, `investimentos`, `leads` com `origem`/UTM).
  3. Montar o painel no Metabase, com uma visão para o dono (5 números) e outra detalhada.
  4. Resumo semanal por WhatsApp, escrito pela IA ("vendeu 12% mais; o Instagram trouxe 40% dos clientes").
- **MVP:** 2 fontes de dados e 6 indicadores. **Prazo:** 1–2 semanas.
- **Cobrança:** implantação de R$ 1.500 a 4.000, mais manutenção de R$ 300 a 800/mês.

### 2.2 Agente de cobrança
- **Problema:** cliente atrasado e ninguém com tempo para correr atrás.
- **Entrega:** um agente que lembra, negocia e acompanha os pagamentos no WhatsApp.
- **Para quem:** clínicas, escolas, academias e qualquer negócio com mensalidade.
- **Como construir:**
  1. Webhook do Asaas/Mercado Pago grava as faturas e os status no Supabase.
  2. Régua de cobrança no n8n: D-3 (lembrete), D0 (vencimento, com Pix), D+3, D+7 e D+15.
  3. A IA responde às dúvidas e negocia **dentro de regras fixas** (parcelamento de até X vezes, desconto máximo de Y%). Fora disso, passa para um humano.
  4. Quando o pagamento é confirmado, envia o agradecimento e encerra a régua.
- **Cuidados:** respeitar o CDC (sem constrangimento e sem mensagens fora de horário) e a LGPD.
- **MVP:** régua + Pix + passagem para humano. **Prazo:** 1–2 semanas.
- **Cobrança:** implantação de R$ 2.000 a 5.000, mais mensalidade de R$ 400 a 1.200 (ou % do valor recuperado).

### 2.3 SDR no WhatsApp
- **Problema:** o lead chama e espera 3 horas pela resposta. Quando alguém responde, ele já esfriou.
- **Entrega:** uma IA que responde em segundos, qualifica e passa só o lead pronto para o vendedor.
- **Como construir:**
  1. A mensagem chega pelo WhatsApp e o n8n chama o agente de IA, que tem o prompt da empresa (produtos, preços, FAQ, perguntas de qualificação, como BANT ou similar).
  2. O agente coleta nome, necessidade, orçamento e prazo, e calcula uma nota de 0 a 100.
  3. Com nota acima do corte, o lead vai para o CRM e o vendedor é avisado com um resumo. Abaixo do corte, entra numa nutrição automática.
  4. Agendamento direto pelo Google Calendar.
- **MVP:** resposta, qualificação, passagem para o vendedor e registro no CRM. **Prazo:** 2 semanas.
- **Cobrança:** implantação de R$ 2.500 a 6.000, mais mensalidade de R$ 500 a 1.500.

### 2.4 SEO + blog no automático
- **Problema:** a empresa sabe que precisa aparecer no Google, mas não tem ninguém para produzir conteúdo.
- **Entrega:** uma análise completa de SEO e uma rotina de posts de blog feita com IA.
- **Como construir:**
  1. Auditoria inicial: técnica, palavras-chave locais e concorrentes, além da ficha do Google Meu Negócio.
  2. Pauta mensal gerada a partir das palavras-chave.
  3. No n8n, a IA escreve o rascunho, um **humano revisa** e o post é publicado no WordPress via API.
  4. Relatório mensal com dados do Search Console.
- **MVP:** auditoria + 4 posts/mês. **Prazo:** 1 semana de setup.
- **Cobrança:** auditoria de R$ 800 a 2.000, mais R$ 600 a 2.000/mês conforme o volume.

### 2.5 Proposta + assinatura
- **Problema:** a proposta comercial demora dias para sair e a venda esfria no meio do caminho.
- **Entrega:** proposta gerada e assinada no mesmo fluxo.
- **Como construir:**
  1. Um formulário (ou o próprio SDR da seção 2.3) coleta os dados do cliente e do escopo.
  2. A IA monta a proposta a partir de um modelo (Google Docs/HTML) e gera o PDF.
  3. O PDF é enviado ao Autentique/ZapSign, que manda o link por WhatsApp e e-mail.
  4. Quando o webhook confirma a assinatura, o fluxo atualiza o CRM, avisa a equipe e dispara a cobrança (seção 2.2).
- **MVP:** 1 modelo de proposta + assinatura + aviso. **Prazo:** 1 semana.
- **Cobrança:** implantação de R$ 1.500 a 3.500, mais R$ 200 a 500/mês.

### 2.6 Pesquisa de satisfação
- **Problema:** a empresa só descobre que o cliente está insatisfeito quando ele cancela.
- **Entrega:** uma pesquisa automática que coleta, organiza e aponta onde agir.
- **Como construir:**
  1. Gatilho por evento (atendimento concluído, 30 dias de contrato) dispara um NPS de 0 a 10 por WhatsApp.
  2. A IA classifica os comentários por tema e sentimento.
  3. Notas de 0 a 6 geram alerta imediato para o gestor. Notas 9 e 10 recebem um pedido de avaliação no Google.
  4. Os resultados entram no dashboard da seção 2.1.
- **MVP:** NPS + alerta + painel. **Prazo:** 1 semana.
- **Cobrança:** implantação de R$ 1.000 a 2.500, mais R$ 200 a 600/mês.

### 2.7 Recrutamento com IA
- **Problema:** 300 currículos para uma vaga e o RH lendo um por um.
- **Entrega:** triagem automática que filtra e ranqueia os candidatos.
- **Como construir:**
  1. Formulário ou e-mail de candidatura: o PDF vai para o Storage.
  2. A IA extrai os dados do currículo e compara com os critérios da vaga, gerando uma nota e uma justificativa.
  3. O RH recebe um ranking com o top 10 e convida os escolhidos para a entrevista pelo WhatsApp.
- **Cuidados:** critérios objetivos e auditáveis, **sem uso de idade, gênero, foto, endereço ou etnia**. A decisão final é sempre humana. Também é preciso respeitar a LGPD (consentimento e prazo de retenção).
- **MVP:** triagem + ranking + convite. **Prazo:** 1–2 semanas.
- **Cobrança:** implantação de R$ 1.500 a 4.000, mais um valor por vaga ou mensalidade de R$ 300 a 1.000.

---

## 3. Ordem de construção recomendada

| Fase | Semanas | O que construir | Por quê |
|---|---|---|---|
| 0 | 1 | Base: VPS, n8n, Supabase, WhatsApp, IA | Tudo depende disso |
| 1 | 2–3 | **SDR (2.3) + Cobrança (2.2)** | Maior dor e ROI mais fácil de provar |
| 2 | 4–5 | **Proposta (2.5) + Dashboard (2.1)** | Fecham o ciclo lead → venda → caixa |
| 3 | 6–7 | **Pesquisa (2.6) + SEO (2.4)** | Retenção e aquisição |
| 4 | 8 | **Recrutamento (2.7)** | Outro público (RH) |

**Pacote "ciclo completo":** SDR + Proposta + Cobrança + Dashboard, vendidos juntos com cerca de 20% de desconto.

---

## 4. Como encontrar clientes (usando este kit)

O **Google Maps Scraper Kit** deste repositório gera listas de prospecção por nicho e cidade:

- Cobrança e pesquisa: `clínica odontológica`, `escola de idiomas`, `academia`, `escola infantil`
- SDR e proposta: `imobiliária`, `energia solar`, `agência de viagens`, `planejados`
- SEO: negócios com **nota alta e poucas avaliações** ou **sem site** (o campo `website` vem vazio)
- Recrutamento: `agência de empregos`, redes de varejo e franquias

Exemplo: `/scrape clínica odontológica em Porto Alegre`. Depois, filtre quem não tem site ou tem poucas avaliações.

Use a lista para uma abordagem **individual e consultiva**, nunca para disparo em massa.

---

## 5. Riscos e conformidade
- **LGPD:** contrato de operador de dados, consentimento e direito de exclusão.
- **WhatsApp:** a API oficial (Meta) é mais segura contra banimento. A Evolution API é mais barata, mas tem risco.
- **IA:** sempre com uma saída para um humano, limites de negociação e registro das conversas.
- **Custo variável:** API de IA e mensagens do WhatsApp. Repasse esse custo na mensalidade ou cobre por volume.
