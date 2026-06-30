import requests

try:
    response = requests.get('https://jsonplaceholder.typicode.com/posts')
    response.raise_for_status()  # Esto lanzará un error si la respuesta no es exitosa
    posts = response.json()
    print("--- Posts del usuario con ID 3 ---")
#lógica de filtrado
    for post in posts:
        if post['userId'] == 3:  # Verificamos si el userId es igual a 3
            print(f"Título: {post['title']}")
            print(f"Cuerpo: {post['body']}")
            print("-" * 20)
except requests.exceptions.RequestException as e:
    print(f"Error al realizar la solicitud: {e}")
except Exception as e:
    print(f"Ocurrió un error: {e}")