import mysql.connector as con
import os
import pandas as pd

def connect():
    """Connect to MySQL database using environment variables."""
    conn = None
    try:
        conn = con.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            port=int(os.environ.get('DB_PORT', '3306')),
            database=os.environ.get('DB_NAME', 'id_europa_final'),
            user=os.environ.get('DB_USER', 'root'),
            password=os.environ.get('DB_PASSWORD', ''),
            charset='utf8mb4'
        )
        if conn.is_connected():
            print('Connected to MySQL database')
        else:
            print('Connection failed.')

    except Exception as e:
        print("error in connection",e)

 
    return conn

def exQuery (q):
    mydb = None
    try:
        mydb = connect()
        if mydb is None or not mydb.is_connected():
            return []

        print(mydb.is_connected())
        query = q
        mycursor=mydb.cursor()    
        mycursor.execute(query)
        resultado=mycursor.fetchall()
        return resultado
    except Exception as e:
        print('Error ejecutando consulta:', e)
        return []
    finally:
        if mydb is not None and mydb.is_connected():
            mydb.close()

def exQueryDataframe(q):
    mydb = None
    try:
        mydb = connect()
        if mydb is None or not mydb.is_connected():
            return pd.DataFrame()

        result_dataFrame = pd.read_sql(q,mydb)
        return result_dataFrame
    except Exception as e:
        print('Error ejecutando consulta dataframe:', e)
        return pd.DataFrame()
    finally:
        if mydb is not None and mydb.is_connected():
            mydb.close()


def consulta_indicadores(anio):
    query = f"""
    SELECT
        p.nombre_pais,
        ROUND(SUM(f.valor), 2) AS inversion_total
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador IN ('CONS_PRIV', 'CONS_PUB')
      AND f.anio = {anio}
    GROUP BY p.nombre_pais
    ORDER BY inversion_total DESC
    LIMIT 10;
    """
    return exQuery(query)


def consulta_relacion_gasto_investigadores(anio):
    query = f"""
    SELECT
        p.nombre_pais,
        ROUND(SUM(CASE WHEN f.id_indicador IN ('CONS_PUB', 'CONS_PRIV') THEN f.valor ELSE 0 END), 2) AS gasto_total_id,
        ROUND(SUM(CASE WHEN f.id_indicador = 'PERS' THEN f.valor ELSE 0 END), 2) AS personal_total_id
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador IN ('CONS_PUB', 'CONS_PRIV', 'PERS')
      AND f.anio = {anio}
    GROUP BY p.nombre_pais
    HAVING gasto_total_id > 0 
       AND personal_total_id > 0
    ORDER BY gasto_total_id DESC;
    """
    return exQuery(query)


def consulta_inversion_innovacion(anio):
    query = f"""
    SELECT
        p.nombre_pais,
        ROUND(SUM(CASE 
            WHEN f.id_indicador IN ('CONS_PUB', 'CONS_PRIV') 
             AND f.anio = {anio}
            THEN f.valor 
            ELSE 0 
        END), 2) AS inversion_total_id,

        ROUND(AVG(CASE 
            WHEN f.id_indicador = 'INNOV' 
            THEN f.valor 
            ELSE NULL 
        END), 2) AS nivel_innovacion

    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais

    WHERE f.id_indicador IN ('CONS_PUB', 'CONS_PRIV', 'INNOV')

    GROUP BY p.nombre_pais

    HAVING inversion_total_id > 0
       AND nivel_innovacion IS NOT NULL

    ORDER BY inversion_total_id DESC;
    """
    return exQuery(query)


def consulta_inversion_publica_privada(anio):
    query = f"""
    SELECT
        p.nombre_pais,
        ROUND(SUM(CASE WHEN f.id_indicador = 'CONS_PRIV' THEN f.valor ELSE 0 END), 2) AS inversion_privada,
        ROUND(SUM(CASE WHEN f.id_indicador = 'CONS_PUB' THEN f.valor ELSE 0 END), 2) AS inversion_publica
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador IN ('CONS_PRIV', 'CONS_PUB')
      AND f.anio = {anio}
    GROUP BY p.nombre_pais
    HAVING inversion_privada > 0 AND inversion_publica > 0
    ORDER BY inversion_privada DESC
    LIMIT 10;
    """
    return exQuery(query)


def consulta_personal_id(anio):
    query = f"""
    SELECT
        p.nombre_pais,
        ROUND(SUM(f.valor), 2) AS personal_total_id
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador = 'PERS'
      AND f.anio = {anio}
    GROUP BY p.nombre_pais
    HAVING personal_total_id > 0
    ORDER BY personal_total_id DESC
    LIMIT 10;
    """
    return exQuery(query)

def consulta_lista_paises():
    query = """
    SELECT nombre_pais
    FROM dim_pais
    ORDER BY nombre_pais;
    """
    return exQuery(query)


def consulta_evolucion_inversion_privada(nombre_pais):
    nombre_pais = nombre_pais.replace("'", "''")

    query = f"""
    SELECT
        f.anio,
        f.valor
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador = 'CONS_PRIV'
      AND p.nombre_pais = '{nombre_pais}'
    ORDER BY f.anio;
    """
    return exQuery(query)

def consulta_media_europea():
    query = """
    SELECT
        anio,
        AVG(valor) AS media_europea
    FROM fact_id_europa
    WHERE id_indicador = 'CONS_PRIV'
    GROUP BY anio
    ORDER BY anio;
    """
    return exQuery(query)