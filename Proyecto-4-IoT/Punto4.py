import requests
import json

def actualizar_entidad(url, entidad_id, atributo, nuevo_valor):
    try:
        # Obtener la entidad actual
        response = requests.get(f"{url}/{entidad_id}")
        if response.status_code == 200:
            entidad_actual = response.json()

            # Actualizar solo el valor del atributo específico
            entidad_actual[atributo]["value"] = nuevo_valor

            # Enviar la entidad actualizada utilizando PATCH
            response = requests.patch(f"{url}/{entidad_id}/attrs", json={atributo: entidad_actual[atributo]})

            if response.status_code == 204:
                print(f"Atributo '{atributo}' actualizado correctamente: {entidad_actual[atributo]}")
            else:
                print(f"Error al actualizar el atributo. Código de estado: {response.status_code}")
        else:
            print(f"Error al obtener la entidad. Código de estado: {response.status_code}")
    except requests.RequestException as e:
        print(f"Error en la solicitud: {e}")

if __name__ == "__main__":
    # URL del servidor FIWARE y la entidad a actualizar
    ip = input("Introduzca la direccion IP: ")
    puerto = input("Introduzca el puerto de conexion: ")
    url_servidor = "http://" + ip + ":" + puerto + "/v2/entities"
    
    response = requests.get(f"{url_servidor}/?attrs=id")
    
    if response.status_code == 200:
            entidad_actual = response.json()
            print(f"Entidades: {entidad_actual}")
    
    entidad_id = input("Ingrese el identificador de la entidad a actualizar: ")
    
    response = requests.get(f"{url_servidor}/{entidad_id}/attrs")

    
    if response.status_code == 200:
            entidad_actual = response.json()
            print(f"Entidad actual: {entidad_actual}")

    # Atributo y nuevo valor desde la línea de comandos
    atributo = input("Ingrese el nombre del atributo a actualizar: ")
    nuevo_valor = int(input("Ingrese el nuevo valor para el atributo: "))

    # Llamar a la función para actualizar la entidad
    actualizar_entidad(url_servidor, entidad_id, atributo, nuevo_valor)

