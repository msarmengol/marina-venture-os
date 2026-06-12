from dotenv import load_dotenv
from agents.chief_of_staff import ChiefOfStaffAgent


load_dotenv()

agent = ChiefOfStaffAgent()

print("Marina Venture OS iniciado. Escribe 'salir' para terminar.")

while True:
    user_input = input("\nMarina > ").strip()

    if not user_input:
        print("Agente > No he recibido ningún mensaje.")
        continue

    if user_input.lower() in ["salir", "exit", "quit"]:
        print("Agente > Hasta la próxima, Marina.")
        break

    print("\nAgente >")
    print(agent.respond(user_input))
    