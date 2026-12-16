import kagglehub, glob, sqlite3
import pandas as pd

# 1. Traer los datos
ruta = kagglehub.dataset_download("rohitgrewal/airlines-flights-data")
df = pd.read_csv(glob.glob(ruta + "/*.csv")[0])

# 2. Limpiarlos
df = df.drop(columns=["index"], errors="ignore")
print("Filas:", len(df))
print("Nulos:", df.isnull().sum().sum())
print("Duplicados:", df.duplicated().sum())
df = df.drop_duplicates()

# 3. Guardarlos en una base de datos
con = sqlite3.connect("vuelos.db")
df.to_sql("vuelos", con, if_exists="replace", index=False)

# 4. Comparar precios con SQL
resumen = pd.read_sql("""
SELECT source_city, destination_city, class, airline,
       ROUND(AVG(price)) AS precio_promedio
FROM vuelos
GROUP BY source_city, destination_city, class, airline
""", con)

anticipacion = pd.read_sql("""
SELECT class, airline, days_left, ROUND(AVG(price)) AS precio_promedio
FROM vuelos
GROUP BY class, airline, days_left
""", con)

# 5. Crear los archivos para los gráficos
resumen.to_csv("resumen.csv", index=False)
anticipacion.to_csv("anticipacion.csv", index=False)
print(resumen.head(20))