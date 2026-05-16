from models import Calculator


def print_menu():
    print("\n=============================")
    print("        КАЛКУЛАТОР")
    print("=============================")
    print("Оператори: +  -  *  /  %  **")
    print("Команди:")
    print("  'history' -> история")
    print("  'clear'   -> изчисти история")
    print("  'stats'   -> статистика")
    print("  'exit'    -> изход")
    print("=============================")


def get_number(prompt):
    """Взима число от потребителя с проверка."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Грешка: Моля въведете валидно число.")


def main():
    calc = Calculator()
    print_menu()

    while True:
        print()
        user_input = input("Въведете число или команда: ").strip().lower()

        # Проверка за команди
        if user_input == "exit":
            print("Довиждане!")
            break
        elif user_input == "history":
            print(calc.get_history())
            continue
        elif user_input == "clear":
            print(calc.clear_history())
            continue
        elif user_input == "stats":
            print(calc.get_stats())
            continue
        elif user_input == "menu":
            print_menu()
            continue

        # Опит за парсване на число
        try:
            num1 = float(user_input)
        except ValueError:
            print("Непозната команда. Въведете число или команда (history, clear, stats, exit).")
            continue

        # Оператор
        operator = input("Въведете оператор (+, -, *, /, %, **): ").strip()

        # Второ число
        num2 = get_number("Въведете второ число: ")

        # Изчисление
        try:
            result = calc.calculate(num1, operator, num2)

            # Форматиране на резултата
            if isinstance(result, float) and result.is_integer():
                result_str = str(int(result))
            else:
                result_str = f"{result:.6f}".rstrip("0").rstrip(".")

            print(f"\nРезултат: {num1} {operator} {num2} = {result_str}")

        except ValueError as e:
            print(f"\n{e}")

        # Предложи използване на последния резултат
        use_last = input("\nИзползвай резултата в следващото изчисление? (Y/n): ").strip().lower()
        if use_last in ("д", "да", "y", "Y", "yes"):
            operator2 = input("Въведете оператор: ").strip()
            num3 = get_number("Въведете число: ")
            try:
                result2 = calc.calculate(calc.last_result, operator2, num3)
                print(f"Резултат: {calc.last_result} {operator2} {num3} = {result2}")
            except ValueError as e:
                print(f"\n{e}")


if __name__ == "__main__":
    main()
