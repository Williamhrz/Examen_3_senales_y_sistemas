# Taller — Análisis de Sistemas Dinámicos y Procesamiento de Señales

Valor: 20% (último examen) · Modalidad: grupos de máximo 2 estudiantes · Herramientas: Python (SciPy, NumPy, Matplotlib, control).

Entrega: informe técnico en PDF + archivos de código fuente.

## Estructura

```
Examen_3/
├── requirements.txt          # dependencias directas del proyecto
├── parte_II/                 # Parte II: Análisis de sistemas dinámicos (40 pts)
│   ├── utils.py              # helpers de graficado polo-cero
│   ├── ej1_laplace.ipynb     # Laplace, continuo
│   ├── ej2_z.ipynb           # Transformada Z, discreto
│   ├── ej3_inversas.ipynb    # Inversas Laplace/Z
│   ├── ej4_realimentado.ipynb # Realimentación, Routh, rlocus
│   └── figuras/
├── parte_III/                # Parte III: DSP y diseño de filtros (40 pts)
│   ├── ej5_filtros.ipynb     # Filtro pasa-bajas Butterworth
│   ├── ej6_pz_filtros.ipynb  # Polos/ceros y respuesta en frecuencia
│   ├── ej7_no_ideales.ipynb  # IIR vs FIR, efectos no ideales
│   └── figuras/
└── "Taller ...pdf"           # enunciado original
```

## Parte I — Investigación y fundamentación teórica (20 pts)

Desarrollar en el informe técnico (PDF): diferencias tiempo continuo/discreto, Laplace, Z, relación Laplace-Z, polos y ceros, estabilidad (BIBO/interna/asintótica), condiciones de estabilidad, realimentación, lugar de las raíces, causalidad/estabilidad discreta, filtros digitales, FIR vs IIR, tipos de filtro, efectos no ideales, etc.

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name=taller_senales --display-name "Python (Taller Senales)"
```

## Ejecución

Abrir Jupyter desde `parte_II/` o `parte_III/` y correr los notebooks con el kernel `taller_senales`. Las figuras se guardan en `figuras/`.

## Consideraciones generales

- Incluir procedimiento matemático y justificación.
- Contrastar resultados numéricos con cálculos analíticos.
- Gráficas con título, ejes, unidades e interpretación.
- Código organizado y comentado.
- Informe con portada, introducción, objetivos, marco teórico, desarrollo, resultados, análisis, conclusiones y ≥5 referencias.
- Bibliografía académica citada.
