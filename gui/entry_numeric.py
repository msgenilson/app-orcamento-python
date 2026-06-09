import re
import tkinter as tk
from tkinter import ttk


class EntryNumeric(ttk.Entry):
    def __init__(self, parent, keypress=None):
        super().__init__(parent)
        
        self.insert(0, "0,00")

        def formatar_valor(event=None):
            """Formata o valor digitado no Entry como moeda."""
            valor = self.get().replace(",", "").replace(".", "")[:14]
            valor = re.sub(r"\D", "", valor)
            valor = valor.lstrip("0")
            qtd = len(valor)
            if qtd < 3:
                valor = str(valor).zfill(3)

            qtd = len(valor)

            novo_valor = ""

            # if event.keysym.lower() == "backspace":  # Se o usuário pressionar Backspace, retorna
            #     return

            for i, digito in enumerate(valor):
                if not digito.isdigit():
                    continue
                if qtd == 6 and i == 0:
                    novo_valor += f"{digito}."
                elif qtd == 7 and i == 1:
                    novo_valor += f"{digito}."
                elif qtd == 8 and i == 2:
                    novo_valor += f"{digito}."
                elif qtd == 9 and i in [0, 3]:
                    novo_valor += f"{digito}."
                elif qtd == 10 and i in [1, 4]:
                    novo_valor += f"{digito}."
                elif qtd == 11 and i in [2, 5]:
                    novo_valor += f"{digito}."
                elif qtd == 12 and i in [0, 3, 6]:
                    novo_valor += f"{digito}."
                elif qtd == 13 and i in [1, 4, 7]:
                    novo_valor += f"{digito}."
                elif qtd == 14 and i in [2, 5, 8]:
                    novo_valor += f"{digito}."
                elif i == qtd - 3:
                    novo_valor += f"{digito},"
                else:
                    novo_valor += digito

            self.delete(0, tk.END)
            self.insert(0, novo_valor)
            if keypress:
                v = novo_valor.replace(".", "").replace(",", ".")
                keypress(float(v))

        self.bind("<KeyRelease>", formatar_valor)

    def setValue(self, value):
        self.delete(0, tk.END)
        self.insert(0, value)
