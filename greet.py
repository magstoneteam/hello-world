from datetime import date

def greet(name):
    today = date.today()
    print(f"Hello, {name}! Today is {today}.")

if __name__ == "__main__":
    greet("World")
