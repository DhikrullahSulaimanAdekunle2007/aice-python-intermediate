# 1. Local variable accessed inside its function
def show_local():
    student_name = "Dhikrullah"
    print(f"Local variable: {student_name}")


# 2. Global variable read inside a function
university = "Osun State University"

def show_university():
    print(f"Global variable: {university}")


# 3. Global variable modified using the global keyword
counter = 0

def increase_counter():
    global counter
    counter += 1
    print(f"Counter: {counter}")


show_local()
show_university()

increase_counter()
increase_counter()
increase_counter()
