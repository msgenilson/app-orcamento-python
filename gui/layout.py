from tkinter import PhotoImage


def configure_layout(root, width=1024, height=700):
    # root.iconbitmap("assets/icon.ico")
    icon=PhotoImage(file="assets/icon.png")
    root.iconphoto(True,icon)
    # Obter dimensões da tela
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    # Calcular a posição x, y
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    # Definir a geometria da nova janela
    root.geometry(f"{width}x{height}+{x}+{y}")