import os

def run_program(program_path):
    """Executes the specified Python program."""
    os.system("python " + program_path)

while True:
    print("Menu:")
    print("1. Translate and Transcribe whatever you say")
    print("2. Execute Basic DDL commands using your voice")
    print("3. Execute DML commands")
    print("4. Let the computer choose for you")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        run_program("transcriber.py")
    elif choice == "2":
        run_program("Basic.py")
    elif choice == "3":
        run_program("DML.py")
    elif choice == "4":
        run_program("randomizer.py")
    elif choice == "5":
        break  # Exit the loop
    else:
        print("Invalid choice. Please try again.")
