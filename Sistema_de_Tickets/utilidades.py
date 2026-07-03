import json, os 
RUTA_JSON = os.path.join(os.path.dirname(__file__), "tickets.json")
                         


def cargar_tickets():

    try:
        with open(RUTA_JSON, "r", encoding="UTF-8") as archivo:
            return json.load(archivo)

    except FileNotFoundError:
        return {}


def guardar_tickets(tickets):

    with open(RUTA_JSON, "w", encoding="UTF-8") as archivo:
        json.dump(tickets, archivo, indent=4, ensure_ascii=False)
    