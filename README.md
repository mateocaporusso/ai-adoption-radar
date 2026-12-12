
# AI Adoption Radar

**An end-to-end Data Engineering project to analyze adoption signals across open-source AI technologies.**

Author: Mateo

## Project Overview

AI Adoption Radar is a Data Engineering project designed to explore adoption signals across open-source AI technologies using data from independent public sources.

The project collects, transforms, validates, and aggregates data from three platforms:

- Hugging Face
- GitHub
- PyPI

The goal is to build a structured data pipeline that helps compare activity and visibility across AI-related models, repositories, and Python packages.

These metrics provide adoption signals, but they do not independently prove production usage or the number of active users.

## Data Sources

### 1. Hugging Face

Source: Hugging Face Hub API

Data collected:
- Model ID
- Downloads
- Likes
- Pipeline category
- Library
- Creation date
- Tags

### 2. GitHub

Source: GitHub REST API

Data collected:
- Repository name
- Stars
- Forks
- Open issues
- Programming language
- Topics
- Creation and update dates

### 3. PyPI

Source: PyPI Stats API

Data collected:
- Package name
- Daily downloads
- Observation date
- Download category

The project uses the `with_mirrors` download category.

## Data Architecture

The pipeline follows the Medallion Architecture:

### Bronze Layer
Raw data collected from the source APIs and stored in JSON format.

### Silver Layer
Cleaned, structured, and validated data stored in Parquet format.

### Gold Layer
Aggregated datasets prepared for analytical queries and reporting.

## Technology Stack

- Python
- Pandas
- Requests
- PyArrow
- SQL
- PostgreSQL (integration prepared)
- JSON
- Parquet
- Git and GitHub

## Project Structure

```text
ai-adoption-radar/
├── config/
│   └── sources.json
├── src/
│   ├── ingest/
│   ├── transform/
│   └── load/
│       └── postgres.py
├── sql/
│   └── queries/
│       ├── 01_create_tables.sql
│       ├── 02_load_gold_data.sql
│       └── 03_analytical_queries.sql
├── scripts/
│   ├── check.py
│   └── validate_*.py
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── docs/
├── tests/
├── requirements.txt
└── README.md
```

## Data Pipeline

The project includes the following processing stages:

1. Extract data from public APIs.
2. Store raw responses in the Bronze layer.
3. Transform and clean datasets into the Silver layer.
4. Aggregate metrics into the Gold layer.
5. Validate data quality across processing stages.
6. Prepare Gold datasets for PostgreSQL loading.

## Data Quality

The project includes validation scripts to check:

- Missing values
- Duplicate records
- Negative metrics
- Expected record counts
- Consistency between Silver and Gold datasets
- Aggregation accuracy

A total of 45 validation checks have passed across the three data sources and their Gold datasets.

## PostgreSQL Integration

The PostgreSQL integration has been prepared but has not yet been executed against a live database.

The repository includes:

- PostgreSQL table definitions.
- Parameterized SQL load statements.
- Analytical SQL queries.
- A Python loader to read Gold Parquet datasets and prepare database inserts.

The loader is designed to use environment variables for database credentials rather than storing sensitive information in the source code.

A real database connection and data load are still pending.

## Analytical Queries

The SQL queries cover:

- Top Hugging Face model categories by total downloads.
- GitHub programming languages ranked by repository stars.
- PyPI packages ranked by total downloads.
- Average daily package downloads.
- Average model likes by category.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/mateocaporusso/ai-adoption-radar.git
cd ai-adoption-radar
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the ingestion scripts

```bash
python src/ingest/huggingface.py
python src/ingest/github.py
python src/ingest/pypi.py
```

### 6. Run the transformation scripts

```bash
python src/transform/huggingface.py
python src/transform/github.py
python src/transform/pypi.py
```

### 7. Generate Gold datasets

```bash
python src/transform/gold_huggingface.py
python src/transform/gold_github.py
python src/transform/gold_pypi.py
```

### 8. Run data quality validations

```bash
python scripts/validate_huggingface.py
python scripts/validate_github.py
python scripts/validate_pypi.py
python scripts/validate_gold_huggingface.py
python scripts/validate_gold_github.py
python scripts/validate_gold_pypi.py
```

## Current Status

| Component | Status |
|---|---|
| Hugging Face ingestion | Completed |
| GitHub ingestion | Completed |
| PyPI ingestion | Completed |
| Bronze layer | Completed |
| Silver layer | Completed |
| Gold layer | Completed |
| Data quality validations | 45 checks passed |
| PostgreSQL schema | Prepared |
| SQL analytical queries | Prepared |
| Python PostgreSQL loader | Prepared |
| Live PostgreSQL integration | Pending |
| Scheduled orchestration | Pending |

## Limitations

- Downloads do not represent unique users or confirmed production usage.
- GitHub stars and forks are popularity signals, not direct measures of software usage.
- The sources have different levels of granularity and should not be joined without an explicit technology mapping strategy.
- Pipeline execution is currently manual.
- PostgreSQL integration has not yet been tested against a live database.

## Future Improvements

- Execute and validate the PostgreSQL integration.
- Implement scheduled pipeline execution.
- Develop analytical dashboards.
- Build an explicit technology mapping registry across data sources.
- Expand the number of tracked AI technologies.

---

# Radar de Adopción de IA

**Un proyecto integral de Ingeniería de Datos para analizar señales de adopción de tecnologías de inteligencia artificial de código abierto.**

Autor: Mateo

## Descripción del Proyecto

AI Adoption Radar es un proyecto de Ingeniería de Datos diseñado para explorar señales de adopción de tecnologías de inteligencia artificial de código abierto mediante información de fuentes públicas independientes.

El proyecto recopila, transforma, valida y agrega datos de tres plataformas:

- Hugging Face
- GitHub
- PyPI

El objetivo es construir un pipeline de datos estructurado que permita comparar actividad y visibilidad entre modelos de IA, repositorios y paquetes de Python.

Estas métricas representan señales de adopción, pero no demuestran por sí solas el uso en producción ni la cantidad de usuarios activos.

## Fuentes de Datos

### 1. Hugging Face

Fuente: Hugging Face Hub API

Datos recopilados:
- Identificador del modelo
- Descargas
- Likes
- Categoría del modelo
- Librería
- Fecha de creación
- Etiquetas

### 2. GitHub

Fuente: GitHub REST API

Datos recopilados:
- Nombre del repositorio
- Estrellas
- Forks
- Issues abiertos
- Lenguaje de programación
- Tópicos
- Fechas de creación y actualización

### 3. PyPI

Fuente: PyPI Stats API

Datos recopilados:
- Nombre del paquete
- Descargas diarias
- Fecha de observación
- Categoría de descargas

El proyecto utiliza la categoría de descargas `with_mirrors`.

## Arquitectura de Datos

El pipeline sigue la arquitectura Medallion:

### Bronze
Datos originales recopilados de las APIs y almacenados en formato JSON.

### Silver
Datos limpios, estructurados y validados, almacenados en formato Parquet.

### Gold
Conjuntos de datos agregados y preparados para consultas analíticas e informes.

## Tecnologías Utilizadas

- Python
- Pandas
- Requests
- PyArrow
- SQL
- PostgreSQL (integración preparada)
- JSON
- Parquet
- Git y GitHub

## Estructura del Proyecto

```text
ai-adoption-radar/
├── config/
│   └── sources.json
├── src/
│   ├── ingest/
│   ├── transform/
│   └── load/
│       └── postgres.py
├── sql/
│   └── queries/
│       ├── 01_create_tables.sql
│       ├── 02_load_gold_data.sql
│       └── 03_analytical_queries.sql
├── scripts/
│   ├── check.py
│   └── validate_*.py
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
├── docs/
├── tests/
├── requirements.txt
└── README.md
```

## Pipeline de Datos

El proyecto incluye las siguientes etapas:

1. Extraer datos de APIs públicas.
2. Almacenar las respuestas originales en Bronze.
3. Transformar y limpiar los datos en Silver.
4. Agregar métricas en Gold.
5. Validar la calidad de los datos en las distintas etapas.
6. Preparar los conjuntos Gold para su carga en PostgreSQL.

## Calidad de Datos

El proyecto incluye scripts de validación para controlar:

- Valores faltantes.
- Registros duplicados.
- Métricas negativas.
- Cantidades esperadas de registros.
- Consistencia entre Silver y Gold.
- Exactitud de las agregaciones.

Se aprobaron 45 controles de calidad distribuidos entre las tres fuentes y sus respectivos conjuntos Gold.

## Integración con PostgreSQL

La integración con PostgreSQL está preparada, pero todavía no fue ejecutada contra una base de datos real.

El repositorio incluye:

- Definición de tablas PostgreSQL.
- Instrucciones SQL parametrizadas para la carga.
- Consultas SQL analíticas.
- Un cargador Python que lee los archivos Parquet de Gold y prepara las inserciones en la base de datos.

El cargador está diseñado para utilizar variables de entorno para las credenciales, evitando almacenar información sensible en el código fuente.

La conexión real y la carga de datos todavía están pendientes.

## Consultas Analíticas

Las consultas SQL permiten analizar:

- Las principales categorías de modelos de Hugging Face por descargas totales.
- Los lenguajes de programación de GitHub por estrellas acumuladas.
- Los paquetes de PyPI por descargas totales.
- El promedio diario de descargas de paquetes.
- El promedio de likes de modelos por categoría.

## Cómo Ejecutar el Proyecto

### 1. Clonar el repositorio

```bash
git clone https://github.com/mateocaporusso/ai-adoption-radar.git
cd ai-adoption-radar
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Ejecutar los scripts de ingesta

```bash
python src/ingest/huggingface.py
python src/ingest/github.py
python src/ingest/pypi.py
```

### 6. Ejecutar las transformaciones

```bash
python src/transform/huggingface.py
python src/transform/github.py
python src/transform/pypi.py
```

### 7. Generar los conjuntos Gold

```bash
python src/transform/gold_huggingface.py
python src/transform/gold_github.py
python src/transform/gold_pypi.py
```

### 8. Ejecutar las validaciones de calidad

```bash
python scripts/validate_huggingface.py
python scripts/validate_github.py
python scripts/validate_pypi.py
python scripts/validate_gold_huggingface.py
python scripts/validate_gold_github.py
python scripts/validate_gold_pypi.py
```

## Estado Actual

| Componente | Estado |
|---|---|
| Ingesta de Hugging Face | Completada |
| Ingesta de GitHub | Completada |
| Ingesta de PyPI | Completada |
| Capa Bronze | Completada |
| Capa Silver | Completada |
| Capa Gold | Completada |
| Validaciones de calidad | 45 controles aprobados |
| Esquema PostgreSQL | Preparado |
| Consultas SQL analíticas | Preparadas |
| Cargador Python para PostgreSQL | Preparado |
| Integración real con PostgreSQL | Pendiente |
| Orquestación programada | Pendiente |

## Limitaciones

- Las descargas no representan usuarios únicos ni confirman uso en producción.
- Las estrellas y los forks de GitHub son señales de popularidad, no medidas directas de utilización del software.
- Las fuentes tienen distintos niveles de granularidad y no deben combinarse sin una estrategia explícita de mapeo entre tecnologías.
- La ejecución del pipeline es actualmente manual.
- La integración con PostgreSQL todavía no fue probada contra una base de datos real.

## Mejoras Futuras

- Ejecutar y validar la integración con PostgreSQL.
- Implementar la ejecución programada del pipeline.
- Desarrollar dashboards analíticos.
- Construir un registro explícito de correspondencias entre tecnologías y fuentes.
- Ampliar la cantidad de tecnologías de IA analizadas.
