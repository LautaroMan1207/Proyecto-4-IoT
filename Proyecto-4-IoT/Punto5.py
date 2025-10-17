import requests
import json
import random
import time

def modificar_entidades(url, entidades):
    for entidad in entidades:
        try:
            # Simular un cambio en el atributo de temperatura y humedad para el sensor1
            if entidad['id'] == 'sensor1':
                entidad['temperatura']['value'] += random.uniform(-2.0, 2.0)
                entidad['humedad']['value'] += random.uniform(-2.0, 2.0)
                
            # Simular un cambio en el atributo de agua para el sensor2
            if entidad['id'] == 'sensor2':
                cambio_agua = random.uniform(-2.0, 2.0)
                # Verificar que el valor de 'agua' no sea menor que 0
                entidad['agua']['value'] = max(0, entidad['agua']['value'] + cambio_agua)

                
            # Simular un cambio en el atributo de co2 para el sensor3
            if entidad['id'] == 'sensor3':
                entidad['co2']['value'] += random.uniform(-2.0, 2.0)
                
            # Simular un cambio en el atributo de intrusiones para la alarma
            if entidad['id'] == 'alarma':
                entidad['intrusiones']['value'] += int(random.uniform(0,2))
                
            # Simular un cambio en el atributo de estado para el identificador y las puertas
            if entidad['id'] in ['iden', 'puertas']:
                entidad['estado']['value'] = random.choice([True, False])
                
            # Simular un cambio en el atributo de sensor para el dispositivo
            if entidad['id'] == 'disp':
                entidad['sensor']['value'] = random.choice([True, False])

            # Simular el movimiento de las entidades moviles cambiando latitud y longitud
            if entidad['id'] in ['collar', 'dron', "monitor", "sonido", "salud", "energia", "peso", "gestion"]:
                entidad['lat']['value'] += random.uniform(-0.01, 0.01)
                entidad['lon']['value'] += random.uniform(-0.01, 0.01)

            # Construir un diccionario solo con los atributos que se deben actualizar
            atributos_actualizar = {key: value for key, value in entidad.items() if key not in ['id', 'type']}

            # Enviar la entidad actualizada utilizando PATCH
            response = requests.patch(f"{url}/{entidad['id']}/attrs", json=atributos_actualizar)

            if response.status_code == 204:
                print(f"Atributos de la entidad '{entidad['id']}' actualizados correctamente.")
            else:
                print(f"Error al actualizar la entidad '{entidad['id']}'. Código de estado: {response.status_code}")
                print(f"Respuesta: {response.text}")

        except requests.exceptions.RequestException as e:
            print(f"Error en la solicitud para la entidad '{entidad['id']}': {e}")

if __name__ == "__main__":
    # URL del servidor FIWARE y las entidades a modificar
    ip = input("Introduzca la dirección IP: ")
    puerto = input("Introduzca el puerto de conexion: ")
    url_servidor = "http://" + ip + ":" + puerto + "/v2/entities"
    entidades_a_modificar = ["collar", "dron", "sensor1", "sensor2", "sensor3",
                             "alarma", "iden", "puertas", "disp", "monitor",
                             "sonido", "salud", "energia", "peso", "gestion"]

    while True:
        # Obtener las entidades actuales
        entidades_actuales = []
        for entidad_id in entidades_a_modificar:
            response = requests.get(f"{url_servidor}/{entidad_id}")
            if response.status_code == 200:
                entidad_actual = response.json()
                entidades_actuales.append(entidad_actual)
            else:
                print(f"Error al obtener la entidad '{entidad_id}'. Código de estado: {response.status_code}")

        # Llamar a la función para modificar las entidades
        modificar_entidades(url_servidor, entidades_actuales)

        # Esperar 5 segundos antes de la próxima actualización
        time.sleep(1)
