import csv
import random

estaciones = [
    "Portal Sur",
    "Bosa",
    "Venecia",
    "General Santander",
    "Ricaurte",
    "Jiménez",
    "Calle 45",
    "Calle 76",
    "Héroes",
]

dias_semana = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
climas = ["Despejado", "Lluvia_Leve", "Lluvia_Fuerte"]

random.seed(42)

with open("datos_transporte.csv", mode="w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow([
        "id_viaje",
        "estacion_origen",
        "estacion_destino",
        "hora_dia",
        "dia_semana",
        "clima",
        "pasajeros_estimados",
        "tiempo_viaje_min",
        "congestion_alta",  # Variable objetivo (etiqueta supervisada: 1 = Sí, 0 = No)
    ])

    for i in range(1, 301):
        origen, destino = random.sample(estaciones, 2)
        distancia_estaciones = abs(estaciones.index(origen) - estaciones.index(destino))
        hora = random.randint(5, 22)
        dia = random.choice(dias_semana)
        clima = random.choices(climas, weights=[0.6, 0.25, 0.15])[0]

        es_hora_pico = (6 <= hora <= 8) or (17 <= hora <= 19)
        es_fin_semana = dia in ["Sabado", "Domingo"]

        base_pasajeros = random.randint(40, 110)
        if es_hora_pico and not es_fin_semana:
            base_pasajeros += random.randint(70, 130)
        if origen in ["Portal Sur", "Ricaurte", "Jiménez", "Héroes"]:
            base_pasajeros += random.randint(20, 50)

        tiempo_base = distancia_estaciones * 4.5
        if es_hora_pico and not es_fin_semana:
            tiempo_base += random.uniform(5.0, 12.0)
        if clima == "Lluvia_Fuerte":
            tiempo_base += random.uniform(4.0, 9.0)
        elif clima == "Lluvia_Leve":
            tiempo_base += random.uniform(1.5, 4.0)

        tiempo_viaje = round(tiempo_base, 1)

        # Regla lógica para etiquetar congestión alta (1 = Alta, 0 = Normal)
        congestion = 1 if (base_pasajeros >= 165 or (es_hora_pico and clima != "Despejado" and not es_fin_semana)) else 0

        escritor.writerow([
            i,
            origen,
            destino,
            hora,
            dia,
            clima,
            base_pasajeros,
            tiempo_viaje,
            congestion,
        ])

print("Archivo 'datos_transporte.csv' generado con 300 registros.")