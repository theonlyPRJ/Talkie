# import mysql.connector
import pymysql as mysql
import speech_recognition as sr

hostname = input("Enter Host Name: ")
username = input("Enter Username: ")
password = input("Enter Password: ")

# MySQL connection details
mydb = mysql.Connect(
    host=hostname,
    user=username,
    password=password
)

# Create a cursor object
mycursor = mydb.cursor()

# Speech recognition setup
r = sr.Recognizer()

def display_menu():
    print("Available commands:")
    print("- Say 'create database' followed by the database name.")
    print("- Say 'create table' followed by the table details.")
    print("- Say 'drop database' followed by the database name.")
    print("- Say 'drop table' followed by the table details.")
    print("- Say 'exit' to quit.")

def execute_voice_command():
    try:
        with sr.Microphone() as source:
            print("Speak your command:")
            audio = r.listen(source)
            command = r.recognize_google(audio)
            print(f'Command: {command}')

        # Process commands based on menu options
        if "create database" in command:
            database_name = command.split("create database")[1].strip()
            mycursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
            print(f"Database {database_name} created successfully.")
        elif "create table" in command:
            table_details = command.split("create table")[1].strip()
            print(table_details)
            mycursor.execute(table_details)
            print("Table created successfully.")
        elif "drop database" in command:
            database_name = command.split("drop database")[1].strip()
            mycursor.execute(f"DROP DATABASE IF EXISTS {database_name}")
            print(f"Database {database_name} deleted successfully.")
        elif "drop table" in command:
            table_details = command.split("drop table")[1].strip()
            mycursor.execute(table_details)
            print("Table deleted successfully.")
        elif "exit" in command:
            print("Exiting...")
            exit()
        else:
            print("Invalid command.")

        mydb.commit()  # Commit changes to the database

    except sr.UnknownValueError:
        print("Could not understand audio")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
    except mysql.Error as err:
        print("Error executing command:", err)
        mydb.rollback()  # Rollback changes in case of errors

while True:
    display_menu()
    execute_voice_command()
