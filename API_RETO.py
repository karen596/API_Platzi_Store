import requests

print("🛩️  RETO: Calcular distancia entre 2 aeropuertos API Airport Gap")

# Solicitar códigos IATA
aeropuerto_origen = input("Ingrese el código IATA del aeropuerto de origen: ").strip().upper()
aeropuerto_destino = input("Ingrese el código IATA del aeropuerto de destino: ").strip().upper()

# URL y datos para POST request (según documentación oficial)
url = "https://airportgap.com/api/airports/distance"
data = {
    "from": aeropuerto_origen,
    "to": aeropuerto_destino
}

print(f"POST: Calcular distancia")
print(f"Codigo de Origen: {aeropuerto_origen}")
print(f"Codigo de Destino: {aeropuerto_destino}")

# Realizar POST request
response = requests.post(url, data=data)

# Verificar si la respuesta fue exitosa
if response.status_code == 200:
    data = response.json()
    
    # Extraer información según la estructura oficial
    from_airport = data["data"]["attributes"]["from_airport"]
    to_airport = data["data"]["attributes"]["to_airport"]
    distance = data["data"]["attributes"]["kilometers"]
    
    print(f"Codigo de Origen: {from_airport['iata']}")
    print(f"Aeropuerto Origen: {from_airport['name']}")
    print(f"Aeropuerto Origen: {from_airport['city']}")  
    print(f"Aeropuerto Origen: {from_airport['country']}")
    
    print(f"Codigo de Destino: {to_airport['iata']}")
    print(f"Aeropuerto Destino: {to_airport['name']}")
    print(f"Aeropuerto Destino: {to_airport['city']}")
    print(f"Aeropuerto Destino: {to_airport['country']}")
    
    print(f"Distancia: {distance:.2f} kilometros")
    
else:
    print("❌ Error al obtener datos. Verifica los códigos IATA.")
    print(f"Código de error: {response.status_code}")