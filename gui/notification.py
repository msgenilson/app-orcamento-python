import tkinter as tk
from tkinter import ttk

from gui.layout import configure_layout


def show_alert(self, message):
    # Cria uma nova janela temporária
    notification = tk.Toplevel()
    configure_layout(notification, 300, 100)
    notification.title("Notificação")
    # notification.geometry("300x100")

    # Adiciona um Label com a mensagem
    label = ttk.Label(notification, text=message, wraplength=280)
    label.pack(expand=True)

    # Fecha a notificação após 3000 milissegundos (3 segundos)
    notification.after(3000, notification.destroy)

    # Mantenha a notificação acima da janela principal
    notification.transient(self)
    notification.grab_set()
    notification.focus_set()
    notification.wait_window()

def show_confirm_dialog(self, message, on_confirm):
    dialog = tk.Toplevel()
    configure_layout(dialog, 300, 100)
    dialog.title("Confirmação")

    # Adiciona um Label com a mensagem
    label = ttk.Label(dialog, text=message, wraplength=280)
    label.pack(expand=True)

    # Função para tratar a confirmação
    def confirm():
        dialog.destroy()
        on_confirm()

    def close_on_esc(event):
        dialog.destroy()

    dialog.bind("<Escape>", close_on_esc)

    # Botão de confirmação
    confirm_button = ttk.Button(dialog, text="Confirmar", command=confirm)
    confirm_button.pack(side=tk.LEFT, fill="both", expand=True, padx=10, pady=10)

    # Botão de cancelamento
    cancel_button = ttk.Button(dialog, text="Cancelar", command=dialog.destroy)
    cancel_button.pack(side=tk.RIGHT, fill="both", expand=True, padx=10, pady=10)

    # Mantém a janela acima da janela principal
    dialog.transient(self)
    dialog.grab_set()
    dialog.focus_set()
    dialog.wait_window()