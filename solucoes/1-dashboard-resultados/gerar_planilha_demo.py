"""Gera a planilha demo do Dashboard de Resultados (clínica odontológica fictícia).

Uso:  python3 gerar_planilha_demo.py  ->  cria dashboard_demo_clinica.xlsx ao lado deste arquivo.

Abas:
  Leads         - cada contato recebido (data, canal, status)
  Vendas        - cada procedimento vendido (data, código do paciente, procedimento, valor, canal, pagamento)
  Investimentos - quanto foi gasto por mês em cada canal
  Resumo        - fórmulas que cruzam tudo por mês e canal (é a aba que o Looker Studio lê)

Todos os dados são fictícios. Para um cliente real, apague as linhas de Leads/Vendas/Investimentos
e cole os dados dele; a aba Resumo recalcula sozinha.
"""
import random
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

random.seed(42)

MESES = [date(2025, 12, 1)] + [date(2026, m, 1) for m in range(1, 12)]  # dez/25 a nov/26

# canal: (leads/mês base, taxa de fechamento, investimento/mês base)
CANAIS = {
    "Instagram (Meta Ads)": (110, 0.14, 6000),
    "Google Ads": (70, 0.24, 7000),
    "Google Maps": (45, 0.25, 0),
    "Indicação": (25, 0.50, 0),
    "Site / Orgânico": (20, 0.20, 0),
}
# sazonalidade: janeiro e julho mais fracos, março e outubro mais fortes
SAZONAL = {1: 0.80, 2: 0.95, 3: 1.10, 4: 1.00, 5: 1.00, 6: 0.95, 7: 0.85,
           8: 1.00, 9: 1.05, 10: 1.12, 11: 1.08, 12: 0.90}

PROCEDIMENTOS = [  # nome, preço base, peso
    ("Limpeza e avaliação", 250, 30),
    ("Restauração", 350, 18),
    ("Clareamento", 900, 14),
    ("Tratamento de canal", 1200, 10),
    ("Aparelho ortodôntico", 2800, 6),
    ("Implante", 3500, 4),
    ("Prótese", 2200, 4),
    ("Lentes de contato dental", 9000, 1),
]
PAGAMENTOS = [("Pix", 40), ("Cartão de crédito", 45), ("Boleto", 10), ("Dinheiro", 5)]
STATUS_NAO_FECHOU = [("Novo", 35), ("Agendou", 30), ("Não compareceu", 20), ("Perdido", 15)]


def escolher(opcoes):
    return random.choices([o[0] for o in opcoes], weights=[o[-1] for o in opcoes])[0]


def dias_do_mes(m):
    prox = date(m.year + (m.month == 12), m.month % 12 + 1, 1)
    return (prox - m).days


leads, vendas, investimentos = [], [], []
paciente = 0
for i, mes in enumerate(MESES):
    crescimento = 1 + 0.025 * i  # a clínica cresce ~2,5% ao mês
    for canal, (base_leads, taxa, base_inv) in CANAIS.items():
        if base_inv:
            inv = round(base_inv * crescimento * random.uniform(0.9, 1.1), -1)
            investimentos.append((mes, canal, inv))
        n = int(base_leads * crescimento * SAZONAL[mes.month] * random.uniform(0.9, 1.1))
        for _ in range(n):
            d = mes + timedelta(days=random.randrange(dias_do_mes(mes)))
            if random.random() < taxa:
                leads.append((d, canal, "Fechou"))
                paciente += 1
                nome, preco, _ = random.choices(PROCEDIMENTOS, weights=[p[2] for p in PROCEDIMENTOS])[0]
                valor = round(preco * random.uniform(0.9, 1.15), -1)
                d_venda = min(d + timedelta(days=random.randint(0, 6)), mes + timedelta(days=dias_do_mes(mes) - 1))
                vendas.append((d_venda, f"PAC-{paciente:05d}", nome, valor, canal, escolher(PAGAMENTOS)))
            else:
                leads.append((d, canal, escolher(STATUS_NAO_FECHOU)))

leads.sort()
vendas.sort()

wb = Workbook()
CAB = Font(bold=True, color="FFFFFF")
FUNDO = PatternFill("solid", fgColor="D9774F")
MOEDA = '"R$" #,##0.00'
DATA = "DD/MM/YYYY"
MES_FMT = "MMM/YYYY"


def aba(ws, titulo, cabecalho, linhas, formatos, formula_mes_col=None):
    ws.title = titulo
    ws.append(cabecalho + (["Mês"] if formula_mes_col else []))
    for c in ws[1]:
        c.font, c.fill, c.alignment = CAB, FUNDO, Alignment(horizontal="center")
    for r, linha in enumerate(linhas, start=2):
        ws.append(list(linha))
        if formula_mes_col:
            ws.cell(r, len(cabecalho) + 1, f"=DATE(YEAR({formula_mes_col}{r}),MONTH({formula_mes_col}{r}),1)")
    for col, fmt in formatos.items():
        for cell in ws[col][1:]:
            cell.number_format = fmt
    if formula_mes_col:
        for cell in ws[get_column_letter(len(cabecalho) + 1)][1:]:
            cell.number_format = MES_FMT
    for i in range(1, ws.max_column + 1):
        ws.column_dimensions[get_column_letter(i)].width = 24
    ws.freeze_panes = "A2"


aba(wb.active, "Leads", ["Data", "Canal", "Status"], leads, {"A": DATA}, formula_mes_col="A")
aba(wb.create_sheet(), "Vendas", ["Data", "Paciente", "Procedimento", "Valor", "Canal", "Pagamento"],
    vendas, {"A": DATA, "D": MOEDA}, formula_mes_col="A")
aba(wb.create_sheet(), "Investimentos", ["Mês", "Canal", "Valor investido"], investimentos,
    {"A": MES_FMT, "C": MOEDA})

# Resumo: uma linha por mês x canal, tudo em fórmula
ws = wb.create_sheet("Resumo")
linhas = [(m, c) for m in MESES for c in CANAIS]
aba(ws, "Resumo", ["Mês", "Canal", "Investimento", "Leads", "Vendas", "Faturamento"], [], {})
for r, (m, c) in enumerate(linhas, start=2):
    ws.cell(r, 1, m).number_format = MES_FMT
    ws.cell(r, 2, c)
    ws.cell(r, 3, f"=SUMIFS(Investimentos!C:C,Investimentos!A:A,A{r},Investimentos!B:B,B{r})").number_format = MOEDA
    ws.cell(r, 4, f"=COUNTIFS(Leads!D:D,A{r},Leads!B:B,B{r})")
    ws.cell(r, 5, f"=COUNTIFS(Vendas!G:G,A{r},Vendas!E:E,B{r})")
    ws.cell(r, 6, f"=SUMIFS(Vendas!D:D,Vendas!G:G,A{r},Vendas!E:E,B{r})").number_format = MOEDA

saida = Path(__file__).with_name("dashboard_demo_clinica.xlsx")
wb.save(saida)
fat = sum(v[3] for v in vendas)
inv = sum(i[2] for i in investimentos)
print(f"{saida.name}: {len(leads)} leads, {len(vendas)} vendas, faturamento R$ {fat:,.0f}, "
      f"investimento R$ {inv:,.0f}, ROAS {fat / inv:.1f}x, ticket médio R$ {fat / len(vendas):,.0f}")
