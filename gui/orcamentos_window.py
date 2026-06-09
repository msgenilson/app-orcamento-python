import tkinter as tk
from tkinter import ttk
from gui.notification import show_alert, show_confirm_dialog
from gui.orcamento_dialog import OrcamentoDialog
from gui.orcamento_print import imprimir_orcamento
from gui.orcamento_window import OrcamentoWindow
from model import orcamento_model
import util.date_util as date_util
from util.number_util import money_format, quantidade_format


class OrcamentosWindow(ttk.Frame):
    def __init__(self, parent: tk.Tk):
        super().__init__(parent)

        self.parent = parent

        self.create_header()

        self.body_frame = ttk.Frame(self.parent)
        self.body_frame.pack(side="bottom", expand=True, fill="both")

        self.create_lista()
        self.exibir_orcamentos()

    def create_search(self):
        self.search_frame = ttk.Frame(self.header_frame)
        self.search_frame.pack(side="top", fill="x")

        btnAdd = ttk.Button(
            self.search_frame, text="Ok", width=5, command=self.exibir_orcamentos
        )
        btnAdd.pack(side="right", pady=5, padx=2)

        self.entry_search = ttk.Entry(self.search_frame, width=20, font=("Arial", 12))
        self.entry_search.pack(side="right", pady=5)
        self.entry_search.bind("<Return>", self.on_enter_search)

    def create_lista(self):
        columns = (
            "Código",
            "Descrição",
            "Data de Registro",
            "Última Atualização",
            "Itens",
            "Quantidade",
            "Total",
        )
        self.tree = ttk.Treeview(self.body_frame, columns=columns, show="headings")

        # Definir os cabeçalhos das colunas
        self.tree.heading("Código", text="Código", anchor="w")
        self.tree.heading("Descrição", text="Descrição", anchor="w")
        self.tree.heading("Data de Registro", text="Data de Registro", anchor="w")
        self.tree.heading("Última Atualização", text="Última Atualização", anchor="w")
        self.tree.heading("Itens", text="Itens", anchor="w")
        self.tree.heading("Quantidade", text="Quantidade", anchor="w")
        self.tree.heading("Total", text="Total", anchor="w")

        # Definir a largura das colunas
        self.tree.column("Código", width=25)
        self.tree.column("Descrição", width=300)
        self.tree.column("Data de Registro", width=100)
        self.tree.column("Última Atualização", width=100)
        self.tree.column("Itens", width=25, anchor=tk.S)
        self.tree.column("Quantidade", width=80, anchor=tk.E)
        self.tree.column("Total", width=80, anchor=tk.E)
        # Posicionar a tabela
        self.tree.pack(pady=0, padx=10, fill="both", expand=True)

        self.menu_orcamento = tk.Menu(self.parent, tearoff=0)
        self.menu_orcamento.add_command(
            label="Visualizar", command=self.visualizar_orcamento
        )
        self.menu_orcamento.add_command(label="Imprimir", command=self.imprimir)
        self.menu_orcamento.add_command(label="Editar", command=self.editar_orcamento)
        self.menu_orcamento.add_command(
            label="Excluir",
            command=lambda: show_confirm_dialog(
                self, "Deseja excluir o orçamento?", self.delete_item
            ),
        )

        self.tree.bind("<Button-3>", self.show_context_menu)

        def on_double_click(event):
            self.visualizar_orcamento()

        self.tree.bind("<Double-1>", on_double_click)

    def on_enter_search(self, event):
        self.exibir_orcamentos()

    def atualizar_lista(self):
        self.entry_search.delete(0, tk.END)
        self.exibir_orcamentos()

    def adicionar_orcamento(self):
        dialog = OrcamentoDialog(self.parent, self.callback)

    def editar_orcamento(self):
        selected_item = self.tree.selection()[0]
        item = self.tree.item(selected_item, "values")
        print(item)
        dialog = OrcamentoDialog(self.parent, self.callback)
        dialog.edit(item[0], item[1])

    def visualizar_orcamento(self):
        selected_item = self.tree.selection()[0]
        item = self.tree.item(selected_item, "values")
        OrcamentoWindow(self.parent, item, self.on_child_close)

    def on_child_close(self):
        self.atualizar_lista()

    def callback(self):
        self.exibir_orcamentos()

    def show_context_menu(self, event):
        """Mostra o menu de contexto ao clicar com o botão direito"""
        try:
            item = self.tree.identify_row(event.y)
            if item:
                self.tree.selection_set(item)
                self.menu_orcamento.post(event.x_root, event.y_root)
        except Exception as e:
            print(e)

    def imprimir(self):
        selected_item = self.tree.selection()[0]
        item_id = self.tree.item(selected_item, "values")[0]
        imprimir_orcamento(item_id)

    def delete_item(self):
        """Ação para excluir o item selecionado"""
        try:
            selected_item = self.tree.selection()[0]
            item_id = self.tree.item(selected_item, "values")[0]
            orcamento_model.OrcamentoModel().deletar_orcamento(item_id)
            self.tree.delete(selected_item)
            show_alert(self.parent, "Orçamento excluído!")
        except Exception as e:
            show_alert(self.parent, "Erro ao excluir o orçamento!")

    def exibir_orcamentos(self):
        term = self.entry_search.get()

        if date_util.verificar_formato_data(term):
            term = date_util.converter_data(term)

        self.tree.delete(*self.tree.get_children())
        orcamentos = orcamento_model.OrcamentoModel().obter_orcamentos(term)
        for orcamento in orcamentos:
            total = money_format(orcamento[6])
            quantidade = quantidade_format(orcamento[5])
            self.tree.insert(
                "",
                tk.END,
                values=(
                    orcamento[0],
                    orcamento[1],
                    date_util.date_format(orcamento[2]),
                    date_util.date_format(orcamento[3]),
                    orcamento[4],
                    quantidade,
                    total,
                ),
            )

    def create_header(self):
        self.header_frame = ttk.Frame(self.parent)
        self.header_frame.pack(side="top", fill="x", padx=10)

        title_label = ttk.Label(
            self.header_frame,
            text="Lista de Orçamentos",
            font=("Arial", 14),
            foreground="grey",
        )
        title_label.pack(side="left")

        btnAdd = ttk.Button(
            self.header_frame,
            text="Novo Orçamento 🞤",
            command=self.adicionar_orcamento,
            padding=("8", "1"),
        )
        btnAdd.pack(side="right")

        btnUpdate = ttk.Button(
            self.header_frame,
            text="Atualizar ↺ ",
            command=self.atualizar_lista,
            padding=("8", "1"),
        )
        btnUpdate.pack(side="right")

        separator1 = ttk.Separator(self.header_frame, orient="vertical")
        separator1.pack(side="right", fill="y", padx=5)

        self.create_search()
