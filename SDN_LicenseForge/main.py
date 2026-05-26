# ======================================================
# Arquivo: main.py
# Diretório: /
# Autor: SDN
# Descrição: Ponto de inicialização do SDN LicenseForge
# Versão: 1.0
# ======================================================

import customtkinter as ctk
from ui.SDN_MainWindow import SDN_MainWindow

if __name__ == "__main__":
    # Configurações de tema padrão AAA (Dark Mode e Azul Corporativo)
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")

    # Inicializa a aplicação
    app = SDN_MainWindow()
    app.mainloop()