from dotenv import load_dotenv
from agents.chief_of_staff import ChiefOfStaffAgent


load_dotenv()

agent = ChiefOfStaffAgent()

print("Marina Venture OS iniciado. Escribe 'salir' para terminar.")

while True:
    user_input = input("\nMarina > ")
    
    if not user_input.strip():
        continue

    if user_input.lower() == "salir":
        print("Agente > Hasta la próxima, Marina.")
        break

    print("\nAgente >")
    print(agent.respond(user_input))
    