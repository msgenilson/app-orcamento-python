import os
import tkinter as tk
from tkinter import ttk
from gui.layout import configure_layout
from gui.notification import show_alert, show_confirm_dialog
from gui.orcamento_item_dialog import OrcamentoItemDialog
from gui.orcamento_print import imprimir_orcamento
from model import orcamento_item_model, orcamento_model
import util.date_util as date_util
from util.number_util import money_format, quantidade_format


class OrcamentoWindow(tk.Toplevel):
    def __init__(self, parent: tk.Tk, orcamento, callback):
        super().__init__(parent)

        configure_layout(self, 700, 700)

        self.protocol("WM_DELETE_WINDOW", self.on_close)

        self.callback = callback
        self.parent = parent
        self.orcamento = orcamento
        self.id = orcamento[0]
        self.itens_list = {}

        self.create_header()
        self.create_totais_frame()
        self.create_body()

        self.wm_transient(parent)
        self.grab_set()
        self.focus_set()
        # self.wm_attributes("-topmost", 1)

    def on_close(self):
        self.callback()
        self.destroy()

    def back_page(self):
        self.destroy()

    def create_search(self):
        self.search_frame = ttk.Frame(self.header_frame)
        self.search_frame.pack(side="top", fill="x")

        btnAdd = ttk.Button(
            self.search_frame, text="Ok", width=5, command=self.exibir_itens
        )
        btnAdd.pack(side="right", pady=5, padx=2)

        self.entry_search = ttk.Entry(self.search_frame, width=20, font=("Arial", 12))
        self.entry_search.pack(side="right", pady=5)
        self.entry_search.bind("<Return>", self.on_enter_search)

    def create_lista(self):
        columns = (
            "Código",
            "Produto",
            "Quantidade",
            "Valor",
            "Total",
        )
        self.tree = ttk.Treeview(self.body_frame, columns=columns, show="headings")

        # Definir os cabeçalhos das colunas
        self.tree.heading("Código", text="Código", anchor="w")
        self.tree.heading("Produto", text="Produto", anchor="w")
        self.tree.heading("Quantidade", text="Quantidade", anchor="w")
        self.tree.heading("Valor", text="Valor", anchor="w")
        self.tree.heading("Total", text="Total", anchor="w")

        # Definir a largura das colunas
        self.tree.column("Código", width=25)
        self.tree.column("Produto", width=300)
        self.tree.column("Quantidade", width=80, anchor=tk.E)
        self.tree.column("Valor", width=80, anchor=tk.E)
        self.tree.column("Total", width=80, anchor=tk.E)
        # Posicionar a tabela
        self.tree.pack(pady=0, padx=10, fill="both", expand=True)

        self.menu_orcamento = tk.Menu(self.parent, tearoff=0)
        self.menu_orcamento.add_command(label="Editar", command=self.editar_item)
        self.menu_orcamento.add_command(
            label="Excluir",
            command=lambda: show_confirm_dialog(
                self, "Deseja excluir o produto?", self.delete_item
            ),
        )
        self.tree.bind("<Button-3>", self.show_context_menu)
        def on_double_click(event):
            self.editar_item()

        self.tree.bind("<Double-1>", on_double_click)

    def on_enter_search(self, event):
        self.exibir_itens()

    def imprimir(self):
        imprimir_orcamento(self.id)

    def adicionar_item(self):
        dialog = OrcamentoItemDialog(self.parent, self.id, self.callback_item)

    def editar_item(self):
        selected_item = self.tree.selection()[0]
        item = self.itens_list[selected_item]
        dialog = OrcamentoItemDialog(self.parent, self.id, self.callback_item)
        dialog.edit(item)

    def callback_item(self):
        self.exibir_itens()

    def show_context_menu(self, event):
        """Mostra o menu de contexto ao clicar com o botão direito"""
        try:
            item = self.tree.identify_row(event.y)
            if item:
                self.tree.selection_set(item)
                self.menu_orcamento.post(event.x_root, event.y_root)
        except Exception as e:
            print(e)

    def delete_item(self):
        """Ação para excluir o item selecionado"""
        try:
            selected_item = self.tree.selection()[0]
            item_id = self.tree.item(selected_item, "values")[0]
            orcamento_item_model.OrcamentoItemModel().deletar_item(item_id)
            orcamento_model.OrcamentoModel().atualiza_totais(self.id)
            self.exibir_itens()
            show_alert(self.parent, "Item excluído!")
        except Exception as e:
            show_alert(self.parent, "Erro ao excluir o item!")

    def exibir_itens(self):
        term = self.entry_search.get()

        if date_util.verificar_formato_data(term):
            term = date_util.converter_data(term)

        self.tree.delete(*self.tree.get_children())
        self.itens = (
            orcamento_item_model.OrcamentoItemModel().obter_itens_orcamento(
                self.id, term
            )
        )
        self.itens_list = {}
        for orcamento in self.itens:
            quantidade = quantidade_format(orcamento[2])
            valor = money_format(orcamento[3])
            total = money_format(orcamento[4])
            item_id = self.tree.insert(
                "",
                tk.END,
                values=(
                    orcamento[0],
                    orcamento[1],
                    quantidade,
                    valor,
                    total,
                ),
            )
            self.itens_list[item_id] = orcamento

        self.calc_total()

    def create_header(self):
        self.header_frame = ttk.Frame(self)
        self.header_frame.pack(side="top", fill="x", padx=10)

        btnAdd = ttk.Button(
            self.header_frame, text="🡨", command=self.back_page, width=4
        )
        btnAdd.pack(side="left")

        title_label = ttk.Label(
            self.header_frame,
            text=self.orcamento[1],
            font=("Arial", 14),
            foreground="grey",
        )
        title_label.pack(side="left")

        btnAdd = ttk.Button(
            self.header_frame, text="Adicionar Item", command=self.adicionar_item
        )
        btnAdd.pack(side="right")

        btnUpdate = ttk.Button(
            self.header_frame, text="Imprimir", command=self.imprimir
        )
        btnUpdate.pack(side="right")

        separator1 = ttk.Separator(self.header_frame, orient="vertical")
        separator1.pack(side="right", fill="y", padx=5)

        self.create_search()

    def create_body(self):
        self.body_frame = ttk.Frame(self)
        self.body_frame.pack(side="bottom", expand=True, fill="both")

        self.create_lista()
        self.exibir_itens()

    def create_totais_frame(self):
        self.totais_frame = ttk.Frame(self)
        self.totais_frame.pack(side="bottom", fill="x", padx=2, pady=10)

        frame_total = ttk.Frame(self.totais_frame)
        frame_total.pack(side="right", fill="x", padx=10)
        label_total = ttk.Label(
            frame_total,
            text="Total:",
            font=("Arial", 10),
            foreground="grey",
        )
        label_total.pack(side="left")
        self.text_total = ttk.Label(
            frame_total, font=("Arial", 14), foreground="grey", text="100,00"
        )
        self.text_total.pack(side="left")

        frame_valor = ttk.Frame(self.totais_frame)
        frame_valor.pack(side="right", fill="x", padx=10)
        label_valor = ttk.Label(
            frame_valor,
            text="Valor:",
            font=("Arial", 10),
            foreground="grey",
        )
        label_valor.pack(side="left")
        self.text_valor = ttk.Label(
            frame_valor, font=("Arial", 14), foreground="grey", text="100,00"
        )
        self.text_valor.pack(side="left")

        frame_quantidade = ttk.Frame(self.totais_frame)
        frame_quantidade.pack(side="right", fill="x", padx=10)
        label_quantidade = ttk.Label(
            frame_quantidade,
            text="QTD:",
            font=("Arial", 10),
            foreground="grey",
        )
        label_quantidade.pack(side="left")
        self.text_quantidade = ttk.Label(
            frame_quantidade, font=("Arial", 14), foreground="grey", text="100,00"
        )
        self.text_quantidade.pack(side="left")

    def calc_total(self):
        qtd = 0
        valor = 0
        total = 0
        for orcamento in self.itens:
            qtd += orcamento[2]
            valor += orcamento[3]
            total += orcamento[4]

        self.text_quantidade.config(text=quantidade_format(qtd))
        self.text_valor.config(text=money_format(valor))
        self.text_total.config(text=money_format(total))
