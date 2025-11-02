from mysql.connector import connect, Error

try:
    with connect (
        host="127.0.0.1",       
        port=3307,
        user="myuser",
        password="mypassword",
        database="library"
    ) as connection:
        create_db_query = "CREATE DATABASE IF NOT EXISTS `library`"
        with connection.cursor() as cursor:
            cursor.execute(create_db_query)
        print("Database 'library' ensured to exist.")

        with connection.cursor() as cursor:
            cursor.execute("SHOW DATABASES")
            databases = cursor.fetchall()
            print("Databases:")
            for db in databases:
                print(f"- {db[0]}")
        with connection.cursor() as cursor:
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print("Tables in 'library' database:")
            for table in tables:
                print(f"- {table[0]}")

except Error as e:
    print(f"Error: {e}")




