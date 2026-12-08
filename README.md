# Taller — Análisis de Sistemas Dinámicos y Procesamiento de Señales

Valor: 20% (último examen) · Grupos de máx. 2 estudiantes · Python (SciPy, NumPy, Matplotlib, control).

## Estructura

```
Examen_3/
├── parte_II/   # Parte II: sistemas dinámicos (4 notebooks + figuras)
├── parte_III/  # Parte III: DSP y filtros (3 notebooks + figuras)
├── utils.py    # helpers de graficado polo-cero
└── requirements.txt
```

## Cómo ejecutar

1. **Clonar**
   ```bash
   git clone https://github.com/Williamhrz/Examen_3_senales_y_sistemas.git
   cd Examen_3_senales_y_sistemas
   ```

2. **Entorno virtual e instalación**
   ```bash
   python -m venv .venv
   # Windows (CMD): .venv\Scripts\activate
   # Windows (PowerShell): .venv\Scripts\Activate.ps1
   # Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Kernel de Jupyter** — registrar el venv para que los notebooks lo usen:
   ```bash
   python -m ipykernel install --user --name examen3 --display-name "Python (examen3)"
   ```

4. **Abrir y ejecutar** los notebooks en VS Code / JupyterLab y seleccionar el kernel **Python (examen3)**. Ejecutar celdas de arriba hacia abajo; las figuras se regeneran en `parte_II/figuras/` y `parte_III/figuras/`.

## Contenido

- **Parte I** (informe PDF): teoría de Laplace/Z, estabilidad, realimentación, filtros.
- **Parte II**: Laplace, Transformada Z, inversas, realimentación/Routh/rlocus.
- **Parte III**: Butterworth, polos/ceros, IIR vs FIR (Hamming), efectos no ideales.
