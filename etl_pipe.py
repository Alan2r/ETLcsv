import pyodbc
import pandas as pd

#  CONEXIÓN, EXTRACCIÓN, TRANSFORMACIÓN Y CARGA  
try:
    # CONEXIÓN A LA BASE DE DATOS
    conn_str = (
        r'DRIVER={ODBC Driver 18 for SQL Server};' 
         r'SERVER=localhost;'
        r'DATABASE=analisis_opiniones;'
        r'Trusted_Connection=yes;'
        r'TrustServerCertificate=yes'
    )
    cnxn = pyodbc.connect(conn_str)
    print("Conexión a la base de datos establecida con éxito.")

    # LECTURA DE ARCHIVOS CSV 
    print("\nIniciando la lectura de archivos CSV...")
    df_clientes = pd.read_csv('clientes.csv')
    df_productos = pd.read_csv('productos.csv')
    df_fuentes = pd.read_csv('fuentes.csv')
    df_encuestas = pd.read_csv('encuestas.csv')
    df_comentarios = pd.read_csv('comentarios_sociales.csv')
    df_resenas = pd.read_csv('resenas_web.csv')

    # PROCESAMIENTO DE DATOS 
    print("\nIniciando la transformación de datos")
    df_clientes.drop_duplicates(inplace=True)
    df_productos.drop_duplicates(inplace=True)
    df_fuentes.drop_duplicates(inplace=True)
    df_encuestas.drop_duplicates(inplace=True)
    df_comentarios.drop_duplicates(inplace=True)
    df_resenas.drop_duplicates(inplace=True)
    df_clientes['edad'] = pd.to_numeric(df_clientes['edad'])
    df_productos['precio'] = pd.to_numeric(df_productos['precio'])

    #  LOAD
    print("\n  cargando  datos")
    cursor = cnxn.cursor()

    # Carga  tabla de Fuentes 
    print("Cargando datos en la tabla 'Fuentes' ")
    for index, row in df_fuentes.iterrows():
          cursor.execute("INSERT INTO Fuentes (id_fuente, nombre, tipo) VALUES (?, ?, ?)",
                       row['id_fuente'], row['nombre'], row['tipo'])
    cnxn.commit()

    # Carga  tabla de Clientes
    print("Cargando datos en la tabla 'Clientes' ")
    for index, row in df_clientes.iterrows():
          cursor.execute("INSERT INTO Clientes (id_cliente, nombre, email, edad) VALUES (?, ?, ?, ?)",
                       row['id_cliente'], row['nombre'], row['email'], row['edad'])
    cnxn.commit()

    # Carga  tabla de Productos
    print("Cargando datos en la tabla 'Productos' ")
    for index, row in df_productos.iterrows():
          cursor.execute("INSERT INTO Productos (id_producto, descripcion, existencias, precio) VALUES (?, ?, ?, ?)",
                       row['id_producto'], row['descripcion'], row['existencias'], row['precio'])
    cnxn.commit()

    # Carga  tabla de Encuestas
    print("Cargando datos en la tabla 'Encuestas' ")
    for index, row in df_encuestas.iterrows():
         cursor.execute("INSERT INTO Encuestas (id_encuesta, id_cliente, id_fuente, fecha_encuesta, calificacion, comentario) VALUES (?, ?, ?, ?, ?, ?)",
                       row['id_encuesta'], row['id_cliente'], row['id_fuente'], row['fecha_encuesta'], row['calificacion'], row['comentario'])
    cnxn.commit()

    # Carga  tabla de Comentarios Sociales
    print("Cargando datos en la tabla 'Comentarios_sociales' ")
    for index, row in df_comentarios.iterrows():
        cursor.execute("INSERT INTO Comentarios_sociales (id_comentario, id_cliente, id_producto, id_fuente, fecha_comentario, texto_comentario) VALUES (?, ?, ?, ?, ?, ?)",
                       row['id_comentario'], row['id_cliente'], row['id_producto'], row['id_fuente'], row['fecha_comentario'], row['texto_comentario'])
    cnxn.commit()

    # Carga tabla de Reseñas Web
    print("Cargando datos en la tabla 'Resenas_web' ")
    for index, row in df_resenas.iterrows():
        cursor.execute("INSERT INTO Resenas_web (id_resena, id_cliente, id_producto, id_fuente, fecha_resena, calificacion, titulo_resena, texto_resena) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                       row['id_resena'], row['id_cliente'], row['id_producto'], row['id_fuente'], row['fecha_resena'], row['calificacion'], row['titulo_resena'], row['texto_resena'])
    cnxn.commit()

    print("\nCarga de datos completada con éxito.")

except pyodbc.Error as e:
     print(f"Error al conectar a SQL Server o al cargar datos: {e}")
except FileNotFoundError as e:
    print(f"Error: Archivo no encontrado.  {e}")
finally:
    if 'cnxn' in locals() and cnxn.is_connected():
        cnxn.close()
        print("\nConexión cerrada.")