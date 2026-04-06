# SuperFresh Demand Prediction

Proyecto de predicción de demanda para la cadena de supermercados **SuperFresh**, desarrollado como trabajo de la asignatura **Sistemas de Big Data**.

El objetivo del proyecto es analizar datos históricos de ventas y generar predicciones sobre la demanda futura de productos, con el fin de mejorar la gestión de inventario y facilitar la toma de decisiones.

---

## Tecnologías utilizadas

- Python
- Pandas
- Scikit-learn
- PostgreSQL
- FastAPI
- Power BI

---

## Estructura del proyecto

```bash
superfresh-demand-prediction/
│
├── app/
│   ├── __init__.py
│   ├── api.py
│   ├── config.py
│   ├── predict.py
│   ├── preprocess.py
│   ├── train.py
│   ├── load_to_postgres.py
│   ├── save_predictions_to_postgres.py
│   └── export_for_powerbi.py
│
├── data/
│   ├── raw/
│   │   └── sales.csv
│   └── processed/
│       ├── sales_clean.csv
│       └── powerbi_predictions.csv
│
├── models/
│   └── random_forest_model.pkl
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Funcionalidades

- Carga de datos históricos desde CSV
- Preprocesamiento de datos
- Entrenamiento de un modelo predictivo con Random Forest
- Almacenamiento de datos en PostgreSQL local
- Guardado de predicciones en base de datos
- Exportación de resultados a CSV para Power BI
- API REST con FastAPI para consultar predicciones

---

## Requisitos previos

Antes de ejecutar el proyecto necesitas tener instalado:

- Python 3.10 o superior
- PostgreSQL local
- Power BI Desktop
- Git opcionalmente para subir el proyecto a GitHub

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/superfresh-demand-prediction.git
cd superfresh-demand-prediction
```

### 2. Crear entorno virtual

En Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

En Linux o macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## Configuración de PostgreSQL

Crea una base de datos llamada:

```sql
CREATE DATABASE superfresh;
```

En el fichero `app/config.py` configura la conexión:

```python
from urllib.parse import quote_plus

DB_USER = "postgres"
DB_PASSWORD = quote_plus("postgres")
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "superfresh"

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

MODEL_PATH = "models/random_forest_model.pkl"
RAW_DATA_PATH = "data/raw/sales.csv"
PROCESSED_DATA_PATH = "data/processed/sales_clean.csv"
```

Si tu usuario o contraseña son distintos, cámbialos ahí.

---

## Dataset de entrada

El fichero de entrada debe colocarse en:

```bash
data/raw/sales.csv
```

Formato esperado:

```csv
date,product_id,product_name,units_sold,price,promotion,temperature,rain,month
2025-01-01,1,Leche,120,1.2,0,12,1,1
2025-01-02,1,Leche,135,1.2,1,13,0,1
2025-01-03,1,Leche,128,1.2,0,11,0,1
2025-01-01,2,Refresco,80,2.0,0,12,1,1
2025-01-02,2,Refresco,95,2.0,1,13,0,1
2025-01-03,2,Refresco,100,2.0,0,11,0,1
```

---

## Orden de ejecución

Ejecuta siempre los comandos desde la **raíz del proyecto**.

### 1. Preprocesar datos

```bash
python -m app.preprocess
```

Genera:

```bash
data/processed/sales_clean.csv
```

### 2. Cargar datos en PostgreSQL

```bash
python -m app.load_to_postgres
```

Esto crea las tablas necesarias y carga los datos históricos.

### 3. Entrenar el modelo

```bash
python -m app.train
```

Esto genera el fichero:

```bash
models/random_forest_model.pkl
```

### 4. Guardar predicciones en PostgreSQL

```bash
python -m app.save_predictions_to_postgres
```

### 5. Exportar CSV para Power BI

```bash
python -m app.export_for_powerbi
```

Esto genera:

```bash
data/processed/powerbi_predictions.csv
```

### 6. Lanzar la API

```bash
python main.py
```

La API quedará disponible en:

```bash
http://127.0.0.1:8000
```

Y la documentación automática en:

```bash
http://127.0.0.1:8000/docs
```

---

## Uso en Power BI

Una vez generado el fichero:

```bash
data/processed/powerbi_predictions.csv
```

abre **Power BI Desktop** y sigue estos pasos:

1. Pulsa **Obtener datos**.
2. Selecciona **Texto/CSV**.
3. Abre el fichero `powerbi_predictions.csv`.
4. Carga los datos.
5. Crea visualizaciones como:
   - tarjetas KPI
   - gráfico de líneas de ventas reales vs predichas
   - barras por producto
   - treemap por producto
   - promoción vs ventas
   - temperatura vs ventas

---

## Ejemplo de flujo completo

```bash
python -m app.preprocess
python -m app.load_to_postgres
python -m app.train
python -m app.save_predictions_to_postgres
python -m app.export_for_powerbi
python main.py
```

---

## Posibles problemas comunes

### Error: `No module named 'app'`
Asegúrate de ejecutar los comandos desde la **raíz del proyecto**, no desde dentro de la carpeta `app/`.

### Error: `FileNotFoundError: models/random_forest_model.pkl`
Significa que no has entrenado aún el modelo. Ejecuta primero:

```bash
python -m app.train
```

### Error de conexión a PostgreSQL
Revisa el usuario, contraseña, puerto y nombre de base de datos en `app/config.py`.

---

## Futuras mejoras

- Probar otros modelos como Prophet o ARIMA
- Usar un dataset más amplio y realista
- Escalar el procesamiento con Spark
- Conectar Power BI directamente a la base de datos
- Desplegar la solución en la nube

---

## Autor

Francisco Manuel Pinazo

Proyecto académico para la asignatura **Sistemas de Big Data**.
