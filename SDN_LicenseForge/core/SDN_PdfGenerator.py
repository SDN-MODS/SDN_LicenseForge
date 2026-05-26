# ======================================================
# Arquivo: SDN_PdfGenerator.py
# Diretório: core/
# Autor: SDN
# Descrição: Motor de geração de recibos térmicos (80mm) em PDF.
# Versão: 0.1
# ======================================================
# 0.0 Arquivo novo
# 0.1 Adicionado suporte para bobina 80mm e texto legal CDC

import os
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from datetime import datetime

class SDN_PdfGenerator:
    def __init__(self):
        self.output_dir = "output"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def create_receipt(self, transaction_id, client_name, mod_name, amount, duration):
        """Desenha o PDF no formato exato de 80mm de largura."""
        
        # 80mm width, dynamic height (approx 150mm for standard receipt)
        page_width = 80 * mm
        page_height = 150 * mm 
        
        filename = f"SDN_Recibo_{client_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        
        c = canvas.Canvas(filepath, pagesize=(page_width, page_height))
        
        # Cursor vertical inicial (de cima para baixo)
        y = page_height - (10 * mm)

        # Cabeçalho
        c.setFont("Helvetica-Bold", 12)
        c.drawCentredString(page_width / 2, y, "SDN MODDING CO.")
        y -= 6 * mm
        
        c.setFont("Helvetica", 8)
        c.drawCentredString(page_width / 2, y, f"Recibo ID: {transaction_id}")
        y -= 10 * mm
        
        # Linha separadora
        c.line(5 * mm, y, page_width - (5 * mm), y)
        y -= 6 * mm

        # Corpo
        c.setFont("Helvetica-Bold", 9)
        c.drawString(5 * mm, y, "DADOS DA LICENCA")
        y -= 5 * mm
        
        c.setFont("Helvetica", 8)
        c.drawString(5 * mm, y, f"Cliente: {client_name}")
        y -= 4 * mm
        c.drawString(5 * mm, y, f"Produto: {mod_name}")
        y -= 4 * mm
        c.drawString(5 * mm, y, f"Duracao: {duration} Dias")
        y -= 4 * mm
        c.drawString(5 * mm, y, f"Valor Pago: R$ {amount:.2f}")
        y -= 10 * mm

        # Linha separadora
        c.line(5 * mm, y, page_width - (5 * mm), y)
        y -= 6 * mm

        # Termos Legais (CDC)
        c.setFont("Helvetica", 6)
        cdc_text = (
            "Lei 8.078/90 (CDC) - Art. 49: O consumidor tem o direito",
            "de arrependimento da compra no prazo de 7 dias.",
            "Tratando-se de um produto digital (Software),",
            "o reembolso implicara no bloqueio imediato e",
            "irreversivel da chave nos servidores de autenticacao."
        )
        for line in cdc_text:
            c.drawCentredString(page_width / 2, y, line)
            y -= 3 * mm

        c.save()
        return filepath