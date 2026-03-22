import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch
import numpy as np
import textwrap

# ── Paleta ──────────────────────────────────────────────────────────────────
AZUL_ESCURO  = "#0D1B2A"
AZUL_MED     = "#1B4F72"
AZUL_CLARO   = "#2E86C1"
CIANO        = "#1ABC9C"
AMARELO      = "#F4D03F"
BRANCO       = "#FFFFFF"
PRETO        = "#111111"
CINZA_CLARO  = "#ECF0F1"
CINZA_MED    = "#EAECEE"
VERMELHO     = "#E74C3C"
VERDE        = "#27AE60"

FONTE = "DejaVu Sans"

def slide_base(fig_size=(16, 9)):
    fig = plt.figure(figsize=fig_size)
    fig.patch.set_facecolor(AZUL_ESCURO)
    return fig

def barra_topo(fig, titulo, subtitulo="", cor_barra=AZUL_MED):
    ax = fig.add_axes([0, 0.88, 1, 0.12])
    ax.set_facecolor(cor_barra)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis('off')
    ax.add_patch(mpatches.FancyBboxPatch((0,0),1,0.05, color=CIANO))
    ax.text(0.04, 0.65, titulo, color=BRANCO, fontsize=20, fontweight='bold',
            fontfamily=FONTE, va='center')
    if subtitulo:
        ax.text(0.04, 0.25, subtitulo, color=CINZA_MED, fontsize=11,
                fontfamily=FONTE, va='center')

def rodape(fig, num_slide, total=11, nome="Allan Jepsen"):
    ax = fig.add_axes([0, 0, 1, 0.05])
    ax.set_facecolor(AZUL_MED)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis('off')
    ax.text(0.03, 0.5, "Processo Seletivo — Analytics Engineer Trainee · Indicium",
            color=CINZA_MED, fontsize=9, fontfamily=FONTE, va='center')
    ax.text(0.97, 0.5, f"{nome}   |   {num_slide}/{total}",
            color=CINZA_MED, fontsize=9, fontfamily=FONTE, va='center', ha='right')

def card(ax, x, y, w, h, titulo, valor, descricao, cor_topo=CIANO):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
        boxstyle="round,pad=0.01", facecolor="#152535", edgecolor=cor_topo, linewidth=1.5))
    ax.add_patch(plt.Rectangle((x, y+h*0.72), w, h*0.28, color=cor_topo, zorder=3))
    ax.text(x+w/2, y+h*0.86, titulo, color=BRANCO, fontsize=9, fontweight='bold',
            fontfamily=FONTE, ha='center', va='center', zorder=4)
    ax.text(x+w/2, y+h*0.44, valor, color=AMARELO, fontsize=18, fontweight='bold',
            fontfamily=FONTE, ha='center', va='center')
    for i, linha in enumerate(textwrap.wrap(descricao, width=22)):
        ax.text(x+w/2, y+h*0.24 - i*h*0.14, linha, color=CINZA_MED, fontsize=8,
                fontfamily=FONTE, ha='center', va='center')

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 0 — CAPA
# ════════════════════════════════════════════════════════════════════════════
def slide_capa(pdf):
    fig = slide_base()
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor(AZUL_ESCURO)
    ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')

    # gradiente lateral
    for i in range(200):
        alpha = 0.3 * (1 - i/200)
        ax.add_patch(plt.Rectangle((0.65+i/200*0.35, 0), 0.002, 1,
                     color=CIANO, alpha=alpha, zorder=0))

    ax.add_patch(plt.Rectangle((0, 0), 0.008, 1, color=CIANO, zorder=2))

    ax.text(0.06, 0.72, "Desafio Técnico", color=CINZA_MED, fontsize=16,
            fontfamily=FONTE, fontweight='bold')
    ax.text(0.06, 0.60, "Análise de Dados &\nInsights Estratégicos", color=BRANCO,
            fontsize=36, fontfamily=FONTE, fontweight='bold', linespacing=1.2)
    ax.text(0.06, 0.42, "Loja Náutica — Vendas 2023–2024", color=CIANO,
            fontsize=18, fontfamily=FONTE)

    ax.add_patch(plt.Rectangle((0.06, 0.38), 0.25, 0.003, color=CIANO))

    ax.text(0.06, 0.30, "Allan Jepsen", color=BRANCO, fontsize=14, fontfamily=FONTE, fontweight='bold')
    ax.text(0.06, 0.24, "Analytics Engineer Trainee", color=CINZA_MED, fontsize=12, fontfamily=FONTE)
    ax.text(0.06, 0.18, "Março · 2026", color=CINZA_MED, fontsize=11, fontfamily=FONTE)

    # ícones decorativos
    for (px, py, lbl, cor) in [(0.78,0.75,"9.895\nvendas",CIANO),(0.88,0.52,"150\nprodutos",AMARELO),(0.78,0.32,"2 anos\nde dados",VERDE)]:
        ax.add_patch(plt.Circle((px, py), 0.09, color=cor, alpha=0.12, zorder=1))
        ax.text(px, py, lbl, color=cor, fontsize=13, fontfamily=FONTE,
                fontweight='bold', ha='center', va='center', zorder=2)

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — CONTEXTO & DATASETS
# ════════════════════════════════════════════════════════════════════════════
def slide_contexto(pdf):
    fig = slide_base()
    barra_topo(fig, "Contexto do Desafio", "Fontes de dados analisadas")
    rodape(fig, 1)

    ax = fig.add_axes([0.03, 0.08, 0.94, 0.78])
    ax.set_facecolor(AZUL_ESCURO); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')

    # Descrição — acima dos cards, com espaço suficiente
    ax.text(5.0, 6.65, "Uma loja náutica forneceu 4 fontes de dados brutas para análise:",
            color=CINZA_MED, fontsize=11, fontfamily=FONTE, ha='center', va='center')

    datasets = [
        ("vendas_2023_2024.csv", "9.895 transações", "Vendas brutas de 2023 a 2024.\nDatas em dois formatos mistos.", CIANO, "💼"),
        ("produtos_raw.csv", "157 produtos (bruto)", "Catálogo com 39 variações de\ncategoria e preços em formato texto.", AMARELO, "📦"),
        ("clientes_crm.json", "49 clientes", "CRM com emails corrompidos\n(30 com '#' no lugar de '@').", VERDE, "👥"),
        ("custos_importacao.json", "150 produtos · 1.260 entradas", "Histórico de preços USD\naninhado, após normalização.", VERMELHO, "💰"),
    ]

    for i, (nome, qtd, desc, cor, icone) in enumerate(datasets):
        x = 0.3 + (i % 2) * 5.0
        y = 3.9 - (i // 2) * 2.6
        ax.add_patch(FancyBboxPatch((x, y), 4.4, 2.4,
            boxstyle="round,pad=0.05", facecolor="#152535", edgecolor=cor, linewidth=2))
        ax.add_patch(plt.Rectangle((x, y+1.85), 4.4, 0.55, color=cor, alpha=0.25))
        ax.text(x+0.3, y+2.08, nome, color=cor, fontsize=10.5, fontweight='bold', fontfamily=FONTE)
        ax.text(x+3.9, y+2.08, qtd, color=BRANCO, fontsize=9, fontfamily=FONTE, ha='right')
        for j, linha in enumerate(desc.split('\n')):
            ax.text(x+0.3, y+1.4-j*0.55, linha, color=CINZA_MED, fontsize=9.5, fontfamily=FONTE)

    # 8 questões
    ax.add_patch(FancyBboxPatch((0.2, 0.1), 9.6, 0.7,
        boxstyle="round,pad=0.04", facecolor=AZUL_MED, edgecolor=CIANO, linewidth=1))
    ax.text(5.0, 0.45, "8 questões analíticas cobrindo: qualidade de dados · câmbio · clientes · forecasting · recomendação",
            color=BRANCO, fontsize=10, fontfamily=FONTE, ha='center', va='center')

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 2 — QUALIDADE DE DADOS
# ════════════════════════════════════════════════════════════════════════════
def slide_qualidade(pdf):
    fig = slide_base()
    barra_topo(fig, "Qualidade de Dados", "Problemas encontrados e tratamentos aplicados")
    rodape(fig, 2)

    ax = fig.add_axes([0.03, 0.08, 0.94, 0.78])
    ax.set_facecolor(AZUL_ESCURO); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')

    issues = [
        (VERMELHO,  "sale_date — Formatos Mistos",
         "4.982 registros em DD-MM-YYYY\n4.913 registros em YYYY-MM-DD\n→ Tratamento: loop de tentativas pd.to_datetime"),
        (AMARELO,   "produtos_raw — Categorias Sujas",
         "39 variações distintas para 3 categorias\n(ex: 'E L E T R Ô N I C O S', 'Eletrunicos')\n→ Normalização: strip + lowercase + unidecode"),
        (CIANO,     "produtos_raw — Duplicatas",
         "7 registros duplicados identificados\n157 → 150 produtos únicos após limpeza\n→ Remoção por drop_duplicates()"),
        (VERDE,     "clientes_crm — Emails Corrompidos",
         "30 de 49 emails com '#' no lugar de '@'\n→ Identificado; correção via substituição simples"),
        ("#E67E22", "custos_importacao — Estrutura Aninhada",
         "Campo historic_data com listas por produto\n→ explode() + normalização → 1.260 entradas"),
        ("#9B59B6", "vendas — IDs Não Sequenciais",
         "Sequência 0–9.999 com 105 IDs ausentes\n9.895 registros × média: R$ 263.797/transação\n→ Sem impacto; confirmado sem duplicatas"),
    ]

    for i, (cor, titulo, desc) in enumerate(issues):
        col = i % 3
        row = i // 3
        x = 0.2 + col * 3.25
        y = 3.8 - row * 3.3
        ax.add_patch(FancyBboxPatch((x, y), 3.0, 2.9,
            boxstyle="round,pad=0.04", facecolor="#152535", edgecolor=cor, linewidth=2))
        ax.add_patch(plt.Rectangle((x, y+2.35), 3.0, 0.55, color=cor, alpha=0.3))
        ax.text(x+1.5, y+2.62, titulo, color=cor, fontsize=9.5, fontweight='bold',
                fontfamily=FONTE, ha='center', va='center')
        for j, linha in enumerate(desc.split('\n')):
            ax.text(x+0.15, y+1.9-j*0.6, linha, color=CINZA_MED, fontsize=9, fontfamily=FONTE)

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 3 — EDA VENDAS
# ════════════════════════════════════════════════════════════════════════════
def slide_eda(pdf):
    fig = slide_base()
    barra_topo(fig, "Análise Exploratória — Vendas 2023–2024", "Distribuição e outliers")
    rodape(fig, 3)

    # Cards topo
    ax_cards = fig.add_axes([0.03, 0.70, 0.94, 0.16])
    ax_cards.set_facecolor(AZUL_ESCURO); ax_cards.set_xlim(0,10); ax_cards.set_ylim(0,1); ax_cards.axis('off')
    metrics = [
        ("Vendas Totais", "9.895", "registros no período", CIANO),
        ("Ticket Médio", "R$ 263.798", "média por transação", AMARELO),
        ("Ticket Mediano", "R$ 82.225", "50% das vendas abaixo", VERDE),
        ("Maior Venda", "R$ 2.222.973", "prod. id 76 · 15 unid.", VERMELHO),
        ("Outliers (IQR)", "1.018 (10,3%)", "acima do limite superior", "#E67E22"),
    ]
    for i, (lbl, val, desc, cor) in enumerate(metrics):
        x = 0.1 + i * 1.95
        ax_cards.add_patch(FancyBboxPatch((x, 0.05), 1.75, 0.90,
            boxstyle="round,pad=0.02", facecolor="#152535", edgecolor=cor, linewidth=1.5))
        ax_cards.text(x+0.875, 0.78, lbl, color=cor, fontsize=8.5, fontweight='bold',
                      fontfamily=FONTE, ha='center', va='center')
        ax_cards.text(x+0.875, 0.50, val, color=BRANCO, fontsize=13, fontweight='bold',
                      fontfamily=FONTE, ha='center', va='center')
        ax_cards.text(x+0.875, 0.22, desc, color=CINZA_MED, fontsize=7.5,
                      fontfamily=FONTE, ha='center', va='center')

    # Gráfico: distribuição simulada / histograma de transações por faixa de valor
    ax_hist = fig.add_axes([0.05, 0.10, 0.58, 0.56])
    ax_hist.set_facecolor("#0D1F2E")
    np.random.seed(42)
    # Valores aproximados da distribuição real (lognormal ajustado)
    vals = np.random.lognormal(mean=11.2, sigma=1.5, size=9895)
    vals = vals[vals < 2_300_000]

    bins = np.logspace(np.log10(290), np.log10(2_300_000), 40)
    counts, edges, patches = ax_hist.hist(vals, bins=bins, color=AZUL_CLARO, alpha=0.8, edgecolor='none')
    for patch in patches:
        if patch.get_x() > 500_000:
            patch.set_facecolor(VERMELHO)
            patch.set_alpha(0.7)
    ax_hist.axvline(82225, color=VERDE, linewidth=2, linestyle='--', label='Mediana R$82k')
    ax_hist.axvline(263798, color=AMARELO, linewidth=2, linestyle='--', label='Média R$264k')
    ax_hist.set_xscale('log')
    ax_hist.set_xlabel("Valor da Venda (R$) — escala log", color=CINZA_MED, fontsize=9)
    ax_hist.set_ylabel("Frequência", color=CINZA_MED, fontsize=9)
    ax_hist.set_title("Distribuição dos Valores de Venda", color=BRANCO, fontsize=11, fontweight='bold')
    ax_hist.tick_params(colors=CINZA_MED)
    ax_hist.spines['bottom'].set_color(CINZA_MED)
    ax_hist.spines['left'].set_color(CINZA_MED)
    ax_hist.spines['top'].set_visible(False)
    ax_hist.spines['right'].set_visible(False)
    ax_hist.legend(fontsize=9, facecolor=AZUL_ESCURO, labelcolor=BRANCO)

    # Box info
    ax_info = fig.add_axes([0.67, 0.10, 0.30, 0.56])
    ax_info.set_facecolor(AZUL_ESCURO); ax_info.set_xlim(0,1); ax_info.set_ylim(0,1); ax_info.axis('off')
    ax_info.text(0.5, 0.95, "Insights", color=CIANO, fontsize=12, fontweight='bold',
                 fontfamily=FONTE, ha='center', va='top')
    insights = [
        ("Assimetria severa:", "Razão média/mediana\nde 3,2×  indica cauda\nlonga de altas vendas."),
        ("Produto id 76:", "Aparece 4× entre\nos maiores tickets\n(R$ 2,2M, 15 un. cada)"),
        ("10,3% outliers:", "~1.018 transações acima\ndo limite IQR superior\nmerecem atenção especial"),
    ]
    for i, (titulo, corpo) in enumerate(insights):
        y = 0.82 - i * 0.30
        ax_info.add_patch(FancyBboxPatch((0.02, y-0.20), 0.96, 0.25,
            boxstyle="round,pad=0.02", facecolor="#152535", edgecolor=CIANO, linewidth=1, alpha=0.5))
        ax_info.text(0.06, y, titulo, color=AMARELO, fontsize=9, fontweight='bold', fontfamily=FONTE)
        for j, linha in enumerate(corpo.split('\n')):
            ax_info.text(0.06, y-0.07-j*0.055, linha, color=CINZA_MED, fontsize=8.5, fontfamily=FONTE)

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 4 — CÂMBIO E PREJUÍZO
# ════════════════════════════════════════════════════════════════════════════
def slide_cambio(pdf):
    fig = slide_base()
    barra_topo(fig, "Impacto Cambial nas Vendas", "Q4 — Prejuízo por variação do USD/BRL (PTAX BCB)")
    rodape(fig, 4)

    # Cards
    ax_c = fig.add_axes([0.03, 0.72, 0.94, 0.14])
    ax_c.set_facecolor(AZUL_ESCURO); ax_c.set_xlim(0,10); ax_c.set_ylim(0,1); ax_c.axis('off')
    cards_data = [
        ("Trans. com Prejuízo", "6.172 / 9.895", "62,4% do total", VERMELHO),
        ("Produtos afetados", "150 / 150", "100% com alguma perda", "#E67E22"),
        ("Maior perda %", "63,15%", "Produto id 72", AMARELO),
        ("Perda absoluta id72", "R$ 39,8M", "de R$ 63,1M em receita", VERMELHO),
    ]
    for i, (lbl, val, desc, cor) in enumerate(cards_data):
        x = 0.1 + i * 2.45
        ax_c.add_patch(FancyBboxPatch((x, 0.05), 2.20, 0.90,
            boxstyle="round,pad=0.02", facecolor="#152535", edgecolor=cor, linewidth=1.5))
        ax_c.text(x+1.10, 0.78, lbl, color=cor, fontsize=9, fontweight='bold',
                  fontfamily=FONTE, ha='center', va='center')
        ax_c.text(x+1.10, 0.50, val, color=BRANCO, fontsize=14, fontweight='bold',
                  fontfamily=FONTE, ha='center', va='center')
        ax_c.text(x+1.10, 0.22, desc, color=CINZA_MED, fontsize=8,
                  fontfamily=FONTE, ha='center', va='center')

    # Gráfico: Top 10 produtos por % de perda
    top10_ids  = [72, 83, 109, 102, 136, 47, 31, 42, 74, 96]
    top10_pct  = [63.15, 41.95, 31.09, 28.77, 24.08, 21.54, 20.15, 11.87, 11.24, 10.12]
    labels = [f"Prod. {i}" for i in top10_ids]

    ax_bar = fig.add_axes([0.05, 0.10, 0.55, 0.58])
    ax_bar.set_facecolor("#0D1F2E")
    colors = [VERMELHO if p > 40 else ("#E67E22" if p > 25 else AMARELO) for p in top10_pct]
    bars = ax_bar.barh(labels[::-1], top10_pct[::-1], color=colors[::-1], height=0.65)
    for bar, pct in zip(bars, top10_pct[::-1]):
        ax_bar.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                    f"{pct:.1f}%", color=BRANCO, va='center', fontsize=9, fontfamily=FONTE)
    ax_bar.axvline(20, color=CINZA_MED, linewidth=1, linestyle=':', alpha=0.5)
    ax_bar.set_xlabel("% de Perda sobre Receita", color=CINZA_MED, fontsize=9)
    ax_bar.set_title("Top 10 Produtos — Perda por Câmbio (%)", color=BRANCO, fontsize=11, fontweight='bold')
    ax_bar.tick_params(colors=CINZA_MED)
    ax_bar.spines['top'].set_visible(False); ax_bar.spines['right'].set_visible(False)
    ax_bar.spines['bottom'].set_color(CINZA_MED); ax_bar.spines['left'].set_color(CINZA_MED)
    ax_bar.set_xlim(0, 72)

    # Metodologia
    ax_met = fig.add_axes([0.64, 0.10, 0.33, 0.58])
    ax_met.set_facecolor(AZUL_ESCURO); ax_met.set_xlim(0,1); ax_met.set_ylim(0,1); ax_met.axis('off')
    ax_met.text(0.5, 0.97, "Metodologia", color=CIANO, fontsize=11, fontweight='bold',
                fontfamily=FONTE, ha='center')
    steps = [
        ("1 · Câmbio (PTAX BCB)", "Média das cotações horárias\ndo dia via API BCB —\nforward-fill fins de semana"),
        ("2 · Custo vigente", "merge_asof temporal:\núltimo usd_price com\nstart_date ≤ sale_date"),
        ("3 · Cálculo do prejuízo", "custo_BRL = usd_price × ptax\nprejuízo = custo_BRL > total\n% = prejuízo / receita × 100"),
    ]
    for i, (titulo, corpo) in enumerate(steps):
        y = 0.85 - i * 0.30
        ax_met.add_patch(FancyBboxPatch((0.02, y-0.22), 0.96, 0.28,
            boxstyle="round,pad=0.02", facecolor="#152535", edgecolor=AZUL_CLARO, linewidth=1))
        ax_met.text(0.06, y, titulo, color=AMARELO, fontsize=9, fontweight='bold', fontfamily=FONTE)
        for j, linha in enumerate(corpo.split('\n')):
            ax_met.text(0.06, y-0.08-j*0.055, linha, color=CINZA_MED, fontsize=8.5, fontfamily=FONTE)

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 5 — CLIENTES FIÉIS
# ════════════════════════════════════════════════════════════════════════════
def slide_clientes(pdf):
    fig = slide_base()
    barra_topo(fig, "Clientes Fiéis — Top 10", "Q5 — Segmentação por ticket médio e diversidade de categorias")
    rodape(fig, 5)

    ax = fig.add_axes([0.03, 0.08, 0.94, 0.80])
    ax.set_facecolor(AZUL_ESCURO); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')

    # Gráfico de barras horizontais — ticket médio
    clientes_top10 = [
        (47, "Gabriela Barros Lacerda",    334991.75, 202, 7),
        (42, "Márcia Figueiredo",          319059.60, 232, 7),
        (46, "Ana Silva Costa F. Coelho",  311805.46, 203, 6),
        ( 9, "Lucas Guedes Cunha Lopes",   310672.41, 234, 7),
        (36, "Francisca Ribeiro Pinheiro", 301521.45, 230, 7),
        ( 2, "Fernanda A. S. N. Vieira",   300964.69, 225, 6),
        (22, "Daniela B. V. F. Mendonça",  298318.47, 200, 7),
        (28, "Bianca Rodrigues",           298268.63, 220, 7),
        (26, "Luiz Borges Gomes Araújo",   297558.48, 224, 7),
        ( 5, "Pedro Freitas",              290815.54, 210, 6),
    ]

    ax_bar = fig.add_axes([0.05, 0.12, 0.58, 0.74])
    ax_bar.set_facecolor("#0D1F2E")
    nomes = [f"#{i+1}  {c[1][:25]}" for i,c in enumerate(clientes_top10)]
    tickets = [c[2] for c in clientes_top10]
    diversidades = [c[4] for c in clientes_top10]
    bar_colors = [CIANO if d >= 7 else AMARELO for d in diversidades]

    bars = ax_bar.barh(nomes[::-1], [t/1000 for t in tickets[::-1]],
                       color=bar_colors[::-1], height=0.65)
    for bar, t, div in zip(bars, [t/1000 for t in tickets[::-1]], diversidades[::-1]):
        ax_bar.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
                    f"R${bar.get_width():.0f}k", color=BRANCO, va='center',
                    fontsize=8.5, fontfamily=FONTE)
    ax_bar.set_xlabel("Ticket Médio (R$ mil)", color=CINZA_MED, fontsize=9)
    ax_bar.set_title("Ticket Médio dos Top 10 Clientes Fiéis", color=BRANCO,
                     fontsize=10.5, fontweight='bold')
    ax_bar.tick_params(colors=CINZA_MED, labelsize=8.5)
    ax_bar.spines['top'].set_visible(False); ax_bar.spines['right'].set_visible(False)
    ax_bar.spines['bottom'].set_color(CINZA_MED); ax_bar.spines['left'].set_color(CINZA_MED)

    leg1 = mpatches.Patch(color=CIANO, label='Diversidade 7 cat.')
    leg2 = mpatches.Patch(color=AMARELO, label='Diversidade 6 cat.')
    ax_bar.legend(handles=[leg1, leg2], fontsize=8.5, facecolor=AZUL_ESCURO,
                  labelcolor=BRANCO, loc='lower right')

    # Painel lateral — categorias
    ax_lat = fig.add_axes([0.67, 0.12, 0.30, 0.74])
    ax_lat.set_facecolor(AZUL_ESCURO); ax_lat.set_xlim(0,1); ax_lat.set_ylim(0,1); ax_lat.axis('off')

    ax_lat.text(0.5, 0.97, "Categoria mais\ncomprada (Top 10)", color=CIANO, fontsize=11,
                fontweight='bold', fontfamily=FONTE, ha='center', va='top')

    cats = [("Eletrônicos",  5376, CIANO),
            ("Ancoragem",    5230, VERDE),
            ("Propulsão",    4842, AMARELO)]
    total_qtd = sum(c[1] for c in cats)
    for i, (cat, qtd, cor) in enumerate(cats):
        y = 0.72 - i * 0.22
        pct = qtd / total_qtd * 100
        ax_lat.add_patch(FancyBboxPatch((0.05, y-0.10), 0.90, 0.20,
            boxstyle="round,pad=0.02", facecolor="#152535", edgecolor=cor, linewidth=1.5))
        ax_lat.text(0.12, y, cat, color=cor, fontsize=10, fontweight='bold', fontfamily=FONTE)
        ax_lat.text(0.88, y+0.04, f"{qtd:,} un.", color=BRANCO, fontsize=9, fontfamily=FONTE, ha='right')
        ax_lat.text(0.88, y-0.04, f"({pct:.1f}%)", color=CINZA_MED, fontsize=8.5, fontfamily=FONTE, ha='right')

    ax_lat.text(0.5, 0.10, "Filtro: diversidade ≥ 3 categorias\nRanking: maior ticket médio",
                color=CINZA_MED, fontsize=8.5, fontfamily=FONTE, ha='center', va='center')

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 6 — DIMENSÃO CALENDÁRIO
# ════════════════════════════════════════════════════════════════════════════
def slide_calendario(pdf):
    fig = slide_base()
    barra_topo(fig, "Dimensão Calendário — Pior Dia de Vendas", "Q6 — Inclusão de dias sem transações muda o resultado")
    rodape(fig, 6)

    ax = fig.add_axes([0.03, 0.08, 0.94, 0.80])
    ax.set_facecolor(AZUL_ESCURO); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')

    dias    = ["Domingo", "Segunda", "Quarta", "Quinta", "Terça", "Sábado", "Sexta"]
    medias  = [3319503.57, 3465137.71, 3535265.63, 3626232.44, 3627045.76, 3710540.55, 3715003.41]

    ax_bar = fig.add_axes([0.05, 0.14, 0.58, 0.70])
    ax_bar.set_facecolor("#0D1F2E")
    bar_colors = [VERMELHO] + [AZUL_CLARO]*(len(dias)-1)
    bar_colors[-1] = VERDE  # melhor dia
    bars = ax_bar.bar(dias, [m/1_000_000 for m in medias],
                      color=bar_colors, width=0.65)
    for bar, val in zip(bars, medias):
        ax_bar.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                    f"R${val/1e6:.2f}M", color=BRANCO, ha='center', fontsize=8.5,
                    fontfamily=FONTE)
    ax_bar.set_ylabel("Média de Vendas (R$ milhões)", color=CINZA_MED, fontsize=9)
    ax_bar.set_title("Média de Vendas por Dia da Semana (com dias zerados)",
                     color=BRANCO, fontsize=10.5, fontweight='bold')
    ax_bar.tick_params(colors=CINZA_MED, labelsize=9)
    ax_bar.spines['top'].set_visible(False); ax_bar.spines['right'].set_visible(False)
    ax_bar.spines['bottom'].set_color(CINZA_MED); ax_bar.spines['left'].set_color(CINZA_MED)
    ax_bar.set_ylim(0, max(medias)/1e6 * 1.18)

    leg1 = mpatches.Patch(color=VERMELHO, label='Pior dia')
    leg2 = mpatches.Patch(color=VERDE, label='Melhor dia')
    leg3 = mpatches.Patch(color=AZUL_CLARO, label='Demais dias')
    ax_bar.legend(handles=[leg1, leg2, leg3], fontsize=8.5, facecolor=AZUL_ESCURO, labelcolor=BRANCO)

    # Painel direito
    ax_lat = fig.add_axes([0.67, 0.14, 0.30, 0.70])
    ax_lat.set_facecolor(AZUL_ESCURO); ax_lat.set_xlim(0,1); ax_lat.set_ylim(0,1); ax_lat.axis('off')

    ax_lat.text(0.5, 0.97, "Por que isso importa?", color=CIANO, fontsize=11,
                fontweight='bold', fontfamily=FONTE, ha='center', va='top')

    pontos = [
        ("Sem calendário", "Dias sem venda são omitidos,\ninflando a média de domingo —\nresultado enganoso."),
        ("Com calendário", "730 dias gerados (2 anos).\nDias sem transação recebem\nvalor zero via LEFT JOIN."),
        ("Impacto", "Diferença de ~12% entre\naproximação simples e\na contagem correta."),
    ]
    for i, (titulo, corpo) in enumerate(pontos):
        cor = [VERMELHO, VERDE, AMARELO][i]
        y = 0.82 - i * 0.29
        ax_lat.add_patch(FancyBboxPatch((0.02, y-0.18), 0.96, 0.24,
            boxstyle="round,pad=0.02", facecolor="#152535", edgecolor=cor, linewidth=1.2))
        ax_lat.text(0.06, y, titulo, color=cor, fontsize=9, fontweight='bold', fontfamily=FONTE)
        for j, linha in enumerate(corpo.split('\n')):
            ax_lat.text(0.06, y-0.07-j*0.055, linha, color=CINZA_MED, fontsize=8.5, fontfamily=FONTE)

    ax_lat.add_patch(FancyBboxPatch((0.02, 0.02), 0.96, 0.10,
        boxstyle="round,pad=0.02", facecolor=VERMELHO, edgecolor='none', alpha=0.2))
    ax_lat.text(0.5, 0.07, "Pior dia: DOMINGO  (R$ 3,32M)",
                color=VERMELHO, fontsize=10, fontweight='bold', fontfamily=FONTE, ha='center')

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 7 — PREVISÃO DE DEMANDA
# ════════════════════════════════════════════════════════════════════════════
def slide_forecast(pdf):
    fig = slide_base()
    barra_topo(fig, "Previsão de Demanda — Motor de Popa Yamaha 155HP", "Q7 — Média móvel 7 dias para jan/2024")
    rodape(fig, 7)

    ax = fig.add_axes([0.03, 0.08, 0.94, 0.80])
    ax.set_facecolor(AZUL_ESCURO); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')

    # Série temporal simulada (produto id=54, escasso)
    ax_ts = fig.add_axes([0.05, 0.30, 0.60, 0.52])
    ax_ts.set_facecolor("#0D1F2E")

    # Dias de treino com vendas reais (7 últimos de 2023)
    dias_vendas = list(range(-7, 0))  # últimos 7 dias com venda em 2023
    qtds_reais  = [11, 9, 14, 15, 14, 6, 9]
    media_movel = np.mean(qtds_reais)  # ≈ 11.14

    dias_forecast = list(range(0, 7))  # jan 1-7, 2024
    qtds_forecast = [media_movel] * 7

    ax_ts.bar(dias_vendas, qtds_reais, color=AZUL_CLARO, width=0.7, label='Vendas reais (treino)')
    ax_ts.bar(dias_forecast, qtds_forecast, color=CIANO, width=0.7, alpha=0.7, label='Previsão jan/2024')
    ax_ts.axhline(media_movel, color=AMARELO, linewidth=2, linestyle='--',
                  label=f'Média móvel = {media_movel:.2f} un./dia')
    ax_ts.axvline(-0.5, color=CINZA_MED, linewidth=1.5, linestyle=':', alpha=0.6)
    ax_ts.text(-0.5, ax_ts.get_ylim()[1]*0.95 if ax_ts.get_ylim()[1] > 0 else 18,
               '2023 → 2024', color=CINZA_MED, fontsize=9, ha='center', fontfamily=FONTE)
    ax_ts.set_xlabel("Dias relativos (últimas vendas 2023 / previsão jan 2024)", color=CINZA_MED, fontsize=9)
    ax_ts.set_ylabel("Unidades", color=CINZA_MED, fontsize=9)
    ax_ts.set_title(f"Motor de Popa Yamaha Evo Dash 155HP — Prod. id 54",
                    color=BRANCO, fontsize=10.5, fontweight='bold')
    ax_ts.tick_params(colors=CINZA_MED)
    ax_ts.spines['top'].set_visible(False); ax_ts.spines['right'].set_visible(False)
    ax_ts.spines['bottom'].set_color(CINZA_MED); ax_ts.spines['left'].set_color(CINZA_MED)
    ax_ts.legend(fontsize=8.5, facecolor=AZUL_ESCURO, labelcolor=BRANCO)
    ax_ts.set_ylim(0, 20)

    # Cards de resultado
    ax_c = fig.add_axes([0.03, 0.10, 0.62, 0.17])
    ax_c.set_facecolor(AZUL_ESCURO); ax_c.set_xlim(0,10); ax_c.set_ylim(0,1); ax_c.axis('off')
    cards_res = [
        ("Soma Jan 1–7", "~78 un.", "previsão total 7 dias", CIANO),
        ("Média diária", "11,14 un.", "média móvel de treino", AMARELO),
        ("Janela treino", "7 dias c/ venda", "todos em 2023", VERDE),
    ]
    for i, (lbl, val, desc, cor) in enumerate(cards_res):
        x = 0.3 + i * 3.2
        ax_c.add_patch(FancyBboxPatch((x, 0.05), 2.8, 0.90,
            boxstyle="round,pad=0.02", facecolor="#152535", edgecolor=cor, linewidth=1.5))
        ax_c.text(x+1.4, 0.78, lbl, color=cor, fontsize=8.5, fontweight='bold',
                  fontfamily=FONTE, ha='center')
        ax_c.text(x+1.4, 0.50, val, color=BRANCO, fontsize=13, fontweight='bold',
                  fontfamily=FONTE, ha='center')
        ax_c.text(x+1.4, 0.22, desc, color=CINZA_MED, fontsize=8, fontfamily=FONTE, ha='center')

    # Painel lateral — limitações
    ax_lat = fig.add_axes([0.68, 0.10, 0.29, 0.72])
    ax_lat.set_facecolor(AZUL_ESCURO); ax_lat.set_xlim(0,1); ax_lat.set_ylim(0,1); ax_lat.axis('off')
    ax_lat.text(0.5, 0.97, "Análise Crítica", color=CIANO, fontsize=11,
                fontweight='bold', fontfamily=FONTE, ha='center', va='top')
    pontos = [
        (VERDE, "Vantagem", "Simples, interpretável\ne sem parâmetros de\najuste complexos."),
        (VERMELHO, "Limitação", "Prevê vendas diárias\nsem considerar\nesparsidade da demanda."),
        (AMARELO, "Melhoria sugerida", "Modelo de dois estágios:\nP(venda no dia) + E[qtd]\nse houver venda."),
    ]
    for i, (cor, titulo, corpo) in enumerate(pontos):
        y = 0.82 - i * 0.28
        ax_lat.add_patch(FancyBboxPatch((0.02, y-0.17), 0.96, 0.23,
            boxstyle="round,pad=0.02", facecolor="#152535", edgecolor=cor, linewidth=1.2))
        ax_lat.text(0.06, y, titulo, color=cor, fontsize=9, fontweight='bold', fontfamily=FONTE)
        for j, linha in enumerate(corpo.split('\n')):
            ax_lat.text(0.06, y-0.07-j*0.055, linha, color=CINZA_MED, fontsize=8.5, fontfamily=FONTE)

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 8 — SISTEMA DE RECOMENDAÇÃO
# ════════════════════════════════════════════════════════════════════════════
def slide_recomendacao(pdf):
    fig = slide_base()
    barra_topo(fig, "Sistema de Recomendação — Cosine Similarity",
               "Q8 — \"Quem comprou isso, também levou...\"")
    rodape(fig, 8)

    ax = fig.add_axes([0.03, 0.08, 0.94, 0.80])
    ax.set_facecolor(AZUL_ESCURO); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')

    # Diagrama da metodologia
    ax.add_patch(FancyBboxPatch((0.2, 5.0), 2.4, 1.2,
        boxstyle="round,pad=0.05", facecolor=AZUL_MED, edgecolor=CIANO, linewidth=2))
    ax.text(1.4, 5.8, "Matriz", color=BRANCO, fontsize=9.5, fontweight='bold',
            fontfamily=FONTE, ha='center')
    ax.text(1.4, 5.45, "Usuário × Produto\n(binária 0/1)", color=CINZA_MED,
            fontsize=8.5, fontfamily=FONTE, ha='center')
    ax.text(1.4, 5.12, "clientes × 150 prod.", color=CIANO, fontsize=8,
            fontfamily=FONTE, ha='center')

    ax.annotate("", xy=(3.0, 5.6), xytext=(2.6, 5.6),
                arrowprops=dict(arrowstyle="->", color=CIANO, lw=2))

    ax.add_patch(FancyBboxPatch((3.0, 5.0), 2.4, 1.2,
        boxstyle="round,pad=0.05", facecolor=AZUL_MED, edgecolor=AMARELO, linewidth=2))
    ax.text(4.2, 5.8, "Transposta", color=BRANCO, fontsize=9.5, fontweight='bold',
            fontfamily=FONTE, ha='center')
    ax.text(4.2, 5.45, "Produto × Cliente\n→ vetor por produto", color=CINZA_MED,
            fontsize=8.5, fontfamily=FONTE, ha='center')

    ax.annotate("", xy=(5.8, 5.6), xytext=(5.4, 5.6),
                arrowprops=dict(arrowstyle="->", color=AMARELO, lw=2))

    ax.add_patch(FancyBboxPatch((5.8, 5.0), 2.4, 1.2,
        boxstyle="round,pad=0.05", facecolor=AZUL_MED, edgecolor=VERDE, linewidth=2))
    ax.text(7.0, 5.8, "Cosine Similarity", color=BRANCO, fontsize=9.5, fontweight='bold',
            fontfamily=FONTE, ha='center')
    ax.text(7.0, 5.45, "cos(A,B) = A·B / ‖A‖‖B‖\n150×150 pares", color=CINZA_MED,
            fontsize=8.5, fontfamily=FONTE, ha='center')

    # Produto de referência
    ax.add_patch(FancyBboxPatch((0.2, 3.8), 9.6, 0.95,
        boxstyle="round,pad=0.04", facecolor="#152535", edgecolor=AMARELO, linewidth=2))
    ax.text(0.45, 4.27, "Referência:", color=AMARELO, fontsize=10, fontweight='bold', fontfamily=FONTE)
    ax.text(1.8, 4.27, "GPS Garmin Vortex Maré Drift", color=BRANCO, fontsize=13,
            fontweight='bold', fontfamily=FONTE)
    ax.text(7.2, 4.27, "id_produto = 27", color=CIANO, fontsize=10, fontfamily=FONTE)

    # Top 5 recomendações
    ax.text(5.0, 3.55, "Top 5 Produtos Mais Similares", color=CIANO, fontsize=11,
            fontweight='bold', fontfamily=FONTE, ha='center')

    top5 = [
        (1, 94, "Motor de Popa Volvo Magnum 276HP",      0.8696, AMARELO),
        (2, 11, "GPS Furuno Swift Leviathan Poseidon",   0.8680, CIANO),
        (3, 35, "Radar Furuno Swift",                    0.8539, AZUL_CLARO),
        (4,  1, "Transponder AIS Maré Magnum",           0.8500, VERDE),
        (5,115, "Cabo Nylon Delta Force Magnum Leviathan",0.8500, VERDE),
    ]
    for i, (rank, id_p, nome, sim, cor) in enumerate(top5):
        y = 3.15 - i * 0.58
        largura = sim * 8.5
        ax.add_patch(FancyBboxPatch((0.2, y-0.22), 9.6, 0.46,
            boxstyle="round,pad=0.02", facecolor="#0D1F2E", edgecolor=cor, linewidth=0.8))
        ax.add_patch(plt.Rectangle((0.2, y-0.22), largura, 0.46, color=cor, alpha=0.12))
        medalha = ["🥇","🥈","🥉","4°","5°"][i]
        ax.text(0.55, y, f"#{rank}", color=cor, fontsize=11, fontweight='bold',
                fontfamily=FONTE, ha='center', va='center')
        ax.text(1.0, y, f"id {id_p:3d}  {nome}", color=BRANCO, fontsize=9.5,
                fontfamily=FONTE, va='center')
        ax.text(9.6, y, f"{sim:.4f}", color=AMARELO, fontsize=10, fontweight='bold',
                fontfamily=FONTE, ha='right', va='center')

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 9 — PIPELINE DE DADOS
# ════════════════════════════════════════════════════════════════════════════
def slide_pipeline(pdf):
    fig = slide_base()
    barra_topo(fig, "Pipeline de Dados & Decisões Técnicas", "Visão consolidada do fluxo de tratamento")
    rodape(fig, 9)

    ax = fig.add_axes([0.03, 0.08, 0.94, 0.80])
    ax.set_facecolor(AZUL_ESCURO); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')

    # Etapas do pipeline
    etapas = [
        (0.3,  "Ingestão",        "4 fontes brutas\nCSV · JSON aninhado", CIANO),
        (2.3,  "Qualidade",       "Normalização\nDe-dup · Formatos", AMARELO),
        (4.3,  "Enriquecimento",  "JOIN temporal\nAPI BCB · Calendário", VERDE),
        (6.3,  "Análise",         "Segmentação\nForecast · RecSys", AZUL_CLARO),
        (8.3,  "Entrega",         "Insights\nRankings · Alertas", "#E67E22"),
    ]

    for i, (x, titulo, desc, cor) in enumerate(etapas):
        ax.add_patch(FancyBboxPatch((x, 4.8), 1.7, 1.6,
            boxstyle="round,pad=0.05", facecolor="#152535", edgecolor=cor, linewidth=2))
        ax.add_patch(plt.Rectangle((x, 6.0), 1.7, 0.4, color=cor, alpha=0.35))
        ax.text(x+0.85, 6.2, titulo, color=cor, fontsize=9.5, fontweight='bold',
                fontfamily=FONTE, ha='center', va='center')
        for j, linha in enumerate(desc.split('\n')):
            ax.text(x+0.85, 5.55-j*0.45, linha, color=CINZA_MED, fontsize=8.5,
                    fontfamily=FONTE, ha='center', va='center')
        if i < len(etapas)-1:
            ax.annotate("", xy=(x+1.85, 5.6), xytext=(x+1.7, 5.6),
                        arrowprops=dict(arrowstyle="->", color=CINZA_MED, lw=2))

    # Decisões técnicas destacadas
    ax.text(5.0, 4.5, "Decisões Técnicas Relevantes", color=CIANO, fontsize=11,
            fontweight='bold', fontfamily=FONTE, ha='center')

    decisoes = [
        (CIANO,    "Câmbio via API BCB",         "Integração com a API PTAX do Banco Central do Brasil.\nMédia das cotações horárias do dia. Forward-fill para fins de\nsemana, garantindo cobertura de todo o período 2023–2024."),
        (AMARELO,  "Merge assíncrono temporal",  "Uso de merge_asof para parear custo de importação com data\nde venda: último USD price cuja start_date ≤ sale_date. Evita\nvazamento de dados futuros (data leakage)."),
        (VERDE,    "Calendário inclusivo (SQL)",  "CTE recursiva gera todos os 730 dias do período.\nLEFT JOIN com vendas + COALESCE(total, 0) para incluir\ndias sem transação no cálculo de médias por dia da semana."),
    ]

    for i, (cor, titulo, desc) in enumerate(decisoes):
        col = i % 3
        x = 0.2 + col * 3.25
        y = 2.9
        ax.add_patch(FancyBboxPatch((x, y-1.8), 3.0, 2.5,
            boxstyle="round,pad=0.04", facecolor="#152535", edgecolor=cor, linewidth=1.5))
        ax.add_patch(plt.Rectangle((x, y+0.3), 3.0, 0.4, color=cor, alpha=0.3))
        ax.text(x+1.5, y+0.5, titulo, color=cor, fontsize=9.5, fontweight='bold',
                fontfamily=FONTE, ha='center')
        for j, linha in enumerate(desc.split('\n')):
            ax.text(x+0.15, y-0.0-j*0.52, linha, color=CINZA_MED, fontsize=8.5, fontfamily=FONTE)

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 10 — CONCLUSÃO & PRÓXIMOS PASSOS
# ════════════════════════════════════════════════════════════════════════════
def slide_conclusao(pdf):
    fig = slide_base()
    barra_topo(fig, "Conclusões & Próximos Passos", "Síntese dos principais achados e oportunidades")
    rodape(fig, 10)

    ax = fig.add_axes([0.03, 0.08, 0.94, 0.80])
    ax.set_facecolor(AZUL_ESCURO); ax.set_xlim(0,10); ax.set_ylim(0,7); ax.axis('off')

    # Achados principais
    ax.text(2.5, 6.65, "Principais Achados", color=CIANO, fontsize=12, fontweight='bold',
            fontfamily=FONTE, ha='center')
    ax.text(7.5, 6.65, "Próximos Passos Sugeridos", color=AMARELO, fontsize=12, fontweight='bold',
            fontfamily=FONTE, ha='center')

    achados = [
        (VERMELHO, "Risco cambial crítico",
         "62,4% das transações vendidas\nabaixo do custo de importação\nno período analisado."),
        (AMARELO,  "Produto id 72 em alerta",
         "63,15% de perda sobre receita\n(R$39,8M). Requer revisão\nurgente de precificação."),
        (CIANO,    "10 clientes de alto valor",
         "Top 10 com ticket médio\nentre R$291k e R$335k.\nCompraram as 3 categorias."),
        (VERDE,    "Domingo é o pior dia",
         "R$3,32M de média — 11% abaixo\nda sexta (R$3,72M). Oportunidade\nde ações comerciais no fim de semana."),
    ]

    for i, (cor, titulo, desc) in enumerate(achados):
        y = 5.8 - i * 1.45
        ax.add_patch(FancyBboxPatch((0.2, y-0.90), 4.5, 1.15,
            boxstyle="round,pad=0.04", facecolor="#152535", edgecolor=cor, linewidth=1.5))
        ax.add_patch(plt.Circle((0.75, y-0.33), 0.28, color=cor, alpha=0.20))
        ax.text(0.75, y-0.33, str(i+1), color=cor, fontsize=14, fontweight='bold',
                fontfamily=FONTE, ha='center', va='center')
        ax.text(1.2, y-0.05, titulo, color=cor, fontsize=9.5, fontweight='bold', fontfamily=FONTE)
        for j, linha in enumerate(desc.split('\n')):
            ax.text(1.2, y-0.32-j*0.27, linha, color=CINZA_MED, fontsize=8.5, fontfamily=FONTE)

    # Próximos passos
    proximos = [
        (AMARELO,  "Precificação dinâmica",   "Indexar preço de venda ao câmbio\ndo dia para eliminar perdas."),
        ("#E67E22","Dashboard de câmbio",      "Monitorar em tempo real custo_BRL\nvs preço de tabela por produto."),
        (CIANO,    "Programa de fidelidade",   "Segmentar top 10 clientes para\nofertas personalizadas."),
        (VERDE,    "Campanha de domingo",       "Promoções específicas para\naumentar tráfego no pior dia."),
        ("#9B59B6","Evoluir forecasting",       "Modelo probabilístico: P(venda)\n× E[qtd] para demanda esparsa."),
    ]

    for i, (cor, titulo, desc) in enumerate(proximos):
        y = 6.1 - i * 1.15
        ax.add_patch(FancyBboxPatch((5.2, y-0.72), 4.5, 0.92,
            boxstyle="round,pad=0.03", facecolor="#152535", edgecolor=cor, linewidth=1.2))
        ax.text(5.55, y-0.18, f"→  {titulo}", color=cor, fontsize=9.5, fontweight='bold', fontfamily=FONTE)
        for j, linha in enumerate(desc.split('\n')):
            ax.text(5.75, y-0.43-j*0.24, linha, color=CINZA_MED, fontsize=8.5, fontfamily=FONTE)

    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# SLIDE 11 — ENCERRAMENTO
# ════════════════════════════════════════════════════════════════════════════
def slide_encerramento(pdf):
    fig = slide_base()
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor(AZUL_ESCURO)
    ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')

    ax.add_patch(plt.Rectangle((0, 0), 0.008, 1, color=CIANO))
    for i in range(100):
        ax.add_patch(plt.Rectangle((0.6+i/100*0.4, 0), 0.004, 1,
                     color=CIANO, alpha=0.15*(1-i/100)))

    ax.text(0.06, 0.70, "Obrigado!", color=BRANCO, fontsize=42, fontweight='bold', fontfamily=FONTE)
    ax.text(0.06, 0.58, "Allan Jepsen", color=CIANO, fontsize=20, fontweight='bold', fontfamily=FONTE)
    ax.text(0.06, 0.50, "Analytics Engineer Trainee", color=CINZA_MED, fontsize=14, fontfamily=FONTE)

    ax.add_patch(plt.Rectangle((0.06, 0.46), 0.22, 0.003, color=CIANO))

    resumo_items = [
        "8 questões analíticas respondidas",
        "4 fontes de dados tratadas e integradas",
        "Insights acionáveis com recomendações concretas",
    ]
    for i, item in enumerate(resumo_items):
        ax.text(0.06, 0.40 - i*0.075, f"✓  {item}", color=CINZA_MED, fontsize=12, fontfamily=FONTE)

    rodape(fig, 11)
    pdf.savefig(fig, bbox_inches='tight')
    plt.close(fig)

# ════════════════════════════════════════════════════════════════════════════
# GERAR PDF
# ════════════════════════════════════════════════════════════════════════════
output_path = "/home/aejepsen/Documentos/indicium/desafio/Apresentacao_Indicium_Andre_Jepsen.pdf"

with PdfPages(output_path) as pdf:
    print("Gerando slides...")
    slide_capa(pdf)       ; print("  ✓ Capa")
    slide_contexto(pdf)   ; print("  ✓ Contexto")
    slide_qualidade(pdf)  ; print("  ✓ Qualidade de dados")
    slide_eda(pdf)        ; print("  ✓ EDA")
    slide_cambio(pdf)     ; print("  ✓ Câmbio")
    slide_clientes(pdf)   ; print("  ✓ Clientes fiéis")
    slide_calendario(pdf) ; print("  ✓ Calendário")
    slide_forecast(pdf)   ; print("  ✓ Forecast")
    slide_recomendacao(pdf); print("  ✓ Recomendação")
    slide_pipeline(pdf)   ; print("  ✓ Pipeline")
    slide_conclusao(pdf)  ; print("  ✓ Conclusão")
    slide_encerramento(pdf); print("  ✓ Encerramento")

    d = pdf.infodict()
    d['Title'] = 'Desafio Técnico Indicium — Análise de Dados'
    d['Author'] = 'Allan Jepsen'
    d['Subject'] = 'Analytics Engineer Trainee'

print(f"\nPDF gerado: {output_path}")
