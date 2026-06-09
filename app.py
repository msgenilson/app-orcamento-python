import locale
import tkinter as tk
from gui.main_window import MainWindow

locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

def main():
    root = tk.Tk()
    MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
