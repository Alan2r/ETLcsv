import pyodbc
import pandas as pd

def cargar_datos_en_tabla(cursor, df, nombre_tabla, id_columna):
    """
    Carga datos desde un DataFrame de pandas a la tabla de SQL Server.
    Ignora los registros que ya existen para evitar errores de clave duplicada.
    """
    print(f"Cargando datos en la tabla '{nombre_tabla}'...")
    for _, row in df.iterrows():
        # Verificar si existe la clave primaria
        check_query = f"SELECT {id_columna} FROM {nombre_tabla} WHERE {id_columna} = ?"
        cursor.execute(check_query, row[id_columna])
        
        if cursor.fetchone() is None:
            # Si no existe, se inserta
            cols = ', '.join(df.columns)
            placeholders = ', '.join(['?' for _ in df.columns])
            insert_query = f"INSERT INTO {nombre_tabla} ({cols}) VALUES ({placeholders})"
            cursor.execute(insert_query, tuple(row))
        else:
            print(f"Advertencia: El ID {row[id_columna]} ya existe en la tabla '{nombre_tabla}'. Se ignoró la inserción.")
    

    cursor.commit()


try:
    # Conexión a la base de datos
    conn_str = (
        r'DRIVER={ODBC Driver 18 for SQL Server};' 
        r'SERVER=localhost;'
        r'DATABASE=analisis_opiniones;'
        r'Trusted_Connection=yes;'
        r'TrustServerCertificate=yes'
    )
    cnxn = pyodbc.connect(conn_str)
    print("Conexión a la base de datos establecida con éxito.")

    # Extracción de datos de  CSV
    print("\nIniciando la lectura de archivos CSV...")
    df_clientes = pd.read_csv('clientes.csv')
    df_productos = pd.read_csv('productos.csv')
    df_fuentes = pd.read_csv('fuentes.csv')
    df_encuestas = pd.read_csv('encuestas.csv')
    df_comentarios = pd.read_csv('comentarios_sociales.csv')
    df_resenas = pd.read_csv('resenas_web.csv')
    
    # Transformación de datos: Limpieza y ajuste de tipos
    print("\nIniciando la transformación de datos...")
    for df in [df_clientes, df_productos, df_fuentes, df_encuestas, df_comentarios, df_resenas]:
        df.drop_duplicates(inplace=True)
    
    df_clientes['edad'] = pd.to_numeric(df_clientes['edad'])
    df_productos['precio'] = pd.to_numeric(df_productos['precio'])

    # Carga 
    cursor = cnxn.cursor()
    print("\nIniciando la carga de datos...")

    cargar_datos_en_tabla(cursor, df_fuentes, 'Fuentes', 'id_fuente')
    cargar_datos_en_tabla(cursor, df_clientes, 'Clientes', 'id_cliente')
    cargar_datos_en_tabla(cursor, df_productos, 'Productos', 'id_producto')
    cargar_datos_en_tabla(cursor, df_encuestas, 'Encuestas', 'id_encuesta')
    cargar_datos_en_tabla(cursor, df_comentarios, 'Comentarios_sociales', 'id_comentario')
    cargar_datos_en_tabla(cursor, df_resenas, 'Resenas_web', 'id_resena')

    print("\nProceso ETL completado con éxito.")

except FileNotFoundError as e:
    print(f"Error: Archivo no encontrado. Por favor, asegúrate de que todos los archivos CSV existen. Detalle: {e}")
except pyodbc.Error as e:
    print(f"Error al conectar a SQL Server o al cargar datos. Detalle: {e}")
except Exception as e:
    print(f"Ocurrió un error inesperado. Detalle: {e}")
finally:
    if 'cnxn' in locals() and cnxn:
        cnxn.close()
        print("\nConexión a la base de datos cerrada.")
