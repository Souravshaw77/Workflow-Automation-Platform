import pymysql

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="root123",
    database="flowforge",
)

print("Connected successfully!")

connection.close()