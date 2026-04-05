import json
from pathlib import Path

DB_PATH = Path("database/db.json")


class ClienteRepository:

    def _load(self):
        with open(DB_PATH, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(DB_PATH, "w") as f:
            json.dump(data, f, indent=4)

    def listar_clientes(self):
        data = self._load()
        return data["clientes"]

    def salvar_cliente(self, cliente_dict):
        data = self._load()
        data["clientes"].append(cliente_dict)
        self._save(data)