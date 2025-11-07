import random
import os

def run_program(program_path):
    """Executes the specified Python program."""
    os.system("python " + program_path)

# Choose a random number between 1 and 4
chosen_number = random.randint(1, 4)

# Execute different code based on the chosen number
if chosen_number == 1:
    print("I, the computer, have decided that you will use translate and transcribe.")
    run_program("transcriber.py")
elif chosen_number == 2:
    print("I, the computer, have decided that you will use basic DDL commands.")
    run_program("Basic.py")
elif chosen_number == 3:
    print("I, the computer, have decided that you will use basic DML commands.")
    run_program("DML.py")
elif chosen_number == 4:
    for i in range(5, 0, -1):
        print(f"Countdown: {i}")
    print("I, the computer, have decided that you will go outside and sit in the sunshine.")
else:
    print("Invalid number chosen.")