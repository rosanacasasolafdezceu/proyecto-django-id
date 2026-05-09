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


def consulta_indicadores():
    query = """
    SELECT
        p.nombre_pais,
        ROUND(SUM(f.valor), 2) AS inversion_total
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador IN ('CONS_PRIV', 'CONS_PUB')
    GROUP BY p.nombre_pais
    ORDER BY inversion_total DESC
    LIMIT 10;
    """
    return exQuery(query)


def consulta_relacion_gasto_investigadores():
    query = """
    SELECT
        p.nombre_pais,
        SUM(CASE WHEN f.id_indicador IN ('CONS_PUB', 'CONS_PRIV') THEN f.valor ELSE 0 END) AS gasto_total_id,
        SUM(CASE WHEN f.id_indicador = 'PERS' THEN f.valor ELSE 0 END) AS personal_total_id
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador IN ('CONS_PUB', 'CONS_PRIV', 'PERS')
    GROUP BY p.nombre_pais
    HAVING gasto_total_id > 0 
       AND personal_total_id > 0
    ORDER BY gasto_total_id DESC;
    """
    return exQuery(query)


def consulta_inversion_innovacion():
    query = """
    SELECT
        p.nombre_pais,
        SUM(CASE WHEN f.id_indicador IN ('CONS_PUB', 'CONS_PRIV') THEN f.valor ELSE 0 END) AS inversion_total_id,
        AVG(CASE WHEN f.id_indicador = 'INNOV' THEN f.valor ELSE NULL END) AS nivel_medio_innovacion
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador IN ('CONS_PUB', 'CONS_PRIV', 'INNOV')
    GROUP BY p.nombre_pais
    HAVING inversion_total_id > 0
       AND nivel_medio_innovacion IS NOT NULL
    ORDER BY inversion_total_id DESC;
    """
    return exQuery(query)


def consulta_inversion_publica_privada():
    query = """
    SELECT
        p.nombre_pais,
        SUM(CASE WHEN f.id_indicador = 'CONS_PRIV' THEN f.valor ELSE 0 END) AS inversion_privada,
        SUM(CASE WHEN f.id_indicador = 'CONS_PUB' THEN f.valor ELSE 0 END) AS inversion_publica
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador IN ('CONS_PRIV', 'CONS_PUB')
    GROUP BY p.nombre_pais
    HAVING inversion_privada > 0 AND inversion_publica > 0
    ORDER BY inversion_privada DESC;
    """
    return exQuery(query)


def consulta_personal_id():
    query = """
    SELECT
        p.nombre_pais,
        SUM(f.valor) AS personal_total_id
    FROM fact_id_europa f
    JOIN dim_pais p ON f.id_pais = p.id_pais
    WHERE f.id_indicador = 'PERS'
    GROUP BY p.nombre_pais
    ORDER BY personal_total_id DESC;
    """
    return exQuery(query)