# ======================================================
# Arquivo: SDN_JsonBuilder.py
# Diretório: core/
# Autor: SDN
# Descrição: Motor de provisionamento de chaves e configuração.
# Versão: 0.1
# ======================================================
# 0.0 Arquivo novo
# 0.1 Adicionada geração de estrutura profiles/SDN_MODS/

import json
import os
import uuid
from datetime import datetime, timedelta

class SDN_JsonBuilder:
    def __init__(self):
        # Caminho exato exigido pelo framework SDN no DayZ
        self.base_path = "profiles/SDN_MODS/SDN_LicenseSystem"
        self.ensure_directories()

    def ensure_directories(self):
        """Garante que a estrutura de pastas exista localmente."""
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path)

    def generate_license(self, client_name, mod_name, duration_days):
        """
        Gera a chave de licença e cria o arquivo JSON estruturado.
        Retorna o dicionário de dados gerado.
        """
        license_key = f"SDN-{str(uuid.uuid4()).upper()}"
        issue_date = datetime.now()
        expiry_date = issue_date + timedelta(days=int(duration_days))

        config_data = {
            "LicenseData": {
                "ClientName": client_name,
                "LicenseKey": license_key,
                "TargetMod": mod_name,
                "IssuedAt": issue_date.strftime("%Y-%m-%d %H:%M:%S"),
                "ExpiresAt": expiry_date.strftime("%Y-%m-%d %H:%M:%S"),
                "Status": 1 # 1 = Active, 0 = Blocked
            },
            "Settings": {
                "HeartbeatIntervalMinutes": 15,
                "DebugMode": 0
            }
        }

        # O Enfusion Engine (JsonFileLoader) lerá este arquivo
        file_path = os.path.join(self.base_path, "SDN_LicenseConfig.json")
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(config_data, f, indent=4)

        return config_data