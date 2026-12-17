from datetime import datetime

name = input("Enter your name: ")

current_time = datetime.now().astimezone()

formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S %Z")

print(f"Hello {name}, right now the time is {formatted_time}")
