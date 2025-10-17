import folium
import random
import time
import requests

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
                entidad['lat']['value'] += random.uniform(-0.0005, 0.0005)
                entidad['lon']['value'] += random.uniform(-0.0005, 0.0005)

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

def generar_entidades_en_mapa(centro_mapa, entidades):
    entidades_en_mapa = {}

    # Definir entidades con posiciones aleatorias alrededor del centro
    for entidad_id in entidades:
        try:
            lat = centro_mapa[0] + random.uniform(-0.001, 0.001)
            lon = centro_mapa[1] + random.uniform(-0.001, 0.001)
            entidades_en_mapa[entidad_id] = {'lat': lat, 'lon': lon}

        except Exception as e:
            print(f"Error al generar la entidad '{entidad_id}': {e}")

    return entidades_en_mapa

def actualizar_posiciones_en_mapa(url_servidor, entidades_en_mapa):
    for entidad_id, posicion in entidades_en_mapa.items():
        try:
            if entidad_id in entidades_en_mapa:
                # Construir el diccionario con las coordenadas a actualizar
                atributos_actualizar = {'lat': {'value': posicion['lat']}, 'lon': {'value': posicion['lon']}}

            
                # Enviar la entidad actualizada utilizando PATCH
                response = requests.patch(f"{url_servidor}/{entidad_id}/attrs", json=atributos_actualizar)

                if response.status_code == 204:
                    print(f"Atributos de la entidad '{entidad_id}' actualizados correctamente.")
                else:
                    print(f"Error al actualizar la entidad '{entidad_id}'. Código de estado: {response.status_code}")
                    print(f"Respuesta: {response.text}")

        except requests.exceptions.RequestException as e:
            print(f"Error en la solicitud para la entidad '{entidad_id}': {e}")
            
def mostrar_mapa_con_entidades(url_servidor, entidades_a_mostrar):
    # Crear un mapa centrado en el primer punto de las entidades
    mapa = folium.Map(location=[entidades_a_mostrar[0]['lat']['value'], entidades_a_mostrar[0]['lon']['value']], zoom_start=16)

    # Mostrar entidades en el mapa
    for entidad in entidades_a_mostrar:
        lat = entidad['lat']['value']
        lon = entidad['lon']['value']
        entidad_id = entidad['id']

        # Agregar marcadores al mapa
        if entidad['id'] == 'sensor1':
            atributo1 = entidad['temperatura']['value']
            atributo2 = entidad['humedad']['value']
            folium.Marker([lat, lon], tooltip = entidad_id, popup = (atributo1,atributo2)).add_to(mapa)
                
        elif entidad['id'] == 'sensor2':
            atributo = entidad['agua']['value']
            folium.Marker([lat, lon], tooltip = entidad_id, popup = atributo).add_to(mapa)
            
        elif entidad['id'] == 'sensor3':
            atributo = entidad['co2']['value']
            folium.Marker([lat, lon], tooltip = entidad_id, popup = atributo).add_to(mapa)
            
        elif entidad['id'] == 'alarma':
            atributo = entidad['intrusiones']['value']
            folium.Marker([lat, lon], tooltip = entidad_id, popup = atributo).add_to(mapa)
            
        elif entidad['id'] in ['iden', 'puertas']:
            atributo = entidad['estado']['value']
            folium.Marker([lat, lon], tooltip = entidad_id, popup = atributo).add_to(mapa)
            
        elif entidad['id'] == 'disp':
            atributo = entidad['sensor']['value']
            folium.Marker([lat, lon], tooltip = entidad_id, popup = atributo).add_to(mapa)
            
        else:
            atributo1 = entidad['lat']['value']
            atributo2 = entidad['lon']['value']
            folium.Marker([lat, lon], tooltip = entidad_id, popup = (atributo1,atributo2)).add_to(mapa)

    # Guardar el mapa como un archivo HTML
    mapa.save('mapa_entidades.html')

if __name__ == "__main__":
    # URL del servidor FIWARE y las entidades a modificar
    ip = input("Introduzca la dirección IP: ")
    puerto = input("Introduzca el puerto de conexion: ")
    url_servidor = "http://" + ip + ":" + puerto + "/v2/entities"
    entidades_a_modificar = ["collar", "dron", "sensor1", "sensor2", "sensor3",
                             "alarma", "iden", "puertas", "disp", "monitor",
                             "sonido", "salud", "energia", "peso", "gestion"]

    # Introducir el centro del mapa
    mapa = input("¿Desea introducir el centro del mapa? (si/no):")
    if mapa == 'si':
        centro_mapa = [float(input("Introduzca la latitud del centro del mapa: ")),
                       float(input("Introduzca la longitud del centro del mapa: "))]
    else:
        centro_mapa = [39.56235375024148, -0.4935855536064673]
        
    # Generar entidades en el mapa alrededor del centro
    entidades_en_mapa = generar_entidades_en_mapa(centro_mapa, entidades_a_modificar)

    # Actualizar posiciones de entidades en el mapa
    actualizar_posiciones_en_mapa(url_servidor, entidades_en_mapa)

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

        # Mostrar el mapa con las entidades
        mostrar_mapa_con_entidades(url_servidor, entidades_actuales)

        # Esperar 2 segundos antes de la próxima actualización
        time.sleep(2)