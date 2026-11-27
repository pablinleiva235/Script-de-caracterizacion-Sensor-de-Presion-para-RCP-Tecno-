[readme_para_repositorio_github.md](https://github.com/user-attachments/files/35518267/readme_para_repositorio_github.md)
# Matriz de Sensores Piezorresistivos Flexibles (3×3) para Monitoreo de RCP

Desarrollo, fabricación mediante electrónica impresa (serigrafía) y caracterización electromecánica de una matriz de sensores de fuerza piezorresistivos flexibles de $3 \times 3$ nodos sobre sustrato de PET, diseñada para evaluar la magnitud y distribución espacial de compresiones torácicas en maniquíes de entrenamiento de Reanimación Cardiopulmonar (RCP).

## 📁 Estructura del Repositorio

El repositorio está dividido en dos secciones principales correspondientes al diseño CAD de las máscaras serigráficas y al procesamiento de datos de laboratorio:

### 1. Diseño CAD y Máscaras de Impresión (`/Diseño sensor piezorresistivo`)
Archivos fuente desarrollados en **KiCad 9.0** junto con las exportaciones en formato PDF listas para el revelado de pantallas serigráficas:
* `Diseño sensor piezorresistivo.kicad_pro` / `.kicad_pcb` / `.kicad_sch`: Archivos nativos del proyecto, esquemático y trazado de pistas en KiCad.
* `Diseño sensor piezorresistivo-F_Cu.pdf` & `B_Cu.pdf`: Máscaras de pistas conductoras (electrodos interdigitales superiores e inferiores).
* `Diseño sensor piezorresistivo-F_Mask.pdf`: Máscara de capa activa piezorresistiva.
* `Diseño sensor piezorresistivo-F_Silkscreen.pdf`: Serigrafía de referencia y etiquetado de nodos.
* `Diseño sensor piezorresistivo-Edge_Cuts.pdf`: Contorno de corte del sustrato.

### 2. Caracterización Experimental y Análisis (`/Caracterizacion`)
Datos crudos obtenidos en laboratorio y script de análisis estadístico:
* `datos_matriz.csv`: Registro de 108 mediciones de resistencia ($\text{k}\Omega$) evaluando los 9 nodos bajo tres cargas ($20\text{ g}$, $50\text{ g}$ y $250\text{ g}$) en 4 corridas alternadas sobre superficie rígida y superficie blanda (Goma EVA de $2\text{ mm}$).
* `datos_ciclado.csv`: Registro de ensayo de fatiga y deriva (*drift*) a lo largo de 10 ciclos de carga/descarga sobre la celda central (`F2_C2`).
* `procesamiento_rcp.py`: Script en Python que limpia los datos, convierte masas a fuerza ($F = m \cdot g$), calcula estadísticos descriptivos, obtiene la sensibilidad adimensional ($S_{RP}$) y exporta las gráficas.
* `grafico_R_vs_F_matriz.png`: Curva característica de resistencia vs. fuerza aplicada ($\text{Media} \pm \sigma$) comparando sustrato rígido y blando.
* `grafico_deriva_ciclado.png`: Evolución de la resistencia de la celda central a lo largo de los 10 ciclos.

---

## 🚀 Cómo Ejecutar el Script de Análisis

1. **Requisitos previos:** Tener instalado Python 3.8+ junto con las librerías científicas necesarias:
   ```bash
   python -m pip install pandas matplotlib seaborn numpy
   ```

2. **Ejecución:** Ubicarse en la carpeta de caracterización (donde residen los archivos `.csv`) y ejecutar:
   ```bash
   python procesamiento_rcp.py
   ```
   El script imprimirá en consola las tablas de media y desvío estándar por nivel de fuerza, la sensibilidad global $S_{RP}$, y actualizará las imágenes `.png`.

---

## 📊 Resumen de Resultados Experimentales

| Masa Aplicada | Fuerza [N] | Superficie Rígida ($\mu \pm \sigma$) [$\text{k}\Omega$] | Superficie Blanda ($\mu \pm \sigma$) [$\text{k}\Omega$] |
| :---: | :---: | :---: | :---: |
| **$20\text{ g}$** | $0,1962\text{ N}$ | $314,28 \pm 161,62$ | $253,56 \pm 229,47$ |
| **$50\text{ g}$** | $0,4905\text{ N}$ | $153,94 \pm 106,49$ | $89,17 \pm 80,46$ |
| **$250\text{ g}$** | $2,4525\text{ N}$ | $34,64 \pm 51,67$ | $33,95 \pm 50,50$ |

* **Sensibilidad Adimensional ($S_{RP}$):** $-0,0774$ (rígida) y $-0,0753$ (blanda), confirmando el comportamiento piezorresistivo inverso por efecto túnel independiente del sustrato de apoyo.
* **Saturación y Estabilidad:** A partir de cargas elevadas ($\ge 2,5\text{ kg}$ y compresión manual), la resistencia se estabiliza en torno a $2,15\text{ k}\Omega - 2,5\text{ k}\Omega$ con deriva despreciable, validando la viabilidad del sensor para el rango operativo de RCP ($100\text{ N} - 500\text{ N}$).
