import csv

TODOS_FILE = "todos.csv"

todos = []

def menu():
    print("\n--- Lista de tareas ---")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Eliminar tarea")
    print("4. Salir")

def main():
    load_todos()

    while True:
        menu()
        choice = input("Elige una opcion: ").strip()

        if choice == "1":
            title = input("Titulo de la nueva tarea: ").strip()
            if title:
                add_one_task(title)
                save_todos()
                print(f'Tarea "{title}" agregada.')
            else:
                print("El titulo no puede estar vacio.")

        elif choice == "2":
           print_list()

        elif choice == "3":
            print_list()
            if todos:
                raw_number = input("Numero de la tarea a eliminar: ").strip()
                if raw_number.isdigit() and 1 <= int(raw_number) <= len(todos):
                    removed = todos[int(raw_number) - 1]
                    delete_task(int(raw_number))
                    save_todos()
                    print(f'Tarea "{removed}" eliminada.')
                else:
                    print("Numero invalido.")

        elif choice == "4":
            save_todos()
            print("Tareas guardadas. Hasta luego!")
            break

        else:
            print("Opcion no reconocida.")


def add_one_task(title):
    todos.append(title)

def delete_task(number):
    todos.pop(number - 1)

def print_list():
    if not todos:
        print("No hay tareas pendientes.")
        return
    for position, title in enumerate(todos, start=1):
        print(f"{position}. {title}")    

def save_todos():
    with open(TODOS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for title in todos:
            writer.writerow([title])


def load_todos():
    try:
        with open(TODOS_FILE, "r", newline="", encoding="utf-8") as file:
            for row in csv.reader(file):
                if row:
                    todos.append(row[0])

    except FileNotFoundError:
        pass

if __name__ == "__main__":
    main()