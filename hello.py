import sys
from datetime import datetime

if len(sys.argv) < 2:
    print("Error: Please provide your name.")
    sys.exit(1)

name = sys.argv[1]

current_time = datetime.now().astimezone()

formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S %Z")

print(f"Hello {name}, right now the time is {formatted_time}")
