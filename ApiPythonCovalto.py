import requests
import time

def test_rick_and_morty_api():
    url = "https://rickandmortyapi.com/api/character/?status=alive"
    
    start_time = time.time()
    response = requests.get(url)
    end_time = time.time()
    
    response_time = round((end_time - start_time) * 1000, 2)
    status_code = response.status_code

# 2. Validacion de tiempo de respuesta del Api 
    print(f"RESULTADOS DE LA PRUEBA")
    print(f"Tiempo de respuesta: {response_time} ms")
    print(f"Status Code: {status_code}")

# 3. Validacion de Status segun solcitud
    if status_code == 200:
        data = response.json()
        characters = data.get('results', [])

        for char in characters[:20]:
            print(f"\nValidando a: {char['name']}")
            
            estado = char['status']
            if estado == "Alive":
                print(f"Estado: CORRECTO (Vivo)")
            else:
                print(f"Error: Se esperaba Alive y se obtuvo {estado}")

            # 4. Validación de tipos de datos en el response
            # Verificamos que el ID sea entero y el nombre sea un String

            # Datos Básicos
            id_valido = isinstance(char['id'], int)
            name_valido = isinstance(char['name'], str)
            status_valido = isinstance(char['status'], str)
            species_valido = isinstance(char['species'], str)
            type_valido = isinstance(char['type'], str)
            gender_valido = isinstance(char['gender'], str)

            # Objetos (Diccionarios en Python)
            origin_valido = isinstance(char['origin'], dict)
            location_valido = isinstance(char['location'], dict)

            # URLs y Listas
            image_valida = isinstance(char['image'], str)
            episode_valido = isinstance(char['episode'], list)
            url_valida = isinstance(char['url'], str)
            created_valido = isinstance(char['created'], str)
            
            print(f"1. ID (int): {id_valido}")
            print(f"2. Name (string): {name_valido}")
            print(f"3. Status (string): {status_valido}")
            print(f"4. Species (string): {species_valido}")
            print(f"5. Type (string): {type_valido}")
            print(f"6. Gender (string): {gender_valido}")
            print(f"7. Origin (object/dict): {origin_valido}")
            print(f"8. Location (object/dict): {location_valido}")
            print(f"9. Image (string/url): {image_valida}")
            print(f"10. Episode (array/list): {episode_valido}")
            print(f"11. URL (string/url): {url_valida}")
            print(f"12. Created (string): {created_valido}")
            print("-" * 20)
    else:

        print(f"Error al consumir la API. Status: {status_code}")

if __name__ == "__main__":
    test_rick_and_morty_api()