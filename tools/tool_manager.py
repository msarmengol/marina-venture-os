from tools.datetime_tool import get_current_time


class ToolManager:
    def handle(self, user_input: str) -> str | None:
        user_input_lower = user_input.lower()

        if "qué hora" in user_input_lower or "que hora" in user_input_lower:
            current_time = get_current_time()
            return f"La fecha y hora actuales son: {current_time}"

        return None