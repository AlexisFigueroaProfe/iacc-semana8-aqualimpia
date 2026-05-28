import os
from procesamiento import cargar_y_limpiar_datos, generar_reporte_operaciones, generar_reporte_ambiental

def main():
    # Definición de rutas relativas basadas en la estructura del proyecto
    ruta_entrada = os.path.join('..', 'data', 'dataset_set_A_aguas_residuales.xlsx')
    ruta_ops = os.path.join('..', 'output', 'reporte_operaciones.csv')
    ruta_amb = os.path.join('..', 'output', 'reporte_ambiental.csv')
    
    # Asegurar que el directorio de output exista
    os.makedirs(os.path.join('..', 'output'), exist_ok=True)
    
    print("Iniciando pipeline de datos - AquaLimpia S.A.")
    
    try:
        # 1. Cargar datos
        df = cargar_y_limpiar_datos(ruta_entrada)
        
        # 2. Generar salidas requeridas
        generar_reporte_operaciones(df, ruta_ops)
        generar_reporte_ambiental(df, ruta_amb)
        
        print("Pipeline ejecutado exitosamente.")
        
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo en la ruta {ruta_entrada}. Verifica que el Excel esté en la carpeta 'data/'.")
    except Exception as e:
        print(f"Error inesperado durante la ejecución: {e}")

if __name__ == "__main__":
    main()