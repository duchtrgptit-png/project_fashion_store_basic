import mysql.connector

def connect():
    db = mysql.connector.connect(
        host ='localhost',
        user ='root',
        password = '21082007',
        database ='fashion_store'

    )

    return db