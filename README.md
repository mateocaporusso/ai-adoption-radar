# AI Adoption Radar

**A Data Engineering Portfolio Project**

🌎 **English | Español**

---

# 🇬🇧 English

## Overview

AI Adoption Radar is a data engineering project designed to collect, process, and analyze independent signals related to the adoption and popularity of artificial intelligence technologies.

The project combines data from Hugging Face, GitHub, and PyPI to explore how AI models, repositories, and Python packages are being used and gaining attention across different platforms.

The goal is to build a reproducible data pipeline and transform raw API responses into structured analytical datasets.

## Objectives

- Collect data from public APIs.
- Build data ingestion pipelines.
- Store raw data in a Bronze layer.
- Clean and standardize datasets in a Silver layer.
- Generate analytical datasets in a Gold layer.
- Validate data quality at each stage.
- Explore trends and indicators related to AI technology adoption.

## Data Sources

| Source | Data collected |
|---|---|
| Hugging Face | Model downloads, likes, pipeline categories, and metadata. |
| GitHub | Repository stars, forks, open issues, programming languages, and timestamps. |
| PyPI | Daily download statistics for selected Python packages. |

### Important data considerations

These metrics represent different signals and should not be interpreted as direct measurements of production adoption.

- Hugging Face downloads do not represent unique users or production deployments.
- GitHub stars and forks indicate repository interest, not necessarily actual usage.
- PyPI download counts do not represent unique installations or active users.
- Each source has its own scope, limitations, and measurement methodology.

## Tech Stack

- Python
- Pandas
- Requests
- PyArrow
- JSON
- Parquet
- Git and GitHub

## Architecture

The project follows a Medallion Architecture:

**Bronze — Raw Data**
- Collects data from external APIs.
- Stores original API responses in JSON format.

**Silver — Cleaned Data**
- Transforms and standardizes raw datasets.
- Handles data types and missing values.
- Stores structured datasets in Parquet format.

**Gold — Analytical Data**
- Aggregates data into analytical metrics.
- Produces datasets ready for further analysis and reporting.

## Data Quality

The project includes validation scripts to check:

- Missing values in critical fields.
- Duplicate records.
- Negative or invalid metric values.
- Expected record counts.
- Consistency between Silver and Gold aggregations.

## Project Structure

```text
ai-adoption-radar/
├── config/
│   └── sources.json
├── src/
│   ├── ingest/
│   ├── transform/
│   ├── load/
│   └── common/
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

Generated datasets are stored locally in the `data/` directory, which is excluded from Git version control.

## Getting Started

### Requirements

- Python 3.14 or a compatible Python version.
- Git.

### Installation

Clone the repository:

```bash
git clone https://github.com/mateocaporusso/ai-adoption-radar.git
cd ai-adoption-radar
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Running the pipelines

Run the ingestion scripts:

```bash
python src/ingest/huggingface.py
python src/ingest/github.py
python src/ingest/pypi.py
```

Run the Silver transformations:

```bash
python src/transform/huggingface.py
python src/transform/github.py
python src/transform/pypi.py
```

Run the Gold transformations:

```bash
python src/transform/gold_huggingface.py
python src/transform/gold_github.py
python src/transform/gold_pypi.py
```

Run the data quality validations:

```bash
python scripts/validate_huggingface.py
python scripts/validate_github.py
python scripts/validate_pypi.py
python scripts/validate_gold_huggingface.py
python scripts/validate_gold_github.py
python scripts/validate_gold_pypi.py
```

Run these stages in order because each transformation depends on the output of the previous stage.

## Current Status

The Bronze, Silver, and Gold pipelines are implemented for all three data sources.

The project currently uses local JSON and Parquet files for data storage. Pipeline execution is manual.

Database loading, scheduled orchestration, and additional analytical reporting remain potential future improvements.

## Limitations

AI Adoption Radar explores observable platform signals. It does not claim to measure the complete AI market or prove that a technology is deployed in production.

The results depend on the APIs, collection parameters, selected packages, and observation periods.

---

# 🇦🇷 Español

## Descripción general

AI Adoption Radar es un proyecto de ingeniería de datos diseñado para recopilar, procesar y analizar señales independientes relacionadas con la adopción y popularidad de tecnologías de inteligencia artificial.

El proyecto combina datos de Hugging Face, GitHub y PyPI para explorar cómo los modelos de IA, repositorios y paquetes de Python se utilizan y ganan popularidad en diferentes plataformas.

El objetivo es construir un pipeline de datos reproducible y transformar respuestas crudas de APIs en conjuntos de datos estructurados y preparados para el análisis.

## Objetivos

- Recopilar datos mediante APIs públicas.
- Construir pipelines de ingesta.
- Almacenar los datos originales en una capa Bronze.
- Limpiar y estandarizar los datos en una capa Silver.
- Generar conjuntos de datos analíticos en una capa Gold.
- Validar la calidad de los datos en cada etapa.
- Explorar tendencias e indicadores relacionados con la adopción de tecnologías de IA.

## Fuentes de datos

| Fuente | Datos recopilados |
|---|---|
| Hugging Face | Descargas de modelos, likes, categorías de tareas y metadatos. |
| GitHub | Estrellas, forks, issues abiertos, lenguajes de programación y fechas. |
| PyPI | Estadísticas diarias de descargas de paquetes seleccionados de Python. |

### Consideraciones importantes sobre los datos

Estas métricas representan señales diferentes y no deben interpretarse como mediciones directas de adopción en producción.

- Las descargas de Hugging Face no representan usuarios únicos ni despliegues en producción.
- Las estrellas y forks de GitHub indican interés en los repositorios, pero no necesariamente uso real.
- Las descargas de PyPI no representan instalaciones únicas ni usuarios activos.
- Cada fuente tiene su propio alcance, limitaciones y metodología de medición.

## Tecnologías

- Python
- Pandas
- Requests
- PyArrow
- JSON
- Parquet
- Git y GitHub

## Arquitectura

El proyecto utiliza una arquitectura Medallion:

**Bronze — Datos crudos**
- Recopila datos de APIs externas.
- Almacena las respuestas originales en formato JSON.

**Silver — Datos limpios**
- Transforma y estandariza los conjuntos de datos originales.
- Gestiona tipos de datos y valores faltantes.
- Almacena los datos estructurados en formato Parquet.

**Gold — Datos analíticos**
- Agrupa los datos y calcula métricas analíticas.
- Genera conjuntos de datos preparados para análisis e informes posteriores.

## Calidad de datos

El proyecto incluye scripts de validación para comprobar:

- Valores faltantes en campos críticos.
- Registros duplicados.
- Métricas negativas o inválidas.
- Cantidades de registros esperadas.
- Consistencia entre las agregaciones Silver y Gold.

## Estructura del proyecto

```text
ai-adoption-radar/
├── config/
│   └── sources.json
├── src/
│   ├── ingest/
│   ├── transform/
│   ├── load/
│   └── common/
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

Los conjuntos de datos generados se almacenan localmente en el directorio `data/`, que está excluido del control de versiones de Git.

## Cómo ejecutar el proyecto

### Requisitos

- Python 3.14 o una versión compatible.
- Git.

### Instalación

Clonar el repositorio:

```bash
git clone https://github.com/mateocaporusso/ai-adoption-radar.git
cd ai-adoption-radar
```

Crear y activar un entorno virtual:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

### Ejecución de los pipelines

Ejecutar los scripts de ingesta:

```bash
python src/ingest/huggingface.py
python src/ingest/github.py
python src/ingest/pypi.py
```

Ejecutar las transformaciones Silver:

```bash
python src/transform/huggingface.py
python src/transform/github.py
python src/transform/pypi.py
```

Ejecutar las transformaciones Gold:

```bash
python src/transform/gold_huggingface.py
python src/transform/gold_github.py
python src/transform/gold_pypi.py
```

Ejecutar las validaciones de calidad:

```bash
python scripts/validate_huggingface.py
python scripts/validate_github.py
python scripts/validate_pypi.py
python scripts/validate_gold_huggingface.py
python scripts/validate_gold_github.py
python scripts/validate_gold_pypi.py
```

Las etapas deben ejecutarse en orden, ya que cada transformación depende de los resultados de la etapa anterior.

## Estado actual

Los pipelines Bronze, Silver y Gold están implementados para las tres fuentes de datos.

Actualmente, el proyecto utiliza archivos JSON y Parquet almacenados localmente. La ejecución de los pipelines es manual.

La carga a bases de datos, la orquestación programada y los informes analíticos adicionales quedan como posibles mejoras futuras.

## Limitaciones

AI Adoption Radar explora señales observables en diferentes plataformas. No pretende medir la totalidad del mercado de IA ni demostrar que una tecnología está desplegada en producción.

Los resultados dependen de las APIs, los parámetros de recopilación, los paquetes seleccionados y los períodos observados.
