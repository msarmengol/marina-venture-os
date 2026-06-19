import json
import os
from pathlib import Path
from openai import OpenAI
from tools.tool_manager import ToolManager
from tools.logger import log

class ChiefOfStaffAgent:
    def __init__(
        self,
        prompt_path: str = "prompts/chief_of_staff.txt",
        memory_path: str = "memory/conversation.json",
        profile_path: str = "memory/profile.json",
        projects_path: str = "memory/projects.json",
        decisions_path: str = "memory/decisions.json",
    ):
        
        self.model = os.environ["OPENAI_MODEL"]
        log(f"OPENAI MODEL: {self.model}")

        self.client = OpenAI()
        self.system_prompt = self._load_prompt(prompt_path)
        self.memory_path = Path(memory_path)
        self.conversation_history = self._load_memory()
        self.profile = self._load_json(profile_path, {})
        self.projects = self._load_json(projects_path, [])
        self.decisions = self._load_json(decisions_path, [])
        self.tool_manager = ToolManager()

    def _load_json(self, file_path: str, default_value):
        path = Path(file_path)

        if not path.exists():
            print(f"[Memory] Archivo no encontrado: {file_path}")
            return default_value

        if path.stat().st_size == 0:
            print(f"[Memory] Archivo vacío: {file_path}")
            return default_value

        try:
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)

        except json.JSONDecodeError:
            print(f"[Memory] JSON inválido o corrupto: {file_path}")
            return default_value
                
    def _load_prompt(self, prompt_path: str) -> str:
        with open(prompt_path, "r", encoding="utf-8") as file:
            return file.read()

    def _load_memory(self) -> list:
        if not self.memory_path.exists():
            return []

        if self.memory_path.stat().st_size == 0:
            return []

        try:
            with open(self.memory_path, "r", encoding="utf-8") as file:
                return json.load(file)

        except json.JSONDecodeError:
            print("Aviso: la memoria estaba vacía o corrupta. Se inicia memoria nueva.")
            return []

    def _save_memory(self) -> None:
        self.memory_path.parent.mkdir(parents=True, exist_ok=True)

        with open(self.memory_path, "w", encoding="utf-8") as file:
            json.dump(
                self.conversation_history,
                file,
                ensure_ascii=False,
                indent=2,
            )

    def respond(self, user_input: str) -> str:
        self.conversation_history.append(
            {"role": "user", "content": user_input}
        )

        try:
            tool_response = self.tool_manager.handle(user_input)

        except Exception as error:
            log(f"TOOLMANAGER ERROR: {error}")
            print(f"[ToolManager] Error: {error}")
            tool_response = None

        if tool_response is not None and not isinstance(tool_response, str):
            print(
                f"[ToolManager] Respuesta inválida: "
                f"{type(tool_response).__name__}"
            )
            tool_response = None

        if tool_response:
            self.conversation_history.append(
                {"role": "assistant", "content": tool_response}
            )

            self._save_memory()
            return tool_response

        structured_memory = f"""
        MEMORIA ESTRUCTURADA PERMANENTE:
        Estos datos proceden de archivos JSON curados manualmente.
        Si un dato no aparece aquí, no digas que está en memoria permanente.

        PERFIL PERMANENTE:
        {json.dumps(self.profile, ensure_ascii=False, indent=2)}

        PROYECTOS:
        {json.dumps(self.projects, ensure_ascii=False, indent=2)}

        DECISIONES:
        {json.dumps(self.decisions, ensure_ascii=False, indent=2)}

        CONVERSACIÓN RECIENTE:
        La conversación reciente puede contener datos mencionados antes, pero no equivale a memoria permanente.
        """
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "system", "content": structured_memory},
            {
                "role": "system",
                "content": "A continuación se incluye conversación reciente. No la confundas con memoria permanente."
            },
        ]

        recent_history = self.conversation_history[-10:]
        messages.extend(recent_history)

        try:
            response = self.client.responses.create(
                model=self.model,
                input=messages,
            )

            answer = response.output_text

            if not answer:
                answer = "He recibido una respuesta vacía del modelo. Inténtalo de nuevo."

        except Exception as error:
            log(f"OPENAI ERROR: {error}")
            print(f"[OpenAI] Error en la llamada al modelo: {error}")
            answer = "Ahora mismo no puedo conectar correctamente con el modelo. Revisa la conexión o la API key."

        self.conversation_history.append(
            {"role": "assistant", "content": answer}
        )

        self._save_memory()

        return answer