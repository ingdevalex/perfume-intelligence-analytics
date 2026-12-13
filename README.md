# Perfume Intelligence Analytics

![Status](https://img.shields.io/badge/status-active-success)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Dataset](https://img.shields.io/badge/dataset-42k%20perfumes-purple)
![License](https://img.shields.io/badge/license-MIT-green)

## Estado del Proyecto

✅ Fase 0 - Data Acquisition & Profiling

✅ Fase 1 - Market & Brand Intelligence

✅ Fase 2 - Perfumer & Consumer Intelligence

✅ Fase 3 - Olfactory Intelligence

⏳ Fase 4 - Executive Reporting & Visualization

Dataset: 42.095 perfumes

Fuente: Parfumo TidyTuesday Dataset

Versión actual: v5.0

---

# Descripción General

Perfume Intelligence Analytics es un proyecto de análisis de datos aplicado a la industria global de la perfumería.

A partir de más de 42.000 registros se desarrolló una arquitectura analítica para comprender:

- Estructura del mercado
- Evolución histórica de la industria
- Preferencias de consumidores
- Desempeño de marcas
- Desempeño de perfumistas
- Inteligencia olfativa
- Patrones asociados a perfumes altamente valorados

---

# Hallazgos Destacados

### Mercado

- Zara lidera el dataset por volumen de perfumes.
- La década de 2010 registra el mayor número de lanzamientos.
- La década de 2000 presenta la mayor aceleración histórica (+214.62%).
- El 85.86% de los perfumes pertenecen al siglo XXI.

### Consumidor

- Popularidad y valoración presentan una correlación muy baja (0.0897).
- Los perfumes más populares no son necesariamente los mejor valorados.
- Las marcas más presentes no son las mejor valoradas.

### Perfumistas

- Alberto Morillas lidera por volumen creativo.
- Jacques Guerlain lidera por valoración promedio.

### Inteligencia Olfativa

- Musk, Bergamot y Sandalwood dominan la perfumería moderna.
- Floral, Spicy y Sweet son los acordes más frecuentes.
- White Ambergris, Oud y Grasse Jasmine aparecen repetidamente en perfumes altamente valorados.
- Los perfumes mejor valorados favorecen perfiles orientales, resinosos, animales y de cuero.

---

# Dataset

## Fuente

https://huggingface.co/datasets/junyeong-nero/perfume-dataset

## Estadísticas Generales

| Métrica | Valor |
|----------|----------|
| Registros | 42.095 |
| Perfumes Únicos | 39.783 |
| Marcas Únicas | 1.408 |
| Columnas | 18 |
| Cobertura Ratings | 69.65% |
| Año Inicial | 1709 |
| Año Final | 2024 |

---

# Arquitectura

```text
RAW DATA
    │
    ▼
DOWNLOAD
    │
    ▼
LOAD
    │
    ▼
PROFILING
    │
    ▼
DATA QUALITY
    │
    ▼
ANALYSIS
    │
    ▼
INSIGHTS
    │
    ▼
REPORTS
```

---

# Estructura del Proyecto

```text
perfume-intelligence-analytics/
│
├── data/
├── outputs/
│   ├── tables/
│   ├── charts/
│   ├── insights/
│   ├── reports/
│   └── final_report/
│
├── src/
│   ├── phase_0/
│   ├── phase_1/
│   ├── phase_2/
│   ├── phase_3/
│   ├── phase_4/
│   └── utils/
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# Fases del Proyecto

## ✅ Fase 0 — Data Acquisition & Profiling

- Descarga automática del dataset
- Data profiling
- Evaluación de calidad
- Validación e integridad de datos

Resultado:

```text
Dataset validado y perfilado
```

---

## ✅ Fase 1 — Market & Brand Intelligence

- Ranking de marcas
- Evolución histórica
- Crecimiento del mercado
- Análisis temporal de lanzamientos

Resultado:

```text
Estructura competitiva y evolución histórica identificadas
```

---

## ✅ Fase 2 — Perfumer & Consumer Intelligence

- Perfumes mejor valorados
- Marcas mejor valoradas
- Perfumistas más prolíficos
- Perfumistas mejor valorados
- Popularidad vs valoración
- Weighted ratings

Resultado:

```text
Patrones de preferencia y comportamiento del consumidor identificados
```

---

## ✅ Fase 3 — Olfactory Intelligence

- Notas dominantes
- Acordes dominantes
- Notas mejor valoradas
- Acordes mejor valorados
- Combinaciones olfativas frecuentes
- Combinaciones olfativas de alto desempeño
- Firmas olfativas asociadas a excelencia

Resultado:

```text
Patrones olfativos asociados a perfumes altamente valorados identificados
```

---

## ⏳ Fase 4 — Executive Reporting & Visualization

Objetivos:

- Informe ejecutivo consolidado
- Dashboard interactivo
- Data storytelling
- Visualización centralizada de resultados

---

# Stack Tecnológico

## Lenguaje

```text
Python
```

## Procesamiento y Análisis de Datos

```text
Pandas
NumPy
PyArrow
```

## Visualización

```text
Matplotlib
Seaborn
Streamlit
```

## Adquisición de Datos

```text
Hugging Face Hub
FSSpec
```

## Reportes

```text
Markdown
Pathlib
```

## Versionado

```text
Git
GitHub
```

---

# Resultados Generados

Todos los entregables del proyecto se almacenan en:

```text
outputs/tables/
outputs/charts/
outputs/insights/
outputs/reports/
outputs/final_report/
```

Informe ejecutivo consolidado:

```text
outputs/final_report/perfume_intelligence_report.md
```

Dashboard interactivo:

```text
src/phase_4/streamlit_dashboard.py
```

---

# Roadmap

```text
✅ Fase 0 - Completada

✅ Fase 1 - Completada

✅ Fase 2 - Completada

✅ Fase 3 - Completada

⏳ Fase 4 - Reporting & Visualization

⏳ Fase 5 - NLP & Recommendation Systems
```

---

# Instalación

```bash
pip install -r requirements.txt
```

---

# Ejecución Principal

```bash
python -m src.utils.download_dataset

python -m src.phase_0.data_profiling

python -m src.phase_4.generate_executive_report

python -m streamlit run src/phase_4/streamlit_dashboard.py
```

---

# Licencia

MIT License

---

# Autor

Ingdevalex

Proyecto de análisis de datos orientado a inteligencia de mercado, comportamiento del consumidor e inteligencia olfativa aplicada a la industria global de la perfumería.