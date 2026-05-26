# ======================================================
# Arquivo: SDN_MainWindow.py
# Diretório: ui/
# Autor: SDN
# Descrição: Container principal e orquestrador de abas da GUI
# Versão: 1.0
# ======================================================

import customtkinter as ctk
from ui.SDN_Tab_Generate import SDN_Tab_Generate
from ui.SDN_Tab_Manage import SDN_Tab_Manage

class SDN_MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("SDN Modding Co. - LicenseForge Enterprise")
        self.geometry("900x600")
        self.resizable(False, False)

        # Configuração do Grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Criação do TabView (Abas)
        self.tabview = ctk.CTkTabview(self, width=860, height=560)
        self.tabview.grid(row=0, column=0, padx=20, pady=20)

        self.tabview.add("Nova Licença (PDV)")
        self.tabview.add("Gestão e Revogação")

        # Inicializa as classes de cada Aba
        self.tab_generate = SDN_Tab_Generate(self.tabview.tab("Nova Licença (PDV)"))
        self.tab_manage = SDN_Tab_Manage(self.tabview.tab("Gestão e Revogação"))