import requests
import json

# Leer el archivo de texto externo y procesar las entidades
archivo = 'Entidades.txt'
with open(archivo, 'r') as file:
    lineas = file.read().split('#' + '-'*17 + '#')  

# Procesar cada entidad y convertirla a formato JSON
entidades = []
for entidad_texto in lineas:
    if entidad_texto.strip():  # Evitar líneas en blanco
        entidad_json = json.loads(entidad_texto)
        entidades.append(entidad_json)

# URL donde se eliminarán las entidades
ip = input("Introduzca la direccion IP: ")
puerto = input("Introduzca el puerto de conexion: ")
url_destino = "http://" + ip + ":" + puerto + "/v2/entities"

# Función para eliminar las entidades mediante DELETE
def eliminar_entidades(url, entidades):
    for entidad in entidades:
        try:
            entidad_id = entidad.get('id', '')
            if entidad_id:
                delete_url = f"{url}/{entidad_id}"
                response = requests.delete(delete_url)
                if response.status_code == 204:
                    print(f"Entidad {entidad_id} eliminada correctamente.")
                elif response.status_code != 404:  # Omitir impresión si el código de estado es 404 (no encontrada)
                    print(f"Error al eliminar la entidad {entidad_id}. Código de estado: {response.status_code}")
        except requests.RequestException as e:
            print(f"Error en la solicitud DELETE: {e}")

# Llamar a la función para eliminar las entidades
eliminar_entidades(url_destino, entidades)