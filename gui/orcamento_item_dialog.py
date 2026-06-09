import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from gui.entry_numeric import EntryNumeric
from gui.layout import configure_layout
from gui.notification import show_alert
from model import orcamento_item_model, orcamento_model
from util.number_util import money_format, numeric_format, quantidade_format


class OrcamentoItemDialog(tk.Toplevel):
    def __init__(self, parent: tk.Tk, orcamento_id, callback):
        super().__init__(parent)
        self.orcamento_id = orcamento_id
        self.id = None
        self.parent = parent
        self.callback = callback
        self.title("Novo Item")

        self.rowconfigure([0, 1, 2, 3, 4, 5, 6, 7, 8], weight=1)
        self.columnconfigure(0, weight=1)

        self.label_descricao = ttk.Label(self, text="Descrição *:", anchor="w")
        self.label_descricao.grid(row=0, column=0, sticky="nsew", padx=6, pady=(5, 0))
        self.entry_descricao = ttk.Entry(self)
        self.entry_descricao.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 0))

        self.label_quantidade = ttk.Label(self, text="Quantidade:", anchor="w")
        self.label_quantidade.grid(row=2, column=0, sticky="nsew", padx=6, pady=(5, 0))
        self.entry_quantidade = EntryNumeric(self, keypress=self.calc_total)
        self.entry_quantidade.grid(row=3, column=0, sticky="nsew", padx=10, pady=(0, 0))

        self.label_valor = ttk.Label(self, text="Valor R$:", anchor="w")
        self.label_valor.grid(row=4, column=0, sticky="nsew", padx=6, pady=(5, 0))
        self.entry_valor = EntryNumeric(self, keypress=self.calc_total)
        self.entry_valor.grid(row=5, column=0, sticky="nsew", padx=10, pady=(0, 0))

        self.label_total = ttk.Label(self, text="Total:", anchor="w")
        self.label_total.grid(row=6, column=0, sticky="nsew", padx=6, pady=(5, 0))
        self.entry_total = ttk.Label(
            self, text="R$ 0,00", anchor="w", font=("Arial", 14)
        )
        self.entry_total.grid(row=7, column=0, sticky="nsew", padx=10, pady=(0, 0))

        configure_layout(self, 280, 300)

        self.button_adicionar = ttk.Button(self, text="Salvar", command=self.salvar)
        self.button_adicionar.grid(
            row=8, column=0, sticky="nsew", padx=10, pady=(14, 10)
        )

        self.transient(self.parent)
        self.grab_set()
        # self.wm_attributes("-topmost", 2)

    def calc_total(self, _):
        total = self.get_total()
        self.entry_total.config(text=money_format(total))

    def get_quantidade(self):
        qtd = self.entry_quantidade.get()
        return float(qtd.replace(".", "").replace(",", "."))

    def get_valor(self):
        valor = self.entry_valor.get()
        return float(valor.replace(".", "").replace(",", "."))

    def get_total(self):
        return self.get_quantidade() * self.get_valor()

    def salvar(self):
        descricao = self.entry_descricao.get()
        descricao = descricao.upper()
        if descricao:
            if self.id is not None:
                self.atualizar(descricao)
            else:
                self.adicionar(descricao)
        else:
            messagebox.showwarning(
                "Atenção", "Por favor, preencha todos os campos.", parent=self
            )

    def adicionar(self, descricao):
        try:

            model = orcamento_item_model.OrcamentoItemModel()
            model.inserir_item(
                descricao,
                self.get_quantidade(),
                self.get_valor(),
                self.get_total(),
                self.orcamento_id,
            )
            orcamento_model.OrcamentoModel().atualiza_totais(self.orcamento_id)
            self.callback()
            self.destroy()
            show_alert(self.parent, "Item adicionado com sucesso!")
        except Exception as e:
            print(e)
            messagebox.showerror("Erro", f"Erro ao adicionar item: {e}", parent=self)

    def atualizar(self, descricao):
        try:
            model = orcamento_item_model.OrcamentoItemModel()
            model.atualizar_item(
                self.id,
                descricao,
                self.get_quantidade(),
                self.get_valor(),
                self.get_total(),
            )
            orcamento_model.OrcamentoModel().atualiza_totais(self.orcamento_id)
            self.callback()
            self.destroy()
            show_alert(self.parent, "Item atualizado com sucesso!")
        except Exception as e:
            print(e)
            messagebox.showerror("Erro", f"Erro ao atualizar item: {e}", parent=self)

    def edit(self, item):
        self.title("Edição do Item")
        self.id = item[0]
        self.entry_descricao.insert(0, item[1])
        self.entry_quantidade.setValue(quantidade_format(item[2]))
        self.entry_valor.setValue(numeric_format(item[3]))
        self.calc_total(None)
