# AWS Modern Data Lakehouse Platform con Terraform, Glue, Athena y Arquitectura Medallion

<p align="center">
  <img
    src="docs/architecture/aws-modern-data-lakehouse.png"
    width="850"
    alt="AWS Modern Data Lakehouse Platform"
  >
</p>

<p align="center">

![AWS](https://img.shields.io/badge/AWS-Cloud-orange?logo=amazonaws)
![Terraform](https://img.shields.io/badge/Terraform-IaC-purple?logo=terraform)
![PySpark](https://img.shields.io/badge/PySpark-ETL-orange?logo=apachespark)
![Athena](https://img.shields.io/badge/Amazon_Athena-Analytics-blue)
![Glue](https://img.shields.io/badge/AWS_Glue-ETL-blue)
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Pytest](https://img.shields.io/badge/Pytest-40_Tests-success?logo=pytest)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI/CD-blue?logo=githubactions)
![Great Expectations](https://img.shields.io/badge/Great_Expectations-Data_Quality-success)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

# Resumen Ejecutivo

Proyecto de Ingeniería de Datos desarrollado sobre AWS que implementa una arquitectura **Modern Data Lakehouse** basada en el patrón **Medallion Architecture (Bronze, Silver y Gold)**.

La plataforma integra procesamiento distribuido mediante **PySpark**, automatización de infraestructura con **Terraform**, calidad de datos mediante **Great Expectations**, analítica serverless utilizando **Amazon Athena** y automatización CI/CD mediante **GitHub Actions**.

El objetivo principal es demostrar la construcción de una plataforma de datos moderna siguiendo estándares empresariales utilizados por equipos de Data Engineering para procesamiento, gobierno, calidad y consumo analítico de datos.

---

# KPIs del Proyecto

| Indicador | Resultado |
|------------|------------|
| Servicios AWS Utilizados | 5 |
| Capas Medallion | 3 |
| Datasets Procesados | 3 |
| Pipelines ETL | 3 |
| Framework de Calidad | Great Expectations |
| Infraestructura como Código | Terraform |
| Motor de Procesamiento | PySpark |
| Query Engine | Amazon Athena |
| Workflows CI/CD | 2 |
| Estado de Validaciones | 100% Exitoso |

---

# Valor de Negocio

La solución permite:

- Centralizar información empresarial en una única fuente de verdad.
- Reducir tiempos de análisis mediante datasets optimizados para consumo analítico.
- Garantizar calidad y consistencia de los datos mediante validaciones automáticas.
- Automatizar despliegues utilizando Infrastructure as Code.
- Facilitar consultas analíticas sin necesidad de aprovisionar infraestructura.
- Separar almacenamiento, procesamiento y consumo siguiendo buenas prácticas de Data Lakehouse.

---

# Competencias Demostradas

## Ingeniería de Datos

- Diseño de Data Lakehouse
- ETL Development
- Data Modeling
- Data Transformation
- Data Quality Engineering
- Data Governance

## Cloud Engineering

- Amazon S3
- AWS Glue
- AWS Glue Catalog
- Amazon Athena
- IAM

## DevOps para Datos

- Terraform
- GitHub Actions
- Testing Automatizado
- CI/CD para Pipelines

## Analytics Engineering

- SQL Analytics
- KPI Development
- Business Metrics
- Reporting Layer Design

---

# Resultados Alcanzados

## Indicadores Técnicos

| Métrica | Resultado |
|----------|------------|
| Servicios AWS Implementados | 5 |
| Capas Medallion | 3 |
| Datasets Procesados | 3 |
| Pipelines ETL | 3 |
| Pruebas Automatizadas | 40 |
| Porcentaje de Éxito | 100% |
| Workflows CI/CD | 2 |
| Framework de Calidad | Great Expectations |
| Infraestructura como Código | Terraform |

---

# Arquitectura de la Solución

## Arquitectura Medallion

<p align="center">
  <img
    src="docs/architecture/medallion-architecture.png"
    width="700"
    alt="Medallion Architecture"
  >
</p>

La plataforma implementa una arquitectura Medallion compuesta por tres capas especializadas.

### Bronze Layer

Almacena datos crudos provenientes de las fuentes de origen.

### Silver Layer

Aplica reglas de negocio, limpieza, validaciones y transformaciones.

### Gold Layer

Genera datasets optimizados para reporting y consumo analítico.

---

## Arquitectura AWS

<p align="center">
  <img
    src="docs/architecture/aws-modern-data-lakehouse.png"
    width="800"
    alt="AWS Modern Data Lakehouse"
  >
</p>

### Componentes Principales

- Amazon S3
- AWS Glue
- AWS Glue Catalog
- Amazon Athena
- IAM
- Terraform

### Flujo de Procesamiento

1. Ingesta de datos hacia Bronze Layer.
2. Transformación y limpieza en Silver Layer.
3. Generación de métricas empresariales en Gold Layer.
4. Catalogación automática mediante Glue Catalog.
5. Explotación analítica mediante Amazon Athena.

---

# Infraestructura Terraform

<p align="center">
  <img
    src="docs/architecture/terraform-infrastructure.png"
    width="450"
    alt="Terraform Infrastructure"
  >
</p>

Toda la infraestructura es desplegada mediante Infrastructure as Code utilizando Terraform.

Los recursos incluyen:

- Amazon S3
- AWS Glue
- Glue Catalog
- Amazon Athena
- IAM Roles
- IAM Policies

---

# Stack Tecnológico

| Categoría | Tecnología |
|------------|------------|
| Cloud Platform | AWS |
| Storage | Amazon S3 |
| ETL | AWS Glue |
| Procesamiento | PySpark |
| Metadata | AWS Glue Catalog |
| Analytics | Amazon Athena |
| Infrastructure as Code | Terraform |
| Data Quality | Great Expectations |
| Testing | Pytest |
| CI/CD | GitHub Actions |
| Lenguaje | Python 3.12 |

---

# Servicios AWS Implementados

## Amazon S3

Utilizado como Data Lake central para almacenar datasets en las capas:

- Bronze
- Silver
- Gold

Beneficios:

- Escalabilidad ilimitada
- Alta disponibilidad
- Bajo costo de almacenamiento
- Integración nativa con Glue y Athena

---

## AWS Glue

Responsable del procesamiento ETL.

Funciones implementadas:

- Ingesta Bronze
- Transformaciones Silver
- Agregaciones Gold
- Catalogación automática

Jobs desarrollados:

- bronze_ingestion.py
- silver_transformation.py
- gold_aggregation.py

---

## AWS Glue Data Catalog

Repositorio centralizado de metadatos.

Permite:

- Descubrimiento automático de datasets
- Integración con Athena
- Gobierno de datos
- Gestión de esquemas

---

## Amazon Athena

Motor serverless utilizado para consultas SQL sobre datasets almacenados en S3.

Beneficios:

- Sin infraestructura
- Pago por consulta
- Integración nativa con Glue Catalog
- Consultas sobre archivos Parquet

---

## IAM

Gestión de permisos y acceso a recursos AWS.

Se implementaron:

- Roles de Glue
- Políticas de acceso S3
- Permisos Athena
- Acceso a Glue Catalog

---

# Diseño del Data Lake

## Bronze Layer

Contiene datos crudos provenientes de los sistemas origen.

### Datasets

- customers.csv
- products.csv
- orders.csv

### Objetivo

Preservar la información original sin modificaciones.

---

## Silver Layer

Contiene datos procesados y normalizados.

### Procesos Aplicados

- Limpieza de registros
- Validación de tipos de datos
- Estandarización de formatos
- Eliminación de inconsistencias
- Aplicación de reglas de negocio

### Resultado

Datos confiables para consumo interno.

---

## Gold Layer

Contiene datasets agregados orientados a negocio.

### Métricas Generadas

#### Gold Sales Metrics

- Total Revenue
- Total Orders
- Average Ticket

#### Gold Customer Metrics

- Total Customers
- Customer Segmentation

#### Gold Product Metrics

- Product Count
- Average Price
- Total Stock

### Objetivo

Optimizar el consumo analítico y reporting.

---

# Organización del Proyecto

```text
aws-modern-data-lakehouse-plataform
│
├── athena/
├── config/
├── data_lake/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── data_quality/
├── datasets/
├── docs/
│   ├── architecture/
│   ├── evidence/
│   └── screenshots/
│
├── glue_jobs/
├── scripts/
├── terraform/
├── tests/
├── README.md
└── requirements.txt
```

### Principios Aplicados

- Separación de responsabilidades
- Modularidad
- Escalabilidad
- Mantenibilidad
- Reutilización

---

# Procesamiento ETL

## Ingesta Bronze

### Objetivo

Cargar datasets iniciales al Data Lake.

### Actividades

- Lectura de CSV
- Aplicación de esquemas
- Conversión a Parquet
- Persistencia en S3

---

## Transformación Silver

### Objetivo

Garantizar calidad y consistencia.

### Actividades

- Limpieza de datos
- Validaciones
- Normalización
- Enriquecimiento

---

## Agregación Gold

### Objetivo

Generar métricas de negocio.

### Actividades

- Agrupaciones
- KPIs
- Indicadores comerciales
- Datasets analíticos

---

# Calidad de Datos

La plataforma incorpora validaciones automáticas mediante Great Expectations.

## Validaciones Implementadas

### Customers

- Valores nulos
- Duplicados
- Integridad de columnas

### Products

- Precio positivo
- Stock válido
- Categorías válidas

### Orders

- Integridad referencial
- Montos válidos
- Fechas consistentes

---

## Ejecución de Calidad

```bash
python -m data_quality.run_validations
```

Resultado esperado:

```text
CUSTOMERS
SUCCESS: True

PRODUCTS
SUCCESS: True

ORDERS
SUCCESS: True
```

---

# Resultados Analíticos

## Gold Sales Metrics

Genera indicadores comerciales consolidados.

### Métricas

- Total Revenue
- Total Orders
- Average Ticket

---

## Gold Customer Metrics

Genera indicadores de clientes.

### Métricas

- Total Customers
- Customer Segmentation

---

## Gold Product Metrics

Genera indicadores de inventario.

### Métricas

- Product Count
- Average Price
- Total Stock

---

## Vista de Resultados

<p align="center">
  <img
    src="docs/screenshots/04-gold-metrics.png"
    width="800"
    alt="Gold Metrics"
  >
</p>

Los datasets Gold representan la capa final de consumo utilizada para análisis empresarial y toma de decisiones.

---

# Testing Automatizado

La plataforma incorpora pruebas automatizadas mediante Pytest para garantizar la calidad y estabilidad de los pipelines de datos.

## Cobertura de Pruebas

### Bronze Layer

Verificación de:

- Existencia de datasets de entrada.
- Disponibilidad de archivos fuente.
- Integridad de datos iniciales.

### Silver Layer

Validación de:

- Existencia de datasets transformados.
- Persistencia correcta de resultados.
- Estructura esperada de directorios.

### Gold Layer

Validación de:

- Existencia de datasets analíticos.
- Presencia de columnas requeridas.
- Calidad de métricas generadas.
- Consistencia de agregaciones.

### Data Quality

Validación de:

- Reglas de negocio.
- Calidad de datos.
- Integridad de registros.
- Restricciones funcionales.

---

## Ejecución de Pruebas

```bash
pytest -v
```

Resultado esperado:

```text
=========================================
TEST SESSION STARTS
=========================================

PASSED tests/test_bronze.py
PASSED tests/test_silver.py
PASSED tests/test_gold.py
PASSED tests/test_data_quality.py

=========================================
ALL TESTS PASSED
=========================================
```

---

## Evidencia de Ejecución

<p align="center">
  <img
    src="docs/screenshots/02-pytest-results.png"
    width="850"
    alt="Pytest Results"
  >
</p>

---

# Infrastructure as Code (Terraform)

Toda la infraestructura cloud se encuentra definida mediante Terraform.

## Beneficios

- Infraestructura reproducible.
- Control de versiones.
- Automatización de despliegues.
- Eliminación de configuraciones manuales.
- Escalabilidad.

---

## Recursos Gestionados

### Amazon S3

- Data Lake Bucket
- Bronze Layer
- Silver Layer
- Gold Layer

### AWS Glue

- Glue Database
- Glue Crawlers
- Glue Jobs

### Athena

- Athena Database
- Query Results Bucket

### IAM

- Roles
- Policies
- Access Management

---

## Validación Terraform

```bash
terraform init

terraform validate
```

Resultado esperado:

```text
Success! The configuration is valid.
```

---

## Evidencia Terraform

<p align="center">
  <img
    src="docs/screenshots/01-terraform-validation.png"
    width="750"
    alt="Terraform Validation"
  >
</p>

---

# Consultas Analíticas con Athena

La plataforma incorpora consultas SQL orientadas al análisis empresarial.

## Casos de Uso

### Ventas por Ciudad

Permite identificar:

- Ciudades con mayor facturación.
- Volumen de pedidos.
- Ticket promedio.

---

### Rendimiento Comercial

Permite analizar:

- Revenue.
- Orders.
- Tendencias de compra.
- Distribución geográfica.

---

### Inventario

Permite monitorear:

- Stock disponible.
- Categorías.
- Valor de inventario.

---

## Ejemplo de Consulta

```sql
SELECT
    city,
    total_orders,
    total_revenue,
    avg_ticket
FROM gold_sales_metrics
ORDER BY total_revenue DESC;
```

---

# CI/CD con GitHub Actions

La plataforma incorpora automatización mediante GitHub Actions.

## Workflow de Testing

Ejecuta automáticamente:

- Instalación de dependencias.
- Validaciones.
- Ejecución de pruebas.

---

## Workflow Terraform

Ejecuta automáticamente:

- Terraform Format
- Terraform Validate
- Validaciones de infraestructura

---

## Beneficios

- Automatización.
- Calidad continua.
- Integración continua.
- Validación temprana de errores.

---

# Evidencias del Proyecto

La documentación incluye evidencia completa de ejecución.

## Estructura del Proyecto

```text
aws-modern-data-lakehouse-plataform
│
├── athena/
│   ├── create_tables.sql
│   └── business_queries.sql
│
├── config/
│   └── settings.py
│
├── data_lake/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── data_quality/
│   ├── customer_expectations.py
│   ├── order_expectations.py
│   ├── product_expectations.py
│   └── run_validations.py
│
├── datasets/
│   └── raw/
│
├── docs/
│   ├── architecture/
│   ├── evidence/
│   └── screenshots/
│
├── glue_jobs/
│   ├── bronze_ingestion.py
│   ├── silver_transformation.py
│   └── gold_aggregation.py
│
├── scripts/
│   ├── generate_data.py
│   ├── generate_evidence.sh
│   └── validate_project.sh
│
├── terraform/
│   ├── s3.tf
│   ├── glue.tf
│   ├── athena.tf
│   └── iam.tf
│
├── tests/
│
├── README.md
├── requirements.txt
└── LICENSE
```

La estructura sigue principios de modularidad, separación de responsabilidades y mantenibilidad, facilitando la evolución de la plataforma y la incorporación de nuevos pipelines de datos.

---

## Validación Terraform

<p align="center">
  <img
    src="docs/screenshots/01-terraform-validation.png"
    width="750"
    alt="Terraform Validation"
  >
</p>

---

## Resultados Pytest

<p align="center">
  <img
    src="docs/screenshots/02-pytest-results.png"
    width="850"
    alt="Pytest Results"
  >
</p>

---

## Calidad de Datos

<p align="center">
  <img
    src="docs/screenshots/03-data-quality.png"
    width="750"
    alt="Data Quality"
  >
</p>

---

## Métricas Gold

<p align="center">
  <img
    src="docs/screenshots/04-gold-metrics.png"
    width="850"
    alt="Gold Metrics"
  >
</p>

---

# Ejecución Local

## Clonar Repositorio

```bash
git clone https://github.com/Data-Engineer-FJ/aws-modern-data-lakehouse-plataform.git

cd aws-modern-data-lakehouse-plataform
```

---

## Crear Entorno Virtual

```bash
python -m venv .venv

source .venv/bin/activate
```

---

## Instalar Dependencias

```bash
pip install -r requirements.txt
```

---

## Generar Datasets

```bash
python scripts/generate_data.py
```

---

## Ejecutar Validaciones

```bash
python -m data_quality.run_validations
```

---

## Ejecutar Pruebas

```bash
pytest -v
```

---

## Generar Evidencias

```bash
chmod +x scripts/generate_evidence.sh

./scripts/generate_evidence.sh
```

---

# Roadmap

## Fase Actual

- AWS Glue
- Amazon Athena
- Terraform
- PySpark
- Data Quality
- GitHub Actions

---

## Próximas Mejoras

### AWS Lambda

Automatización basada en eventos.

### AWS EventBridge

Orquestación serverless.

### AWS Lake Formation

Gobierno avanzado de datos.

### Amazon QuickSight

Visualización empresarial.

### Apache Iceberg

Tablas transaccionales para Lakehouse.

### Apache Airflow

Orquestación avanzada de pipelines.

---

# Competencias Técnicas Demostradas

## Cloud

- AWS
- Amazon S3
- AWS Glue
- Athena
- IAM

## Data Engineering

- ETL Development
- PySpark
- Data Modeling
- Data Lakehouse
- Medallion Architecture

## Data Quality

- Great Expectations
- Testing
- Data Validation

## DevOps

- Terraform
- GitHub Actions
- CI/CD

## Analytics

- SQL
- KPI Design
- Business Metrics

---

# Autor

## Fredy Johel Peña Alvarez

Data Engineer especializado en:

- AWS Data Engineering
- PySpark
- Data Lakehouse
- Terraform
- Cloud Analytics

GitHub:

https://github.com/Data-Engineer-FJ

LinkedIn:

https://www.linkedin.com

---

# Licencia

Este proyecto se distribuye bajo licencia MIT.

Consulte el archivo LICENSE para más información.

---

# Objetivo del Portafolio

Este proyecto fue desarrollado como evidencia práctica de competencias en Ingeniería de Datos Cloud y está orientado a posiciones como:

- Data Engineer
- AWS Data Engineer
- Cloud Data Engineer
- Analytics Engineer
- Data Platform Engineer

Demuestra habilidades reales de diseño, construcción, automatización y gobierno de plataformas modernas de datos sobre AWS.

⭐ Si este proyecto te resulta interesante, considera darle una estrella en GitHub.
