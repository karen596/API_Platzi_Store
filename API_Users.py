import requests
base_url = "https://jsonplaceholder.typicode.com"

#Endpoint GET: Consultar Usuarios

response_get = requests.get(f"{base_url}/users")

print("GET USERS")
print("codigo de Estado:", response_get.status_code)
print("Respuesta JSON:", response_get.json())

#Endpoint POST: Crear Usuario

new_user = {
    
    "name": "Karen Quintero",
    "username": "Karenq",
    "email": "karen@gmail.com",
    "id": 11

}
response_post = requests.post(f"{base_url}/users", json=new_user)
print("\nPOST USER")
print("codigo de Estado:", response_post.status_code)
print("Respuesta JSON:", response_post.json())

#Endpoint put: Actualizar Usuario
user_update = {
    "name": "Stefanie Albarracin",
    "username": "Stefaa",
    "email": "Stefanie@gmail.com",
    "id": 1
}
response_put = requests.put(f"{base_url}/users/1", json=user_update)
print("\nPUT USER")
print("codigo de Estado:", response_put.status_code)    
print("Respuesta JSON:", response_put.json())


#Endpoint DELETE: Eliminar Usuario
response_delete = requests.delete(f"{base_url}/users/1")
print("\nDELETE USER")
print("codi go de Estados:", response_delete.status_code)
print("Respuesta JSON:", response_delete.json())
