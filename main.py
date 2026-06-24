class StudyPlanner:
    def __init__(self):
        self.tasks_stack = []
        self.help_queue = []

    def show_study_menu(self):
        print("\nМеню управления учёбой:")
        print("1. Добавить задачу")
        print("2. Выполнить задачу (удалить последнюю)")
        print("3. Показать список задач")
        print("4. Вернуться в главное меню")

    def show_help_menu(self):
        print("\nМеню очереди на помощь:")
        print("1. Добавить человека в очередь")
        print("2. Обслужить первого в очереди")
        print("3. Показать очередь")
        print("4. Вернуться в главное меню")

    def manage_study_tasks(self):
        while True:
            self.show_study_menu()
            choice = input("Выберите действие: ").strip()

            if choice == "1":
                task = input("Введите задачу для учёбы: ").strip()
                if task:
                    self.tasks_stack.append(task)
                    print(f"Задача '{task}' добавлена в стек.")

            elif choice == "2":
                if not self.tasks_stack:
                    print("Нет задач для выполнения.")
                else:
                    task = self.tasks_stack.pop()
                    print(f"Задача '{task}' выполнена.")

            elif choice == "3":
                if not self.tasks_stack:
                    print("Список задач пуст.")
                else:
                    print("\nТекущие задачи (последняя добавленная будет первой выполненной):")
                    for i, task in enumerate(reversed(self.tasks_stack), 1):
                        print(f"{i}. {task}")

            elif choice == "4":
                break

            else:
                print("Некорректный выбор. Пожалуйста, попробуйте снова.")

    def manage_help_queue(self):
        while True:
            self.show_help_menu()
            choice = input("Выберите действие: ").strip()

            if choice == "1":
                person = input("Введите имя человека для добавления в очередь: ").strip()
                if person:
                    self.help_queue.append(person)
                    print(f"Человек '{person}' добавлен в очередь.")

            elif choice == "2":
                if not self.help_queue:
                    print("Очередь пуста.")
                else:
                    person = self.help_queue.pop(0)
                    print(f"Оказана помощь {person}. Он обслужен.")

            elif choice == "3":
                if not self.help_queue:
                    print("Очередь пуста.")
                else:
                    print("\nТекущая очередь на помощь:")
                    for i, person in enumerate(self.help_queue, 1):
                        print(f"{i}. {person}")

            elif choice == "4":
                break

            else:
                print("Некорректный выбор. Пожалуйста, попробуйте снова.")

def main():
    planner = StudyPlanner()

    print("Добро пожаловать в программу планирования учёбы!")

    while True:
        print("\nГлавное меню:")
        print("1. Управлять задачами (используется стек - последняя добавленная задача выполняется первой)")
        print("2. Управлять очередью на помощь (используется очередь - обслуживается первый в очереди)")
        print("3. Выйти")

        choice = input("Выберите режим работы: ").strip()

        if choice == "1":
            planner.manage_study_tasks()
        elif choice == "2":
            planner.manage_help_queue()
        elif choice == "3":
            print("Выход из программы. Хорошего дня!")
            break
        else:
            print("Некорректный выбор. Пожалуйста, попробуйте снова.")

if __name__ == "__main__":
    main()
