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

Perfume Intelligence Analytics es un proyecto de análisis de datos orientado a la industria global de la perfumería.

El objetivo consiste en transformar más de 42.000 registros de perfumes en conocimiento accionable sobre:

- Mercado de fragancias
- Marcas
- Perfumistas
- Comportamiento del consumidor
- Inteligencia olfativa
- Patrones asociados a perfumes altamente valorados

---

# Hallazgos Destacados

### Mercado

- Zara lidera el dataset por volumen de perfumes.
- La década de 2010 concentra el mayor número de lanzamientos.
- La década de 2000 registra la mayor aceleración histórica (+214.62%).
- El 85.86% de los perfumes pertenecen al siglo XXI.

### Consumidor

- La correlación entre popularidad y valoración es de solo 0.0897.
- Los perfumes más populares no son necesariamente los mejor valorados.
- Las marcas mejor valoradas son distintas de las marcas con mayor presencia de mercado.

### Perfumistas

- Alberto Morillas lidera por volumen creativo.
- Jacques Guerlain lidera por valoración promedio.

### Inteligencia Olfativa

- Musk, Bergamot y Sandalwood dominan el mercado.
- Floral, Spicy y Sweet son los acordes más frecuentes.
- White Ambergris, Oud y Grasse Jasmine aparecen asociados de forma consistente a perfumes altamente valorados.
- Los perfumes mejor valorados favorecen estructuras orientales, resinosas, animales y de cuero.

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
- Data quality assessment
- Reportes automáticos

Resultado:

```text
Dataset validado y perfilado
```

---

## ✅ Fase 1 — Market & Brand Intelligence

- Ranking de marcas
- Evolución histórica
- Crecimiento del mercado
- Dominancia moderna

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
Patrones de preferencia del consumidor identificados
```

---

## ✅ Fase 3 — Olfactory Intelligence

- Notas dominantes
- Acordes dominantes
- Notas mejor valoradas
- Acordes mejor valorados
- Combinaciones olfativas frecuentes
- Combinaciones olfativas de alto desempeño
- Firmas olfativas de éxito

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
- Visualización de hallazgos

---

# Resultados Generados

Todos los entregables generados por el proyecto se encuentran en:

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

# Tecnologías

```text
Python
Pandas
NumPy
PyArrow
Matplotlib
Seaborn
HuggingFace Hub
Git
GitHub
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
```

---

# Licencia

MIT License

---

# Autor

Ingdevalex

Proyecto enfocado en inteligencia de mercado, comportamiento del consumidor e inteligencia olfativa aplicada a la industria global de la perfumería.