import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch

from model import orcamento_item_model, orcamento_model
from util.number_util import money_format, quantidade_format


def orcamento_save_pdf(id):
    # Cria um documento PDF

    orcamento = orcamento_model.OrcamentoModel().obter_orcamento(id)
    if len(orcamento) == 0:
        return False
    orcamento = orcamento[0]
    itens = orcamento_item_model.OrcamentoItemModel().obter_itens_orcamento(
        orcamento[0]
    )

    pdf = SimpleDocTemplate("report.pdf", pagesize=A4, topMargin=10, bottomMargin=5)

    # Estilos padrão
    styles = getSampleStyleSheet()
    story = []

    # Adiciona o título do relatório
    title = Paragraph(orcamento[1], styles["Title"])
    story.append(title)
    story.append(Spacer(1, 12))  # Espaçamento
    # Tabela de dados (exemplo)
    data = [
        ["Código", "Produto", "Quantidade", "Preço Unitário", "Total"],
    ]

    quantidade_total = 0
    valor_total = 0
    total = 0

    for item in itens:
        quantidade_total += item[2]
        valor_total += item[3]
        total += item[4]
        data.append(
            [
                item[0],
                item[1],
                quantidade_format(item[2]),
                money_format(item[3]),
                money_format(item[4]),
            ]
        )

    data.append(
        [
            "",
            "",
            quantidade_format(quantidade_total),
            money_format(valor_total),
            money_format(total),
        ]
    )

    # Estilo da Tabela
    table = Table(data, colWidths=[60, 200, 100, 100, 100])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
                ("BACKGROUND", (0, -1), (-1, -1), colors.grey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
                ("TEXTCOLOR", (0, -1), (-1, -1), colors.whitesmoke),
                ("ALIGN", (0, 0), (1, -1), "LEFT"),
                ("ALIGN", (2, 0), (-1, -1), "RIGHT"),
                ("ALIGN", (0, 0), (-1, 0), "LEFT"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                # ("BOTTOMPADDING", (0, 0), (-1, 0), 2),
                # ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),

                ('TOPPADDING', (0, 0), (-1, -1), 2),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
                ('LEFTPADDING', (0, 0), (-1, -1), 2),
                ('RIGHTPADDING', (0, 0), (-1, -1), 2),
            ]
        )
    )

    story.append(table)
    story.append(Spacer(1, 12))  # Espaçamento

    # Gera o PDF
    pdf.build(story)

def imprimir_orcamento(id):
    orcamento_save_pdf(id)
    os.startfile("report.pdf")