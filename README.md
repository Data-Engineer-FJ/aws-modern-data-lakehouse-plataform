# AWS Modern Data Lakehouse con Terraform, Glue, Athena y Arquitectura Medallion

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

---

# Resumen Ejecutivo

Proyecto de Ingeniería de Datos en AWS que implementa una arquitectura **Modern Data Lakehouse** utilizando el patrón **Medallion Architecture (Bronze, Silver y Gold)**.

La solución integra procesamiento distribuido con **PySpark**, automatización de infraestructura mediante **Terraform**, validación de calidad de datos con **Great Expectations**, análisis mediante **Amazon Athena**, pruebas automatizadas con **Pytest** y automatización CI/CD con **GitHub Actions**.

Este proyecto fue desarrollado siguiendo prácticas utilizadas en entornos empresariales para demostrar capacidades de:

- Ingeniería de Datos en AWS
- Data Lakehouse Architecture
- Infrastructure as Code (IaC)
- Data Quality Engineering
- ETL Development
- Testing & Validation
- CI/CD para proyectos de datos

---

# Resultados Alcanzados

## Indicadores del Proyecto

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

<p align="left">
  <img
    src="docs/architecture/medallion-architecture.png"
    width="700"
    alt="Medallion Architecture"
  >
</p>

La arquitectura sigue el patrón Medallion:

### Bronze Layer

Almacena los datos crudos provenientes de las fuentes originales.

### Silver Layer

Realiza procesos de:

- Limpieza
- Normalización
- Estandarización
- Transformación

### Gold Layer

Genera datasets analíticos listos para consumo por negocio.

---

## Arquitectura AWS.

<p align="left">
  <img
    src="docs/architecture/aws-modern-data-lakehouse.png"
    width="950"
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

---

# Infraestructura Terraform

<p align="left">
  <img
    src="docs/architecture/terraform-infrastructure.png"
    width="350"
    alt="Terraform Infrastructure"
  >
</p>


Toda la infraestructura es desplegada mediante Terraform.

---

# Stack Tecnológico

| Categoría | Tecnología |
|------------|-------------|
| Cloud Platform | AWS |
| Lenguaje | Python 3.12 |
| Procesamiento | PySpark |
| ETL | AWS Glue |
| Storage | Amazon S3 |
| Metadata Catalog | AWS Glue Catalog |
| Query Engine | Amazon Athena |
| Infrastructure as Code | Terraform |
| Data Quality | Great Expectations |
| Testing | Pytest |
| CI/CD | GitHub Actions |

---

# Servicios AWS Utilizados

| Servicio | Propósito |
|------------|-------------|
| Amazon S3 | Data Lake Storage |
| AWS Glue | Procesamiento ETL |
| Glue Catalog | Catálogo de Metadatos |
| Amazon Athena | Consultas SQL |
| AWS IAM | Seguridad y Accesos |
| Terraform | Aprovisionamiento de Infraestructura |

---

# Diseño del Data Lake

## Bronze Layer

Zona de ingestión de datos crudos.

### Datasets

- Customers
- Orders
- Products

Ubicación:

```text
data_lake/bronze/
```

---

## Silver Layer

Zona de transformación y limpieza.

### Procesos Aplicados

- Conversión de tipos
- Limpieza de registros
- Validación de datos
- Estandarización

Ubicación:

```text
data_lake/silver/
```

---

## Gold Layer

Zona analítica para consumo empresarial.

### Datasets Generados

#### Gold Customer Metrics

Métricas de segmentación de clientes.

#### Gold Product Metrics

Métricas de productos e inventario.

#### Gold Sales Metrics

Métricas de ventas y facturación.

Ubicación:

```text
data_lake/gold/
```

---

# Resultados Analíticos

La capa Gold genera métricas listas para análisis y reporting.

## Métricas Disponibles

### Ventas

- Revenue por Ciudad
- Total de Órdenes
- Ticket Promedio
- Revenue Total

### Clientes

- Segmentación de Clientes
- Distribución de Clientes

### Productos

- Categorías
- Precio Promedio
- Inventario

---

## Evidencia de Resultados

![Gold Metrics](docs/screenshots/04-gold-metrics.png)

---

# Calidad de Datos

La calidad de datos es validada mediante Great Expectations.

## Validaciones Implementadas

### Customers

- IDs obligatorios
- Emails válidos
- Campos requeridos

### Products

- Precio positivo
- Stock válido
- Categorías válidas

### Orders

- Montos positivos
- Relaciones válidas
- Integridad de datos

---

## Evidencia de Calidad

![Data Quality](docs/screenshots/03-data-quality.png)

---

# Testing Automatizado

El proyecto incorpora una estrategia de pruebas para cada capa del Data Lake.

## Cobertura de Validaciones

### Bronze

- Existencia de datasets
- Disponibilidad de datos

### Silver

- Transformaciones
- Reglas de calidad
- Validaciones de negocio

### Gold

- Agregaciones
- KPIs
- Métricas empresariales

### Data Quality

- Great Expectations
- Integridad de datos

---

## Resultados de Testing

### Métricas

- 40 pruebas automatizadas
- 100% exitosas

![Pytest Results](docs/screenshots/02-pytest-results.png)

---

# Infraestructura como Código

La infraestructura es gestionada completamente mediante Terraform.

## Recursos Provisionados

### Storage

- Amazon S3 Data Lake

### ETL

- AWS Glue Jobs

### Metadata

- AWS Glue Catalog

### Analytics

- Amazon Athena

### Security

- IAM Roles
- IAM Policies

---

## Características de Seguridad

### S3 Versioning

Versionado habilitado.

### S3 Encryption

Cifrado habilitado.

### Resource Tagging

Etiquetado de recursos.

### Least Privilege

Políticas IAM siguiendo principio de mínimo privilegio.

---

## Evidencia Terraform

![Terraform Validation](docs/screenshots/01-terraform-validation.png)

---

# Athena Analytics

La solución incorpora una capa analítica utilizando Amazon Athena.

## Scripts Incluidos

### Creación de Tablas

```text
athena/create_tables.sql
```

### Consultas de Negocio

```text
athena/business_queries.sql
```

---

## Casos de Uso

### Revenue Analysis

Análisis de ingresos.

### Customer Analytics

Análisis de clientes.

### Product Analytics

Análisis de productos.

### KPI Reporting

Reportes ejecutivos.

---

# CI/CD

El proyecto incorpora automatización mediante GitHub Actions.

## Workflow Terraform

```text
.github/workflows/terraform.yml
```

Validaciones ejecutadas:

- Terraform Format
- Terraform Init
- Terraform Validate

---

## Workflow Testing

```text
.github/workflows/tests.yml
```

Validaciones ejecutadas:

- Instalación de dependencias
- Ejecución de pruebas
- Verificación continua

---

# Automatización de Evidencias

La documentación técnica se genera automáticamente.

## Generar Evidencias

```bash
./scripts/generate_evidence.sh
```

Genera:

```text
docs/evidence/
├── bronze-layer.txt
├── silver-layer.txt
├── gold-layer.txt
├── project-structure.txt
├── terraform-validation.txt
├── pytest-results.txt
├── data-quality.txt
└── gold-metrics.txt
```

---

## Generar Capturas

```bash
./scripts/generate_screenshots.sh
```

Genera:

```text
docs/screenshots/
├── 01-terraform-validation.png
├── 02-pytest-results.png
├── 03-data-quality.png
└── 04-gold-metrics.png
```

---

# Ejecución Local

## Clonar Repositorio

```bash
git clone <repository-url>

cd aws-modern-data-lakehouse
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

## Generar Datos

```bash
python scripts/generate_data.py
```

---

## Ejecutar ETL

### Bronze

```bash
python glue_jobs/bronze_ingestion.py
```

### Silver

```bash
python glue_jobs/silver_transformation.py
```

### Gold

```bash
python glue_jobs/gold_aggregation.py
```

---

## Ejecutar Calidad de Datos

```bash
python -m data_quality.run_validations
```

---

## Ejecutar Tests

```bash
pytest -v
```

### Coverage

```bash
pytest --cov=. --cov-report=term
```

---

## Validar Terraform

```bash
cd terraform

terraform init

terraform validate
```

---

# Estructura del Proyecto

```text
aws-modern-data-lakehouse
│
├── athena/
├── config/
├── data_lake/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── data_quality/
│
├── datasets/
│
├── docs/
│   ├── architecture/
│   ├── evidence/
│   └── screenshots/
│
├── glue_jobs/
│
├── scripts/
│
├── terraform/
│
├── tests/
│
├── requirements.txt
└── README.md
```

---

# Próximas Mejoras

## Roadmap

- [ ] Dashboards con Amazon QuickSight
- [ ] Apache Iceberg
- [ ] Glue Workflows
- [ ] Procesamiento Incremental
- [ ] AWS CloudWatch Monitoring
- [ ] Data Lineage
- [ ] Cost Optimization Dashboard

---

# Logros Técnicos

✅ Arquitectura Modern Data Lakehouse

✅ Arquitectura Medallion

✅ AWS Glue ETL

✅ Amazon Athena Analytics

✅ Terraform Infrastructure as Code

✅ Data Quality Framework

✅ 40 Pruebas Automatizadas

✅ GitHub Actions CI/CD

✅ Automatización de Evidencias

✅ Documentación Técnica Completa

---

# Autor

## Fredy Johel Peña Alvarez

**Data Engineer | AWS | PySpark | Terraform | Analytics Engineering**

Proyecto desarrollado como parte de mi portafolio profesional de Ingeniería de Datos en AWS.

---

# Licencia

MIT License
