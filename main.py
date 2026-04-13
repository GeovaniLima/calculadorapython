import tkinter as tk


class Calculadora:
    def __init__(self, root):
        root.title("Calculadora")
        root.resizable(False, False)
        root.configure(bg="#1e1e2e")

        self.expressao = ""

        # Display
        self.display = tk.Entry(
            root, font=("Segoe UI", 24), bg="#181825", fg="#cdd6f4",
            borderwidth=0, relief="flat", justify="right", insertbackground="#cdd6f4"
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=(15, 5), ipady=12, sticky="we")

        # Botões
        botoes = [
            ("C",  1, 0, "#f38ba8"), ("(",  1, 1, "#6c7086"), (")",  1, 2, "#6c7086"), ("/", 1, 3, "#fab387"),
            ("7",  2, 0, "#45475a"), ("8",  2, 1, "#45475a"), ("9",  2, 2, "#45475a"), ("*", 2, 3, "#fab387"),
            ("4",  3, 0, "#45475a"), ("5",  3, 1, "#45475a"), ("6",  3, 2, "#45475a"), ("-", 3, 3, "#fab387"),
            ("1",  4, 0, "#45475a"), ("2",  4, 1, "#45475a"), ("3",  4, 2, "#45475a"), ("+", 4, 3, "#fab387"),
            ("0",  5, 0, "#45475a"), (".",  5, 1, "#45475a"), ("⌫", 5, 2, "#f38ba8"), ("=", 5, 3, "#a6e3a1"),
        ]

        for texto, linha, coluna, cor in botoes:
            fg = "#1e1e2e" if texto == "=" else "#cdd6f4"
            btn = tk.Button(
                root, text=texto, font=("Segoe UI", 16, "bold"),
                bg=cor, fg=fg, activebackground=cor, activeforeground=fg,
                borderwidth=0, relief="flat", width=5, height=2,
                command=lambda t=texto: self.clique(t)
            )
            btn.grid(row=linha, column=coluna, padx=4, pady=4, sticky="nsew")

        for i in range(4):
            root.grid_columnconfigure(i, weight=1)

        # Atalhos de teclado
        root.bind("<Key>", self.teclado)

    def clique(self, valor):
        if valor == "C":
            self.expressao = ""
        elif valor == "⌫":
            self.expressao = self.expressao[:-1]
        elif valor == "=":
            self.calcular()
            return
        else:
            self.expressao += valor
        self.atualizar_display()

    def calcular(self):
        try:
            resultado = str(eval(self.expressao))
            self.expressao = resultado
        except Exception:
            self.expressao = "Erro"
        self.atualizar_display()

    def atualizar_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expressao)

    def teclado(self, evento):
        tecla = evento.char
        if tecla in "0123456789.+-*/()":
            self.clique(tecla)
        elif evento.keysym == "Return":
            self.clique("=")
        elif evento.keysym == "BackSpace":
            self.clique("⌫")
        elif evento.keysym == "Escape":
            self.clique("C")


if __name__ == "__main__":
    janela = tk.Tk()
    Calculadora(janela)
    janela.mainloop()
