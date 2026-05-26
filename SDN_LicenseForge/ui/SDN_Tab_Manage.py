# ======================================================
# Arquivo: SDN_Tab_Manage.py
# Diretório: ui/
# Autor: SDN
# Descrição: Interface para renovação, reset de IP e Kill-Switch
# Versão: 1.0
# ======================================================

import customtkinter as ctk
from tkinter import messagebox

class SDN_Tab_Manage:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.build_ui()

    def build_ui(self):
        # Frame de Busca
        search_frame = ctk.CTkFrame(self.parent)
        search_frame.pack(padx=20, pady=20, fill="x")

        self.entry_search = ctk.CTkEntry(search_frame, placeholder_text="Insira a LicenseKey (SDN-...)", width=400)
        self.entry_search.grid(row=0, column=0, padx=10, pady=10)

        btn_search = ctk.CTkButton(search_frame, text="Buscar no Banco", command=self.mock_search)
        btn_search.grid(row=0, column=1, padx=10, pady=10)

        # Frame de Ações (Inicialmente Desabilitado até buscar)
        self.action_frame = ctk.CTkFrame(self.parent)
        self.action_frame.pack(padx=20, pady=10, fill="both", expand=True)

        # Informações da Licença
        self.lbl_info = ctk.CTkLabel(self.action_frame, text="Nenhuma licença selecionada.", font=ctk.CTkFont(size=14))
        self.lbl_info.pack(pady=20)

        # Botões de Ação
        btn_renew = ctk.CTkButton(self.action_frame, text="🔄 Renovar (+30 Dias)", fg_color="#28a745", hover_color="#218838")
        btn_renew.pack(pady=10)

        btn_reset_ip = ctk.CTkButton(self.action_frame, text="🌐 Resetar IP / Hardware Bind", fg_color="#ffc107", hover_color="#e0a800", text_color="black")
        btn_reset_ip.pack(pady=10)

        btn_revoke = ctk.CTkButton(self.action_frame, text="🛑 BLOQUEIO IMEDIATO (KILL-SWITCH)", fg_color="#dc3545", hover_color="#c82333")
        btn_revoke.pack(pady=10)

    def mock_search(self):
        """Simula uma busca na API Flask"""
        key = self.entry_search.get()
        if not key.startswith("SDN-"):
            messagebox.showwarning("Aviso", "Formato de chave inválido.")
            return
        
        # Atualiza a interface (Isso será preenchido pelo retorno do Flask futuramente)
        self.lbl_info.configure(text=f"Licença Ativa\nChave: {key}\nCliente: Joãozinho Server\nMod: SDN_SeasonControl\nIP Travado: 177.50.x.x:2302")