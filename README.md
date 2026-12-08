# Taller — Análisis de Sistemas Dinámicos y Procesamiento de Señales

Valor: 20 % (último examen) · Modalidad: grupos de máximo 2 estudiantes ·
Herramientas: Python (SciPy, NumPy, Matplotlib, control).

Entrega: informe técnico en PDF + archivos de código fuente
(`.ipynb` de `parte_II/` y `parte_III/` + figuras generadas).

> ✅ Estado de la simulación (verificado 2026-12-08): los 7 notebooks se
> ejecutaron de principio a fin **sin errores ni advertencias** y regeneraron
> las 22 figuras de `parte_II/figuras/` y `parte_III/figuras/`.

## Estructura del proyecto

```
Examen_3/
├── requirements.txt          # dependencias directas del proyecto
├── utils.py                  # (copia de respaldo de helpers de graficado)
├── parte_II/                 # Parte II: Análisis de sistemas dinámicos (40 pts)
│   ├── utils.py              # helpers de graficado polo-cero (el que se usa)
│   ├── ej1_laplace.ipynb     # Ej. 1: Laplace, sistema continuo
│   ├── ej2_z.ipynb           # Ej. 2: Transformada Z, sistema discreto
│   ├── ej3_inversas.ipynb    # Ej. 3: Inversas Laplace/Z (fracciones parciales)
│   ├── ej4_realimentado.ipynb# Ej. 4: Realimentación, Routh-Hurwitz, rlocus
│   └── figuras/              # PNG generados por los notebooks (13 archivos)
├── parte_III/                # Parte III: DSP y diseño de filtros (40 pts)
│   ├── ej5_filtros.ipynb     # Ej. 5: Butterworth pasa-bajas fc=100 Hz
│   ├── ej6_pz_filtros.ipynb  # Ej. 6: Polos/ceros, estabilidad, freqz
│   ├── ej7_no_ideales.ipynb  # Ej. 7: IIR vs FIR (Hamming), no idealidades
│   └── figuras/              # PNG generados por los notebooks (9 archivos)
└── "Taller ...pdf"           # enunciado original
```

## Parte I — Investigación y fundamentación teórica (20 pts)

Se desarrolla en el informe técnico (PDF): diferencias tiempo
continuo/discreto, Laplace, Z, relación Laplace-Z por muestreo, polos y ceros,
estabilidad (BIBO/interna/asintótica), realimentación positiva/negativa, lugar
de las raíces, causalidad y estabilidad discreta, filtros digitales, FIR vs IIR,
tipos de filtro (pasa-bajas/altas/banda/rechaza-banda), respuesta ideal vs
práctica, efectos no ideales (banda de transición, rizado, atenuación finita,
distorsión de fase, retardo), etc.

---

## Instalación en Windows (paso a paso)

Todo lo siguiente se hace en **Windows 10 u 11**. Solo necesitas hacerlo
**una vez** por computador. Hay dos consolas posibles y los comandos cambian
ligeramente entre ellas:

- **Símbolo del sistema (CMD)**: búscalo en Inicio como `cmd`.
- **PowerShell**: búscalo en Inicio como `PowerShell`.

Cuando un paso difiera, se indican las dos versiones. Si tu usuario de Windows
tiene espacios o tildes (p. ej. `C:\Users\María José\...`), **siempre pon la
ruta entre comillas dobles**: `"C:\Users\María José\Examen_3"`.

### 0. Requisitos

| Requisito | Versión recomendada | Por qué |
|---|---|---|
| Windows | 10 / 11 de 64 bits | — |
| Python | **3.12.x** (64 bits) | Las versiones de `requirements.txt` están probadas con Python 3.12–3.14. Si instalas otro, usa 3.12 o superior |
| Espacio en disco | ~1 GB libre | El entorno virtual con NumPy/SciPy/Matplotlib ocupa eso |
| VS Code (recomendado) | última estable | Para abrir y correr los `.ipynb` sin pelear con Jupyter |

### 1. Instalar Python

1. Ve a [python.org/downloads](https://www.python.org/downloads/), descarga
   **Python 3.12.x (Windows installer, 64-bit)**.
2. Ejecuta el instalador. **MUY IMPORTANTE**: en la primera pantalla marca la
   casilla **`Add python.exe to PATH`** (abajo) antes de darle a *Install Now*.
   Sin eso, los comandos `py` y `python` no funcionarán en la consola.
3. Verifica la instalación. Abre CMD o PowerShell y escribe:
   ```cmd
   py --version
   ```
   Debe responder algo como `Python 3.12.7`. Si dice *«"py" no se reconoce
   como comando»*, repite el paso 2 (o usa `python --version` en su lugar).
   En el resto de esta guía se usa `py`, que es el lanzador oficial de Python
   en Windows; si `py` no te funciona pero `python` sí, sustitúyelo.

### 2. Copiar el proyecto a tu PC y ubicar la consola en esa carpeta

1. Copia la carpeta `Examen_3` donde quieras, por ejemplo a
   `D:\Universidad\Examen_3` o a `C:\Users\TuNombre\Documents\Examen_3`.
2. Abre CMD o PowerShell **en esa carpeta**. La forma más fácil:
   - Abre la carpeta en el Explorador de Windows,
   - haz clic en la **barra de direcciones** (donde dice la ruta),
   - escribe `cmd` y pulsa Enter (abre CMD ahí mismo), o escribe
     `powershell` y pulsa Enter (abre PowerShell ahí mismo).
   - Alternativa manual: si el proyecto está en otra **letra de unidad**
     (p. ej. tu consola está en `C:\` y el proyecto en `D:\`), primero cambia
     de unidad escribiendo solo la letra con dos puntos:
     ```cmd
     D:
     ```
     y luego entra a la carpeta:
     ```cmd
     cd "D:\Universidad\Examen_3"
     ```
     En CMD, si quieres hacerlo en un solo comando, usa el modificador `/d`:
     ```cmd
     cd /d "D:\Universidad\Examen_3"
     ```
3. Confirma que estás en el lugar correcto listando el contenido:
   ```cmd
   dir
   ```
   Debes ver `requirements.txt`, `parte_II`, `parte_III`, etc.

### 3. Crear el entorno virtual (`venv`)

El entorno virtual es una carpeta (`.venv`) con su propio Python y sus propias
librerías, para no mezclar este taller con otros proyectos. Se crea **una sola
vez**:

```cmd
py -m venv .venv
```

Esto crea la carpeta `.venv` dentro de `Examen_3` (tarda ~1 minuto y no muestra
casi nada en pantalla; es normal). Si tu antivirus pregunta, permite la
operación: solo crea archivos dentro del proyecto.

### 4. Activar el entorno virtual

Cada vez que vayas a trabajar en el taller, **primero activa** el entorno en la
consola que estés usando:

- En **CMD**:
  ```cmd
  .venv\Scripts\activate.bat
  ```
- En **PowerShell**:
  ```powershell
  .venv\Scripts\Activate.ps1
  ```

Sabrás que funcionó porque al inicio de la línea aparece `(.venv)`, así:

```cmd
(.venv) D:\Universidad\Examen_3>
```

> ⚠️ Si PowerShell dice *«la ejecución de scripts está deshabilitada»*, es el
> permiso de seguridad (ExecutionPolicy). Solución (una sola vez), en un
> PowerShell **abierto como administrador** (clic derecho → *Ejecutar como
> administrador*):
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```
> Pulsa `S` (Sí) cuando pregunte, cierra esa ventana y vuelve a activar en tu
> consola normal. Alternativa sin tocar permisos: trabaja con **CMD** en vez
> de PowerShell.

Para **desactivar** el entorno al terminar (opcional):

```cmd
deactivate
```

### 5. Instalar las dependencias

Con el entorno **activado** (`(.venv)` visible), instala las librerías
exactas del taller:

```cmd
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

Esto instala `numpy`, `scipy`, `matplotlib`, `control`, `sympy` e `ipykernel`
(tarda varios minutos la primera vez; verás barras de progreso, es normal).
Verifica que quedaron bien:

```cmd
py -c "import numpy, scipy, matplotlib, control, sympy; print('Todo instalado OK')"
```

Debe imprimir `Todo instalado OK` sin errores.

> ℹ️ Se usa `py -m pip` (y no `pip` a secas) a propósito: garantiza que el
> paquete se instale **dentro del `.venv` activado** y no en otro Python del
> sistema.

### 6. Registrar el kernel para los notebooks (una sola vez)

Para que VS Code / Jupyter usen el entorno del taller dentro de los
`.ipynb`:

```cmd
py -m ipykernel install --user --name=taller_senales --display-name "Python (Taller Senales)"
```

### 7. Abrir y correr los notebooks (recomendado: VS Code)

**Opción A — VS Code (la más fácil en Windows):**

1. Abre VS Code → *Archivo → Abrir carpeta* → selecciona `Examen_3`.
2. Instala la extensión **Jupyter** de Microsoft (VS Code la sugiere sola al
   abrir un `.ipynb`).
3. Abre, por ejemplo, `parte_II\ej1_laplace.ipynb`.
4. Arriba a la derecha, en el selector de kernel, elige
   **Python (Taller Senales)**. Si no aparece, elige *Seleccionar kernel →
   Entornos de Python →* el que diga `.venv`.
5. Pulsa **Run All** (doble flecha ▶▶ arriba del notebook) o ejecuta celda
   por celda con `Shift + Enter`.
6. Repite para los 7 notebooks. Cada uno guarda sus figuras solo en su
   carpeta `figuras/`.

**Opción B — Jupyter en el navegador:**

```cmd
py -m pip install notebook
py -m jupyter notebook
```

Se abre el navegador; navega a `parte_II/` o `parte_III/`, abre cada notebook
y usa *Run All*. (Requiere haber activado el `.venv` antes, paso 4.)

### 8. Qué esperar al correr cada notebook

| Notebook | Qué calcula | Figuras que regenera |
|---|---|---|
| `parte_II\ej1_laplace.ipynb` | H(s)=(2s+5)/(s²+5s+6), polos −2,−3, cero −2.5, h(t), escalón, polo en SPD | `ej1_pz`, `ej1_impulso`, `ej1_escalon`, `ej1_polo_spd` |
| `parte_II\ej2_z.ipynb` | H(z), polos 0.8/0.4, cero −0.5, ROC \|z\|>0.8, impulso/escalón, polo fuera del círculo | `ej2_pz`, `ej2_impulso`, `ej2_escalon`, `ej2_polo_fuera` |
| `parte_II\ej3_inversas.ipynb` | Fracciones parciales A y B, h(t), h[n], estabilidad | `ej3_A_pz`, `ej3_A_impulso`, `ej3_B_pz`, `ej3_B_impulso` |
| `parte_II\ej4_realimentado.ipynb` | T(s) lazo cerrado, Routh-Hurwitz (estable 0<K<240), rlocus, K=240 marginal | `ej4_rlocus` (+ polos LC impresos) |
| `parte_III\ej5_filtros.ipynb` | Señal 30+120+250 Hz, fs=1000, Butterworth orden 4 fc=100, espectros, MSE vs 30 Hz | `ej5_senal_tiempo`, `ej5_espectro`, `ej5_filtrada_tiempo`, `ej5_espectros_comp` |
| `parte_III\ej6_pz_filtros.ipynb` | Filtro A estable / B inestable, impulso, magnitud y fase | `ej6_pz`, `ej6_impulso`, `ej6_freq` |
| `parte_III\ej7_no_ideales.ipynb` | IIR Butterworth vs FIR Hamming orden 50, transición/atenuación/fase, salidas | `ej7_mag_fase`, `ej7_salidas` |

Si algún notebook muestra `... OK` / `=== Fin EjN ===` al final de su salida,
corrió completo. Las figuras aparecen en `parte_II\figuras\` y
`parte_III\figuras\` (se sobrescriben en cada ejecución, es lo esperado).

---

## Solución de problemas frecuentes (Windows)

| Síntoma | Causa probable | Solución |
|---|---|---|
| `"py" no se reconoce como comando` | No se marcó *Add python.exe to PATH* | Reinstala Python marcando la casilla, o usa `python` en vez de `py` |
| `No se encuentra requirements.txt` | La consola no está en `Examen_3` | Repite el paso 2 (`cd /d "D:\...\Examen_3"` y `dir` para comprobar) |
| PowerShell bloquea `Activate.ps1` | ExecutionPolicy restringida | Ver paso 4 (RemoteSigned) o usa CMD |
| `pip` instala pero el notebook no ve las librerías | Kernel equivocado | Selecciona el kernel **Python (Taller Senales)** o el `.venv` (pasos 6–7) |
| `ModuleNotFoundError: control` | Se corrió con otro Python | Activa el `.venv` (paso 4) y reinstala (paso 5) |
| Ventana del antivirus / SmartScreen | Falsos positivos con `.venv` | Permite la operación; todo queda dentro del proyecto |
| Figuras no se actualizan | Notebook abierto desde otra carpeta | Abre el `.ipynb` desde su carpeta (`parte_II\` o `parte_III\`) y re-ejecuta |

---

## Consideraciones generales (del enunciado)

- Incluir procedimiento matemático y justificación (no solo salidas del software).
- Contrastar resultados numéricos con cálculos analíticos.
- Cada gráfica: título, ejes, unidades e interpretación técnica.
- Código organizado y comentado.
- Informe con portada, introducción, objetivos, marco teórico, desarrollo,
  resultados, análisis, conclusiones y **≥ 5 referencias bibliográficas
  académicas** citadas.
