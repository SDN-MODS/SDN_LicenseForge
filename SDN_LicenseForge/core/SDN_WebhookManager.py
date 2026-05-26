# ======================================================
# Arquivo: SDN_WebhookManager.py
# Diretório: core/
# Autor: SDN
# Descrição: Integração com Discord para logs financeiros e tracking.
# Versão: 0.1
# ======================================================
# 0.0 Arquivo novo
# 0.1 Adicionado sistema de Rich Embeds para Logs Vendas

import requests
from datetime import datetime

class SDN_WebhookManager:
    def __init__(self, webhook_url):
        self.webhook_url = webhook_url

    def send_sale_log(self, client_name, mod_name, amount, duration_days, is_renewal=False):
        """Envia log privado para o Discord via Webhook."""
        
        color = 3066993 if not is_renewal else 3447003 # Verde para novo, Azul para renovação
        title = "🛒 Nova Venda de Licença" if not is_renewal else "🔄 Renovação de Licença"

        embed = {
            "title": title,
            "color": color,
            "fields": [
                {"name": "Cliente", "value": client_name, "inline": True},
                {"name": "Produto", "value": mod_name, "inline": True},
                {"name": "Duração", "value": f"{duration_days} Dias", "inline": True},
                {"name": "Valor Pago", "value": f"R$ {amount:.2f}", "inline": True}
            ],
            "footer": {"text": f"SDN LicenseForge • {datetime.now().strftime('%d/%m/%Y %H:%M')}"}
        }

        data = {"embeds": [embed]}
        
        try:
            requests.post(self.webhook_url, json=data)
        except Exception as e:
            print(f"Erro ao enviar webhook: {e}")