import json
import requests

# Leer el archivo de texto externo y procesar las entidades
archivo = 'entidades.txt'
with open(archivo, 'r') as file:
    contenido = file.read()

lineas = contenido.split('######')

# Procesar cada entidad y convertirla a formato JSON
entidades = []
for entidad_texto in lineas:
    entidad_texto = entidad_texto.strip()  # Eliminar espacios al principio y al final
    if entidad_texto:  # Evitar líneas en blanco
        entidad_json = json.loads(entidad_texto)
        entidades.append(entidad_json)

# URL donde se enviarán las entidades
ip = input("Introduzca la direccion IP: ")
puerto = input("Introduzca el puerto de conexion: ")
url_destino = "http://" + ip + ":" + puerto + "/v2/entities"

# Función para enviar las entidades mediante POST
def enviar_entidades(url, entidades):
    for entidad in entidades:
        try:
            response = requests.post(url, json=entidad)
            if response.status_code == 201:
                print(f"Entidad {entidad['id']} creada correctamente.")
            elif response.status_code != 422:  # Omitir impresión si el código de estado es 422
                print(f"Error al crear la entidad {entidad['id']}. Código de estado: {response.status_code}")
        except requests.RequestException as e:
            print(f"Error en la solicitud POST: {e}")

# Llamar a la función para enviar las entidades
enviar_entidades(url_destino, entidades)
