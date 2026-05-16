class Calculator:
    """Клас Калкулатор с история на изчисленията."""

    def __init__(self):
        self.history = []
        self.last_result = 0

    def calculate(self, num1, operator, num2):
        """Изпълнява основна аритметична операция и записва в историята."""
        result = None

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                raise ValueError("Грешка: Деление на нула!")
            result = num1 / num2
        elif operator == "%":
            if num2 == 0:
                raise ValueError("Грешка: Деление на нула!")
            result = num1 % num2
        elif operator == "**":
            result = num1 ** num2
        else:
            raise ValueError(f"Непознат оператор: {operator}")

        self.last_result = result
        expression = f"{num1} {operator} {num2} = {result}"
        self.history.append(expression)
        return result

    def get_history(self):
        """Връща цялата история на изчисленията."""
        if not self.history:
            return "Историята е празна."
        result = "\n--- История на изчисленията ---\n"
        for i, entry in enumerate(self.history, 1):
            result += f"{i}. {entry}\n"
        return result

    def clear_history(self):
        """Изчиства историята на изчисленията."""
        self.history = []
        self.last_result = 0
        return "Историята е изчистена."

    def get_stats(self):
        """Връща статистика: брой операции и последен резултат."""
        return (
            f"Брой операции: {len(self.history)}\n"
            f"Последен резултат: {self.last_result}"
        )
