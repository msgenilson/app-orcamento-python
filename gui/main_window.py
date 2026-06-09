import tkinter as tk
from tkinter import ttk
from gui.layout import configure_layout
from gui.orcamentos_window import OrcamentosWindow


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Meu Orçamento")

        configure_layout(self.root)

        orcamentos_window = OrcamentosWindow(self.root)
        orcamentos_window.pack()
