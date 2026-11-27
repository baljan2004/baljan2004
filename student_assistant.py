
# STUDENT ASSISTANT
# ЖИ көмегімен жасалған оқу жобасы

tasks = []

print("=" * 40)
print("       STUDENT ASSISTANT")
print("=" * 40)

name = input("Студенттің аты: ")

while True:
    print("\n1. Тапсырма қосу")
    print("2. Тапсырмаларды көру")
    print("3. Тапсырманы орындау")
    print("4. Бағдарламадан шығу")

    choice = input("\nТаңдауыңыз: ")

    if choice == "1":
        task = input("Тапсырма атауы: ")
        tasks.append({"name": task, "done": False})
        print("Тапсырма қосылды!")

    elif choice == "2":
        print("\nТапсырмалар тізімі:")
        if not tasks:
            print("Тапсырмалар әлі жоқ.")
        for i, task in enumerate(tasks, 1):
            status = "Орындалды" if task["done"] else "Орындалмады"
            print(f"{i}. {task['name']} - {status}")

    elif choice == "3":
        if not tasks:
            print("Алдымен тапсырма қосыңыз.")
            continue

        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task['name']}")

        try:
            number = int(input("Тапсырма нөмірі: "))
            if 1 <= number <= len(tasks):
                tasks[number - 1]["done"] = True
                print("Тапсырма орындалды!")
            else:
                print("Қате нөмір!")
        except ValueError:
            print("Сан енгізіңіз!")

    elif choice == "4":
        print(f"\nСау бол, {name}!")
        break

    else:
        print("Қате таңдау!")
