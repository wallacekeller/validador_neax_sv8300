import tkinter as tk
from tkinter import ttk
from services.validation_service import validate_message
from domain.features import FEATURES

def run_app():

    def validar():
        resultado.delete("1.0", tk.END)

        linhas = entrada.get("1.0", tk.END).split("\n")

        for idx, linha in enumerate(linhas):
            linha = linha.strip()
            if not linha:
                continue

            result = validate_message(linha)

            resultado.insert(tk.END, f"\n=== BILHETE {idx+1} ===\n")
            resultado.insert(tk.END, f"Raw: {linha}\n")

            tipo = FEATURES.get(result.message.feature, "Desconhecido")
            resultado.insert(tk.END, f"Tipo: {tipo}\n")

            resultado.insert(tk.END, "\n--- Campos Interpretados ---\n")
            resultado.insert(tk.END, f"SA: {result.message.sa}\n")
            resultado.insert(tk.END, f"UA: {result.message.ua}\n")
            resultado.insert(tk.END, f"Entry: {result.message.entry}\n")
            resultado.insert(tk.END, f"Feature: {result.message.feature}\n")
            resultado.insert(tk.END, f"Counter: {result.message.counter}\n")
            resultado.insert(tk.END, f"Function: {result.message.function}\n")
            resultado.insert(tk.END, f"Station: {result.message.station}\n")

            if result.is_valid:
                resultado.insert(tk.END, "\nSTATUS: ACK\n")
            else:
                resultado.insert(tk.END, "\nSTATUS: NAK\n")
                resultado.insert(tk.END, "--- Erros ---\n")
                for erro in result.errors:
                    resultado.insert(tk.END, f"{erro}\n")

            resultado.insert(tk.END, "\n" + "-"*60 + "\n")

    def limpar():
        entrada.delete("1.0", tk.END)
        resultado.delete("1.0", tk.END)

    root = tk.Tk()
    root.title("PMS Validator - Emulador NEAX")
    root.geometry("1000x700")

    frame_top = ttk.Frame(root)
    frame_top.pack(fill="x", padx=10, pady=5)

    ttk.Label(frame_top, text="Cole um ou mais bilhetes (um por linha):").pack(anchor="w")

    entrada = tk.Text(frame_top, height=6)
    entrada.pack(fill="x")

    frame_buttons = ttk.Frame(root)
    frame_buttons.pack(fill="x", padx=10, pady=5)

    ttk.Button(frame_buttons, text="Validar", command=validar).pack(side="left", padx=5)
    ttk.Button(frame_buttons, text="Limpar", command=limpar).pack(side="left", padx=5)

    ttk.Label(root, text="Resultado:").pack(anchor="w", padx=10)

    resultado = tk.Text(root)
    resultado.pack(fill="both", expand=True, padx=10, pady=5)

    root.mainloop()