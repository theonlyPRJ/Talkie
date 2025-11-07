import mysql.connector

hostname = input("Enter Host Name: ")
username = input("Enter Username: ")
password = input("Enter Password: ")

# MySQL connection details
mydb = mysql.connector.connect(
    host=hostname,
    user=username,
    password=password
)

mycursor = mydb.cursor()

def display_menu():
    print("\nMenu:")
    print("1. Select database")
    print("2. Insert data into a table")
    print("3. Update data in a table")
    print("4. Delete data from a table")
    print("5. Display a table")
    print("6. Exit")

def select_database():
    global mydb  # Declare mydb as global to modify it
    database_name = input("Enter the database name: ")
    mydb.database = database_name  # Set the database to use

def insert_data():
    table_name = input("Enter the table name: ")
    column_names = input("Enter column names separated by commas: ").split(",")
    values = input("Enter values separated by commas: ").split(",")
    placeholders = ("%s," * len(column_names))[:-1]
    sql = f"INSERT INTO {table_name} ({','.join(column_names)}) VALUES ({placeholders})"
    mycursor.execute(sql, values)
    mydb.commit()
    print("Data inserted successfully!")

def update_data():
    table_name = input("Enter the table name: ")
    column_name = input("Enter the column to update: ")
    new_value = input("Enter the new value: ")
    condition = input("Enter the condition (WHERE clause): ")
    sql = f"UPDATE {table_name} SET {column_name} = %s WHERE {condition}"
    mycursor.execute(sql, (new_value,))
    mydb.commit()
    print("Data updated successfully!")

def delete_data():
    table_name = input("Enter the table name: ")
    condition = input("Enter the condition (WHERE clause): ")
    sql = f"DELETE FROM {table_name} WHERE {condition}"
    mycursor.execute(sql)
    mydb.commit()
    print("Data deleted successfully!")

def display_table():
    table_name = input("Enter the table name: ")
    sql = f"SELECT * FROM {table_name}"
    mycursor.execute(sql)
    result = mycursor.fetchall()
    print("\nTable data:")
    for row in result:
        print(row)

while True:
    display_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        select_database()
    elif choice == "2":
        insert_data()
    elif choice == "3":
        update_data()
    elif choice == "4":
        delete_data()
    elif choice == "5":
        display_table()
    elif choice == "6":
        break
    else:
        print("Invalid choice. Please try again.")

mydb.close()
