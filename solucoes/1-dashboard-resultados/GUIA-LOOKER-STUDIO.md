# Solução 1: Dashboard de Resultados (guia para iniciantes)

**Tempo:** cerca de 40 minutos na primeira vez e 10 minutos nas próximas.
**Custo:** R$ 0 (Google Sheets + Looker Studio são gratuitos).
**Você vai precisar de:** uma conta Google e a planilha demo
"Dashboard Demo - Clínica Odontológica (dados fictícios)" no seu Google Drive.

---

## O que você vai ter no final

```
┌──────────────────────────────────────────────────────────────────┐
│  CLÍNICA SORRISO · Painel de Resultados   [Período ▾] [Canal ▾]  │
├────────────┬────────────┬────────────┬────────────┬──────────────┤
│ Faturamento│ Investido  │  Clientes  │    CAC     │     ROAS     │
│ R$ 64 mil  │ R$ 15 mil  │     75     │  R$ 430    │     2,3x     │
│  ▲ 8%      │  ▲ 3%      │  ▲ 5%      │  ▼ 2%      │   ▲ 4%       │
├────────────┴────────────┴────────────┴────────────┴──────────────┤
│  Faturamento x Investimento por mês (linha)                      │
├───────────────────────────────┬──────────────────────────────────┤
│  De onde vêm os clientes      │  Tabela por canal:               │
│  (barras por canal)           │  Leads · Vendas · CAC · ROAS     │
├───────────────────────────────┼──────────────────────────────────┤
│  O que mais vende (rosca)     │  Funil de leads (barras)         │
└───────────────────────────────┴──────────────────────────────────┘
```

---

## Passo 1: Conhecer a planilha (2 min)

Abra a planilha no Google Drive. Ela tem 4 abas:

| Aba | O que tem | Quem preenche |
|---|---|---|
| **Leads** | Cada contato recebido: data, canal e status | Cliente (ou automação no futuro) |
| **Vendas** | Cada venda: data, procedimento, valor e canal | Cliente |
| **Investimentos** | Quanto foi gasto por mês em cada canal pago | Cliente |
| **Resumo** | Fórmulas que juntam tudo por mês e canal | **Ninguém mexe**, calcula sozinha |

> A coluna **Mês** (a última das abas Leads e Vendas) é uma fórmula. Não apague.
> O nome do **Canal** precisa ser escrito **igual** em todas as abas.

---

## Passo 2: Criar o relatório e conectar a planilha (5 min)

1. Acesse **lookerstudio.google.com** e entre com a mesma conta Google.
2. Clique em **Criar → Relatório**.
3. Na lista de conectores, escolha **Planilhas Google**.
4. Selecione a planilha **Dashboard Demo - Clínica Odontológica** e a aba **Resumo**.
5. Deixe marcado "Usar a primeira linha como cabeçalho" e clique em **Adicionar**, depois em **Adicionar ao relatório**.

Repita para as outras abas que vamos usar. Clique em **Recurso → Gerenciar fontes de dados adicionadas → Adicionar uma fonte de dados → Planilhas Google** e adicione:
- a aba **Vendas**
- a aba **Leads**

No fim, você terá 3 fontes: *Resumo*, *Vendas* e *Leads*.

---

## Passo 3: Ajustar o tipo do campo Mês (3 min)

Faça isto em **cada uma das 3 fontes**:

1. **Recurso → Gerenciar fontes de dados adicionadas → Editar** (na fonte).
2. Ache o campo **Mês** e, na coluna "Tipo", escolha **Data e hora → Ano e mês**.
3. Na fonte **Resumo**, confira também os tipos: **Investimento** e **Faturamento** como **Moeda → BRL (R$)**, e **Leads** e **Vendas** como **Número**.
4. Clique em **Concluído**.

---

## Passo 4: Criar os indicadores (campos calculados) (5 min)

Ainda editando a fonte **Resumo**, clique em **Adicionar um campo** (no canto superior direito) e crie os 4 campos abaixo. Copie a fórmula exatamente como está:

| Nome do campo | Fórmula | Tipo |
|---|---|---|
| **CAC** | `SUM(Investimento) / SUM(Vendas)` | Moeda → BRL |
| **ROAS** | `SUM(Faturamento) / SUM(Investimento)` | Número (1 casa decimal) |
| **Ticket médio** | `SUM(Faturamento) / SUM(Vendas)` | Moeda → BRL |
| **Conversão** | `SUM(Vendas) / SUM(Leads)` | Porcentagem |

O que cada indicador significa, para você explicar ao cliente:
- **CAC (custo por cliente):** quanto custou, em anúncio, para conquistar cada cliente.
- **ROAS:** quantos reais voltaram para cada R$ 1 investido em anúncio. Um ROAS de 2,3x significa que cada R$ 1 virou R$ 2,30.
- **Ticket médio:** quanto cada cliente gasta, em média.
- **Conversão:** de cada 100 contatos, quantos viraram clientes.

> Canais sem investimento (Indicação, Google Maps) ficam **sem CAC e sem ROAS**. Isso é esperado, porque não houve gasto.

---

## Passo 5: Montar a página (20 min)

Para cada item abaixo: clique em **Inserir**, escolha o tipo de gráfico, desenhe a área na página e configure no painel da direita (aba **Configuração**).

### 5.1 Cabeçalho e filtros
- **Inserir → Texto**: "Painel de Resultados · Clínica Sorriso".
- **Inserir → Controle de período**: em "Período padrão", escolha **Últimos 12 meses** ou **Personalizado**.
  - Configure a **Dimensão do período** de cada gráfico como **Mês**.
- **Inserir → Lista suspensa** (controle): fonte **Resumo**, campo de controle **Canal**.

### 5.2 Os 5 cartões de números (Visão geral)
**Inserir → Visão geral** (scorecard), 5 vezes, todos com a fonte **Resumo**:

| Cartão | Métrica |
|---|---|
| 1 | Faturamento |
| 2 | Investimento |
| 3 | Vendas (renomeie para "Clientes") |
| 4 | CAC |
| 5 | ROAS |

Em cada cartão, em **Período de comparação**, escolha **Período anterior**. Isso mostra a setinha ▲▼ com a variação percentual.

> **Truque:** monte o primeiro cartão do jeito que quiser, depois use Ctrl+C / Ctrl+V e só troque a métrica.

### 5.3 Gráfico de linha: Faturamento x Investimento
- **Inserir → Gráfico de série temporal**, fonte **Resumo**.
- Dimensão: **Mês**. Métricas: **Faturamento** e **Investimento**.

### 5.4 Barras: de onde vêm os clientes
- **Inserir → Gráfico de barras**, fonte **Resumo**.
- Dimensão: **Canal**. Métrica: **Vendas**. Classificar por **Vendas (decrescente)**.

### 5.5 Tabela por canal
- **Inserir → Tabela**, fonte **Resumo**.
- Dimensão: **Canal**. Métricas: **Leads, Vendas, Conversão, Faturamento, CAC, ROAS**.
- Em **Estilo**, ative **Mapa de calor** na coluna ROAS. Fica muito visual.

### 5.6 Rosca: o que mais vende
- **Inserir → Gráfico de rosca**, fonte **Vendas**.
- Dimensão: **Procedimento**. Métrica: **Valor** (soma).

### 5.7 Funil de leads
- **Inserir → Gráfico de barras**, fonte **Leads**.
- Dimensão: **Status**. Métrica: **Contagem de registros** (Record Count).

> O filtro "Canal" só age sozinho nos gráficos da fonte **Resumo**. Para valer também em Vendas e Leads, clique no controle, vá em **Configuração** e ative a opção de aplicar a todas as fontes que tenham o campo **Canal**. Como o campo tem o mesmo nome nas 3 abas, isso funciona.

---

## Passo 6: Deixar com cara profissional (5 min)

**Tema e layout → Personalizar**:
- Cor principal: **#D9774F** (laranja terracota)
- Texto: **#1F1B18** (quase preto)
- Fundo da página: **#F5F1EC** (bege claro)
- Fonte: **Inter** ou **Roboto**

Dica: coloque os 5 cartões numa faixa escura (**Inserir → Retângulo**, cor #1F1B18, com o texto dos cartões em branco). É o mesmo estilo do carrossel que você viu.

---

## Passo 7: Entregar ao cliente (2 min)

- **Compartilhar → Gerenciar acesso → Qualquer pessoa com o link → Leitor**. O cliente abre no celular.
- **Compartilhar → Programar entrega**: o painel vai por e-mail em PDF toda segunda às 8h.
  É o "relatório semanal automático" e já justifica a mensalidade.

---

## Como usar a demo numa reunião de venda

Abra o painel e conte esta história (os números da demo foram feitos para isso):

1. **"Você sabe quanto custa cada cliente que vem do Instagram?"** Mostre o CAC por canal.
2. **"Olha: Google Maps e indicação trazem quase metade das vendas, e de graça."**
   Isso abre a porta para vender a **Pesquisa de Satisfação** (mais avaliações no Google) e o **SEO**.
3. **"Veja o funil: muita gente agenda e não aparece."** Isso abre a porta para o **SDR no WhatsApp**.
4. Feche com: *"Isso aqui é com dados de exemplo. Com os seus, fica pronto em uma semana."*

---

## Como trocar para um cliente real

1. No Drive, clique com o botão direito na planilha demo → **Fazer uma cópia** e renomeie com o nome do cliente.
2. Apague as linhas de dados (mantenha o cabeçalho e as fórmulas da coluna **Mês**) e cole os dados do cliente.
3. Na aba **Resumo**, ajuste os meses (coluna A) e os nomes dos canais (coluna B) do cliente. Depois arraste as fórmulas para baixo, se precisar de mais linhas.
4. No Looker Studio, abra o relatório demo → **⋮ → Fazer uma cópia** e, na janela, troque a fonte de dados para a planilha nova.
5. Confira os números e compartilhe.

---

## Próximo nível (depois do primeiro cliente)

| Melhoria | Como |
|---|---|
| Investimento automático do Meta e Google Ads | Conector nativo do Google Ads no Looker; para o Meta, um conector como Supermetrics ou Windsor.ai (pago), ou um fluxo n8n que grava na aba Investimentos |
| Vendas automáticas do sistema do cliente | Fluxo n8n puxando do ERP/CRM para a planilha |
| Resumo semanal pelo WhatsApp escrito por IA | Fluxo n8n que lê a aba Resumo, pede o texto à IA e envia |
| Vários clientes num só lugar | Migrar para Supabase + Metabase (veja a proposta geral) |

---

## Recriar a planilha demo
O arquivo `gerar_planilha_demo.py` gera a planilha de novo (`python3 gerar_planilha_demo.py`).
Para outro nicho (academia, escola), edite as listas `CANAIS` e `PROCEDIMENTOS` no topo do arquivo.
