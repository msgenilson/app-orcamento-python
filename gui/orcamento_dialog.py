import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from gui.layout import configure_layout
from gui.notification import show_alert
from model import orcamento_model


class OrcamentoDialog(tk.Toplevel):
    def __init__(self, parent: tk.Tk, callback):
        super().__init__(parent)
        self.id = None
        self.parent = parent
        self.callback = callback
        self.title("Novo Orçamento")

        self.rowconfigure([0, 1, 2], weight=1)
        self.columnconfigure(0, weight=1)

        self.label_descricao = ttk.Label(self, text="Descrição:", anchor="w")
        self.label_descricao.grid(row=0, column=0, sticky="nsew", padx=6, pady=(5, 0))

        self.entry_descricao = ttk.Entry(self)
        self.entry_descricao.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 0))
        configure_layout(self, 280, 110)

        self.button_adicionar = ttk.Button(self, text="Salvar", command=self.salvar)
        self.button_adicionar.grid(
            row=2, column=0, sticky="nsew", padx=10, pady=(14, 10)
        )

        self.transient(self.parent)
        self.grab_set()
        # self.wm_attributes("-topmost", 2)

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
            model = orcamento_model.OrcamentoModel()
            model.inserir_orcamento(descricao)
            self.callback()
            self.destroy()
            show_alert(self.parent, "Orçamento adicionado com sucesso!")
        except Exception as e:
            print(e)
            messagebox.showerror(
                "Erro", f"Erro ao adicionar orçamento: {e}", parent=self
            )

    def atualizar(self, descricao):
        try:
            model = orcamento_model.OrcamentoModel()
            model.atualizar_orcamento(self.id, descricao)
            self.callback()
            self.destroy()
            show_alert(self.parent, "Orçamento atualizado com sucesso!")
        except Exception as e:
            print(e)
            messagebox.showerror(
                "Erro", f"Erro ao atualizar orçamento: {e}", parent=self
            )

    def edit(self, id, descricao):
        self.title("Edição do Orçamento")
        self.id = id
        self.entry_descricao.insert(0, descricao)
