import logging
logging.basicConfig(filename="errors.log", level=logging.ERROR)
try:
    number = int(input("enter a number: "))
    print(100/number)
except ZeroDivisionError:
    print("You cannot divide by zero")
except ValueError:
    print("Please enter a valid integer")
except Exception as e:
    logging.error(f"failed: {e}")
