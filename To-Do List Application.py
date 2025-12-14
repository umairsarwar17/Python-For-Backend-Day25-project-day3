tasks = []

while True:
    task = input("Enter task (or exit): ")
    if task == "exit":
        break
    tasks.append(task)

print("\nYour Tasks:")
for t in tasks:
    print("-", t)
