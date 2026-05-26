# ======================================================
# Arquivo: SDN_Tab_Generate.py
# Diretório: ui/
# Autor: SDN
# Descrição: Interface de provisionamento de novas chaves e faturamento
# Versão: 1.0
# ======================================================

import customtkinter as ctk
from tkinter import messagebox
import uuid

# Importa os motores CORE que criamos anteriormente
from core.SDN_JsonBuilder import SDN_JsonBuilder
from core.SDN_PdfGenerator import SDN_PdfGenerator
from core.SDN_WebhookManager import SDN_WebhookManager

class SDN_Tab_Generate:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        
        # Instancia os motores
        self.json_builder = SDN_JsonBuilder()
        self.pdf_generator = SDN_PdfGenerator()
        
        # Substitua pela sua URL real do Webhook do Discord
        self.webhook = SDN_WebhookManager("https://discord.com/api/webhooks/SEU_WEBHOOK_AQUI")

        self.build_ui()

    def build_ui(self):
        # Título
        ctk.CTkLabel(self.parent, text="Gerador de Licenças Universais", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=(10, 20))

        # Container dos Campos
        form_frame = ctk.CTkFrame(self.parent)
        form_frame.pack(padx=20, pady=10, fill="x")

        # Campos de Entrada
        self.entry_client = ctk.CTkEntry(form_frame, placeholder_text="Nome do Cliente / Servidor", width=300)
        self.entry_client.grid(row=0, column=0, padx=10, pady=10)

        self.entry_discord = ctk.CTkEntry(form_frame, placeholder_text="Discord ID", width=300)
        self.entry_discord.grid(row=0, column=1, padx=10, pady=10)

        # Dropdown de Mods
        self.mod_var = ctk.StringVar(value="Selecione o Mod")
        self.combo_mod = ctk.CTkComboBox(form_frame, variable=self.mod_var, values=["SDN_SeasonControl", "SDN_EconomySystem", "SDN_CarFramework"], width=300)
        self.combo_mod.grid(row=1, column=0, padx=10, pady=10)

        self.entry_days = ctk.CTkEntry(form_frame, placeholder_text="Duração (Dias)", width=140)
        self.entry_days.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        self.entry_price = ctk.CTkEntry(form_frame, placeholder_text="Valor Pago (R$)", width=140)
        self.entry_price.grid(row=1, column=1, padx=10, pady=10, sticky="e")

        # Botão Gerar
        self.btn_generate = ctk.CTkButton(self.parent, text="💳 GERAR LICENÇA E RECIBO", height=40, font=ctk.CTkFont(weight="bold"), command=self.process_generation)
        self.btn_generate.pack(pady=20)

        # Log Visual (Console embutido)
        self.console = ctk.CTkTextbox(self.parent, width=800, height=150, state="disabled")
        self.console.pack(padx=20, pady=10)

    def log(self, text):
        """Imprime mensagens no mini-console da interface"""
        self.console.configure(state="normal")
        self.console.insert("end", f"> {text}\n")
        self.console.configure(state="disabled")
        self.console.see("end")

    def process_generation(self):
        client = self.entry_client.get()
        mod = self.mod_var.get()
        
        try:
            days = int(self.entry_days.get())
            price = float(self.entry_price.get())
        except ValueError:
            messagebox.showerror("Erro", "Dias e Valor devem ser numéricos.")
            return

        if not client or mod == "Selecione o Mod":
            messagebox.showerror("Erro", "Preencha o nome do cliente e selecione um mod.")
            return

        self.log(f"Iniciando provisionamento para: {client}...")
        transaction_id = f"TXN-{uuid.uuid4().hex[:8].upper()}"

        # 1. Gera o JSON
        config_data = self.json_builder.generate_license(client, mod, days)
        self.log(f"[JSON] Arquivo gerado com sucesso. Chave: {config_data['LicenseData']['LicenseKey']}")

        # 2. Gera o Recibo Térmico (PDF)
        pdf_path = self.pdf_generator.create_receipt(transaction_id, client, mod, price, days)
        self.log(f"[PDF] Recibo legal gerado em: {pdf_path}")

        # 3. Dispara Notificação Discord
        self.webhook.send_sale_log(client, mod, price, days, is_renewal=False)
        self.log("[WEBHOOK] Log de vendas enviado ao Discord.")

        # 4. Aqui entrará a requisição para a sua API Flask (Discloud) no futuro
        self.log("[API] Aguardando backend Discloud para registrar chave no BD...")

        messagebox.showinfo("Sucesso", "Licença gerada e empacotada com sucesso!")
        
        # Limpa os campos
        self.entry_client.delete(0, 'end')
        self.entry_price.delete(0, 'end')