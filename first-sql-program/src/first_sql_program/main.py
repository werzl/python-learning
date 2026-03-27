import mysql.connector

def create_database(cursor, db_name: str):
    print(f"Creating DB with name {db_name}...")
        
    cursor.execute(f"CREATE DATABASE {db_name}")
    
    
def show_databases(cursor):
    print("Showing databases")
    cursor.execute("SHOW DATABASES")
    
    for x in cursor:
        print(x)


def create_customers_table(cursor):
    print("Creating table with name customers")
    cursor.execute("CREATE TABLE customers (name VARCHAR(255), address VARCHAR(255))")


def show_tables(cursor):
    print("Showing tables")
    cursor.execute("SHOW TABLES")
    
    result = cursor.fetchall()
    
    if (len(result) == 0):
        print("No tables found")
        return;
    
    for x in result:
        print(x)


def main():
    print("\nConnecting to DB...")
    mydb = mysql.connector.connect(
		host="localhost",
		user="root",
		password="", # TODO: Pull from env var
		database="firstsqlprogram"
	)
    cursor = mydb.cursor()
    show_databases(cursor)
    # create_customers_table
    show_tables(cursor)


if (__name__ == "__main__"):
	main()