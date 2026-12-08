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

1. **Clonar** — elegí una de las dos formas:

   **Opción A: desde la terminal**
   ```bash
   git clone https://github.com/Williamhrz/Examen_3_senales_y_sistemas.git
   cd Examen_3_senales_y_sistemas
   ```

   **Opción B: desde VS Code (sin escribir el comando a mano)**
   1. Abrí VS Code.
   2. Presioná `Ctrl + Shift + P` (en macOS: `Cmd + Shift + P`) para abrir la paleta de comandos.
   3. Escribí `Git: Clone` y elegí esa opción.
   4. Pegá la URL del repo cuando te la pida:
      ```
      https://github.com/Williamhrz/Examen_3_senales_y_sistemas.git
      ```
   5. Elegí la carpeta donde querés guardarlo y presioná **Open** cuando VS Code te pregunte si querés abrir el repo clonado.
   6. Para abrir la terminal integrada: menú `Terminal > New Terminal`, o con el atajo `Ctrl + Ñ` (en macOS: `Ctrl + \``). Ahí ya quedás parado en la carpeta del repo y podés seguir con el paso 2.

2. **Entorno virtual e instalación**
   ```bash
   python -m venv .venv
   # Windows (CMD): .venv\Scripts\activate
   # Windows (PowerShell): .venv\Scripts\Activate.ps1
   # Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Kernel de Jupyter** — con el `.venv` activado, registralo para que los notebooks lo usen:
   ```bash
   python -m ipykernel install --user --name examen3 --display-name "Python (examen3)"
   ```
   Esto crea el kernel **Python (examen3)** apuntando al Python del `.venv` que creaste en el paso 2 (el que tiene `numpy`, `scipy`, `matplotlib` y `control` instalados).

4. **Abrir y ejecutar** los notebooks en VS Code y elegir ese kernel:
   1. Abrí cualquier `.ipynb` de `parte_II/` o `parte_III/`.
   2. Arriba a la derecha hacé clic en el selector de kernel (si dice `Select Kernel`, hacele clic).
   3. Elegí **Python (examen3)** — verificá que sea el del `.venv` (VS Code lo muestra como `Python (examen3)` o con la ruta `.venv/bin/python` / `.venv\Scripts\python.exe`).
   4. Si no te aparece, presioná `Ctrl + Shift + P` → `Notebook: Select Notebook Kernel` → `Python Environments...` y elegí el del `.venv`.
   5. Ejecutá las celdas de arriba hacia abajo; las figuras se regeneran en `parte_II/figuras/` y `parte_III/figuras/`.

## Contenido

- **Parte I** (informe PDF): teoría de Laplace/Z, estabilidad, realimentación, filtros.
- **Parte II**: Laplace, Transformada Z, inversas, realimentación/Routh/rlocus.
- **Parte III**: Butterworth, polos/ceros, IIR vs FIR (Hamming), efectos no ideales.
