import pandas as pd
import numpy as np
from scipy import stats
import joblib
import os

def cargar_y_limpiar_datos(ruta_archivo):
    """
    Carga el dataset, realiza limpieza básica y guarda una versión serializada con Joblib
    para cargas más rápidas en futuros análisis.
    """
    print(f"Cargando datos desde: {ruta_archivo}")
    df = pd.read_excel(ruta_archivo)
    
    # Limpieza básica
    df['fecha_registro'] = pd.to_datetime(df['fecha_registro'])
    df = df.dropna() # Eliminar nulos por seguridad operativa
    
    # Guardar un caché procesado con Joblib para buenas prácticas
    ruta_cache = ruta_archivo.replace('.xlsx', '_procesado.pkl')
    joblib.dump(df, ruta_cache)
    print(f"Caché guardado en: {ruta_cache}")
    
    return df

def generar_reporte_operaciones(df, ruta_salida):
    """
    Genera el archivo para el Área de Operaciones con métricas calculadas vía NumPy.
    """
    columnas = [
        'fecha_registro', 'planta', 'caudal_entrada_m3_d', 
        'DBO_entrada_mg_L', 'DBO_salida_mg_L', 
        'energia_aeracion_kWh', 'lodos_generados_kg_d'
    ]
    df_ops = df[columnas].copy()
    
    # Uso de NumPy para calcular un ratio de eficiencia de remoción de DBO
    df_ops['eficiencia_remocion_dbo_%'] = np.where(
        df_ops['DBO_entrada_mg_L'] > 0,
        ((df_ops['DBO_entrada_mg_L'] - df_ops['DBO_salida_mg_L']) / df_ops['DBO_entrada_mg_L']) * 100,
        0
    )
    
    df_ops.to_csv(ruta_salida, index=False)
    print(f"Reporte de Operaciones generado: {ruta_salida}")

def generar_reporte_ambiental(df, ruta_salida):
    """
    Genera el archivo para Gestión Ambiental, usando SciPy para detectar 
    anomalías (outliers) en el DBO de salida.
    """
    columnas = [
        'fecha_registro', 'planta', 'DBO_salida_mg_L', 'cumplimiento_norma'
    ]
    df_amb = df[columnas].copy()
    
    # Uso de SciPy para calcular el Z-score e identificar valores atípicos críticos
    z_scores = np.abs(stats.zscore(df_amb['DBO_salida_mg_L']))
    df_amb['alerta_outlier'] = z_scores > 3 # Marca True si es una anomalía estadística
    
    df_amb.to_csv(ruta_salida, index=False)
    print(f"Reporte Ambiental generado: {ruta_salida}")