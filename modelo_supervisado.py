import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Cargar fuente de datos
df = pd.read_csv("datos_transporte.csv")
print("=== PRIMEROS 5 REGISTROS DEL DATASET ===")
print(df.head(), "\n")

# 2. Preparar variables predictoras (X) y variable objetivo (y)
columnas_categoricas = ["estacion_origen", "estacion_destino", "dia_semana", "clima"]
X = pd.get_dummies(
    df[["estacion_origen", "estacion_destino", "hora_dia", "dia_semana", "clima", "pasajeros_estimados", "tiempo_viaje_min"]],
    columns=columnas_categoricas,
)
y = df["congestion_alta"]

# 3. Dividir en entrenamiento (80%) y prueba (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Entrenar Árbol de Decisión (Aprendizaje Supervisado - Cap. 17 Palma Méndez)
modelo_arbol = DecisionTreeClassifier(criterion="entropy", max_depth=4, random_state=42)
modelo_arbol.fit(X_train, y_train)

# 5. Evaluar resultados
y_pred = modelo_arbol.predict(X_test)
precision = accuracy_score(y_test, y_pred)

print(f"=== EXACTITUD DEL MODELO (ACCURACY): {precision * 100:.2f}% ===\n")
print("=== MATRIZ DE CONFUSION ===")
print(confusion_matrix(y_test, y_pred), "\n")
print("=== REPORTE DE CLASIFICACION ===")
print(classification_report(y_test, y_pred, target_names=["Normal (0)", "Congestion Alta (1)"]))

# 6. Mostrar reglas de decisión extraídas por el árbol
print("=== REGLAS DEL ARBOL DE DECISION ===")
reglas = export_text(modelo_arbol, feature_names=list(X.columns))
print(reglas)

# 7. Predicción de ejemplo para un nuevo trayecto
nuevo_viaje = pd.DataFrame([{
    "estacion_origen": "Portal Sur",
    "estacion_destino": "Héroes",
    "hora_dia": 7,
    "dia_semana": "Lunes",
    "clima": "Lluvia_Fuerte",
    "pasajeros_estimados": 210,
    "tiempo_viaje_min": 42.5,
}])

nuevo_viaje_codificado = pd.get_dummies(nuevo_viaje, columns=columnas_categoricas)
nuevo_viaje_codificado = nuevo_viaje_codificado.reindex(columns=X.columns, fill_value=0)

prediccion = modelo_arbol.predict(nuevo_viaje_codificado)[0]
estado = "CONGESTION ALTA (1)" if prediccion == 1 else "TRAFICO NORMAL (0)"
print(f"=== PREDICCION NUEVO VIAJE (Portal Sur -> Héroes, 7:00 AM, Lluvia Fuerte) ===")
print(f"Resultado estimado: {estado}")