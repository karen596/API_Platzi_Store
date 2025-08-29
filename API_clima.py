import requests 
# Ciudad para consultar el clima 
print("Consulta del clima")
ciudad = input("Ingresa el nombre de la ciudad: ")
print("Ingrese el API key")
API_KEY = input("API Key:")

# URL de la API con la ciudad y la API Key 
url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric"

#Realizar la petición  GET a la API
response = requests.get(url)

#Verificar si la respuesta fue exitosa
if response.status_code == 200:
    datos = response.json() # Convertir la respuesta a formato JSON
    
    #Extraer datos relevantes
    temperatura = datos["main"]["temp"]
    humedad = datos["main"]["humidity"]
    descripcion = datos["weather"][0]["description"]
    
    #Imprimir la información del clima
    print(f"⭐ clima en {ciudad}⭐:")
    print(f"🌦️ Temperatura🌦️: {temperatura}°C")
    print(f"🌤️ Humedad🌤️: {humedad}%")
    print(f"📜 Descripción📜: {descripcion.capitalize()}")
else:
    print("Error al obtener datos. Verifica la API Key y la ciudad ingresada.")