import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración de estilo visual para el informe
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 10, 'figure.dpi': 150})

# ==============================================================================
# 1. CARGA Y PROCESAMIENTO DE DATOS: MATRIZ 3x3 (TABLA 1)
# ==============================================================================
df_matriz = pd.read_csv('datos_matriz.csv') 

# Conversión automática de masa en gramos (m) a fuerza en Newtons (F = m/1000 * 9.81)
df_matriz['Fuerza_N'] = (df_matriz['Fuerza_g'] / 1000) * 9.81

columnas_r = ['Corrida_1_Rigida', 'Corrida_2_Blanda', 'Corrida_3_Rigida', 'Corrida_4_Blanda']
for col in columnas_r:
    # Reemplaza comas por puntos si vinieron como texto y convierte a numero (float)
    df_matriz[col] = pd.to_numeric(df_matriz[col].astype(str).str.replace(',', '.'), errors='coerce')

# Promedio de resistencia por celda y por tipo de superficie (en kΩ)
df_matriz['R_Promedio_Rigida'] = (df_matriz['Corrida_1_Rigida'] + df_matriz['Corrida_3_Rigida']) / 2
df_matriz['R_Promedio_Blanda'] = (df_matriz['Corrida_2_Blanda'] + df_matriz['Corrida_4_Blanda']) / 2

# ==============================================================================
# 2. ANÁLISIS ESTADÍSTICO INTER-CELDA (MEDIA Y DESVÍO ESTÁNDAR)
# ==============================================================================
stats_rigida = df_matriz.groupby('Fuerza_N')['R_Promedio_Rigida'].agg(['mean', 'std']).reset_index()
stats_blanda = df_matriz.groupby('Fuerza_N')['R_Promedio_Blanda'].agg(['mean', 'std']).reset_index()

print("=== ESTADÍSTICAS EN SUPERFICIE RÍGIDA (Resistencia en kΩ) ===")
print(stats_rigida.to_string(index=False))

print("\n=== ESTADÍSTICAS EN SUPERFICIE BLANDA (Resistencia en kΩ) ===")
print(stats_blanda.to_string(index=False))

# Cálculo de Sensibilidad S_RP global (desde la fuerza mínima a la máxima)
f_min = stats_rigida['Fuerza_N'].min()
f_max = stats_rigida['Fuerza_N'].max()

# Sensibilidad Global en Superficie Rígida
R0_rigida = stats_rigida.loc[stats_rigida['Fuerza_N'] == f_min, 'mean'].values[0]
Rmax_rigida = stats_rigida.loc[stats_rigida['Fuerza_N'] == f_max, 'mean'].values[0]
S_RP_rigida = ((Rmax_rigida - R0_rigida) / R0_rigida) / ((f_max - f_min) / f_min)

# Sensibilidad Global en Superficie Blanda (Goma EVA)
R0_blanda = stats_blanda.loc[stats_blanda['Fuerza_N'] == f_min, 'mean'].values[0]
Rmax_blanda = stats_blanda.loc[stats_blanda['Fuerza_N'] == f_max, 'mean'].values[0]
S_RP_blanda = ((Rmax_blanda - R0_blanda) / R0_blanda) / ((f_max - f_min) / f_min)

print(f"\nSensibilidad Global S_RP (Superficie Rígida): {S_RP_rigida:.4f}")
print(f"Sensibilidad Global S_RP (Superficie Blanda): {S_RP_blanda:.4f}")

# ==============================================================================
# 3. GRÁFICA 1: R vs F Y COMPARACIÓN RÍGIDA VS BLANDA CON BARRAS DE ERROR
# ==============================================================================
plt.figure(figsize=(8, 5))

plt.errorbar(stats_rigida['Fuerza_N'], stats_rigida['mean'], yerr=stats_rigida['std'],
             fmt='-o', color='darkblue', capsize=5, label='Superficie Rígida (Media ± σ)')

plt.errorbar(stats_blanda['Fuerza_N'], stats_blanda['mean'], yerr=stats_blanda['std'],
             fmt='--s', color='crimson', capsize=5, label='Superficie Blanda - Goma EVA (Media ± σ)')

plt.title('Respuesta Piezorresistiva de la Matriz ($R$ vs $F$)')
plt.xlabel('Fuerza Aplicada [N]')
plt.ylabel('Resistencia [$k\Omega$]')
plt.yscale('log')  # Escala logarítmica para comportamiento piezorresistivo
plt.legend()
plt.tight_layout()
plt.savefig('grafico_R_vs_F_matriz.png')
plt.show()

# ==============================================================================
# 4. CARGA Y GRÁFICA 2: CICLADO Y DERIVA DE LA CELDA CENTRAL (TABLA 2)
# ==============================================================================
df_ciclado = pd.read_csv('datos_ciclado.csv')

plt.figure(figsize=(8, 5))
plt.plot(df_ciclado['Ciclo'], df_ciclado['F_20g'], '-o', label='Fuerza = 20 g (~0.2 N)', color='green')
plt.plot(df_ciclado['Ciclo'], df_ciclado['F_50g'], '-s', label='Fuerza = 50 g (~0.5 N)', color='orange')
plt.plot(df_ciclado['Ciclo'], df_ciclado['F_250g'], '-^', label='Fuerza = 250 g (~2.45 N)', color='purple')

plt.title('Ensayo de Ciclado y Deriva (Celda Central F2, C2 - 10 Ciclos)')
plt.xlabel('Número de Ciclo')
plt.ylabel('Resistencia [$k\Omega$]')
plt.xticks(df_ciclado['Ciclo'])
plt.legend()
plt.tight_layout()
plt.savefig('grafico_deriva_ciclado.png')
plt.show()