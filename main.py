import pandas as pd
import psycopg2

# 1. Подключаемся к базе данных demo
try:
    conn = psycopg2.connect(
        host="localhost",
        database="demo",
        user="postgres",
        password="RedLiner0611"
    )
    print("Успешное подключение к базе данных!")

    # 2. SQL-запрос № 3
    sql_query = """
        SELECT 
            r.route_no, 
            r.departure_airport, 
            r.arrival_airport, 
            a.airport_name->>'ru' AS departure_airport_name, 
            f.actual_arrival 
        FROM bookings.routes AS r 
        JOIN bookings.airports_data AS a
            ON a.airport_code = r.departure_airport 
        JOIN bookings.flights AS f 
            ON f.route_no = r.route_no 
        WHERE f.status = 'Arrived' 
        ORDER BY f.actual_arrival DESC 
        LIMIT 20;
    """

    # 3. Выполняем запрос и сохраняем в DataFrame
    df = pd.read_sql_query(sql_query, conn)

    df['actual_arrival'] = df['actual_arrival'].astype(str).str.replace('+00:00', '+00', regex=False)


    # 4. Сохраняем результат в файл pgadmin.csv в корне проекта
    df.to_csv('pgadmin.csv', index=False, encoding='utf-8')
    print("Файл pgadmin.csv успешно создан!")
    print("Количество строк в файле:", len(df))

except Exception as e:
    print("Произошла ошибка:", e)

finally:
    if 'conn' in locals():
        conn.close()