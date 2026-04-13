import requests

BASE_URL = "http://127.0.0.1:8000"

def prueba_get():
    r = requests.get(f"{BASE_URL}/libros")
    print(r.json())
    print("status:", r.status_code)

def prueba_error():
    r = requests.get(f"{BASE_URL}/libros-validado/99")

    if r.status_code == 404:
        detail = r.json()["detail"]
        print("ID:", detail["id"])
        print("Mensaje:", detail["mensaje"])
        print("Sugerencia:", detail["sugerencia"])
    else:
        print(r.json())

def prueba_post_params():
    r = requests.post(
        f"{BASE_URL}/agregar-libro",
        params={
            "titulo": "Nuevo libro",
            "autor": "Autor prueba"
        }
    )

    print(r.json())
    print("status:", r.status_code)

def prueba_post_json():
    r = requests.post(
        f"{BASE_URL}/libros-body",
        json={
            "titulo": "Python Avanzado",
            "autor": "Randy",
            "paginas": 250
        }
    )

    print(r.json())
    print("status:", r.status_code)
    print("content-type:", r.headers.get("content-type"))
    print("text:", r.text)

if __name__ == "__main__":
    prueba_get()
    prueba_error()
    prueba_post_params()
    prueba_post_json()
