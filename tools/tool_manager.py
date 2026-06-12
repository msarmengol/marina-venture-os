from tools.datetime_tool import get_current_time


class ToolManager:
    def __init__(self):
        self.tools = {
            "datetime": {
                "description": "Obtiene la fecha y hora actual del sistema.",
                "triggers": [
                    "qué hora",
                    "que hora",
                    "fecha actual",
                    "día es hoy",
                    "dia es hoy",
                    "me dices la hora",
                    "me puedes decir la hora",
                    "decirme la hora",
                    "dime la hora",
                    "puedes decirme la hora",
                ],
                "function": self._handle_datetime,
            }
        }

    def handle(self, user_input: str) -> str | None:
        print("[ToolManager] Analizando entrada...")

        user_input_lower = user_input.lower().strip()
        print(f"[ToolManager] Input normalizado: {user_input_lower}")

        for tool_name, tool_config in self.tools.items():
            print(f"[ToolManager] Revisando tool: {tool_name}")

            for trigger in tool_config["triggers"]:
                if trigger in user_input_lower:
                    print(f"[ToolManager] Trigger detectado: '{trigger}' -> {tool_name}")
                    result = tool_config["function"]()
                    print(f"[ToolManager] Resultado obtenido desde {tool_name}")
                    return result

        print("[ToolManager] No se encontró ningún trigger.")
        return None

    def _handle_datetime(self) -> str:
        current_time = get_current_time()
        return f"La fecha y hora actuales son: {current_time}"

    def list_tools(self) -> list[dict]:
        return [
            {
                "name": tool_name,
                "description": tool_config["description"],
                "triggers": tool_config["triggers"],
            }
            for tool_name, tool_config in self.tools.items()
        ]