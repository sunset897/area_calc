from shapes import Shapes
import datetime
import os

HISTORY_FILE = "calculations_history.txt"


def print_colored(text, color):
    colors = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "purple": "\033[95m",
        "reset": "\033[0m"
    }
    print(f"{colors.get(color, '')}{text}{colors['reset']}")


def save_to_history(calculation, result):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {calculation} = {result}\n")


def show_history():
    if not os.path.exists(HISTORY_FILE):
        print_colored("История пуста", "yellow")
        return

    print_colored("\nПОСЛЕДНИЕ ВЫЧИСЛЕНИЯ:", "purple")
    print("-" * 50)
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
        # Показываем последние 10 записей
        for line in lines[-10:]:
            print(line.strip())
    print("-" * 50)


def get_measurement():
    print_colored("Единицы измерения: 1 - метры, 2 - сантиметры", "blue")
    choice = input("Выберите (1/2): ")
    return "см" if choice == "2" else "м"


def show_menu():
    print_colored("\n" + "=" * 50, "green")
    print_colored("КАЛЬКУЛЯТОР ПЛОЩАДЕЙ И ОБЪЕМОВ", "green")
    print_colored("=" * 50, "green")
    print("1.Площадь круга")
    print("2.Площадь прямоугольника")
    print("3.Площадь треугольника")
    print("4.Объем шара")
    print("5.Объем цилиндра")
    print("6.Объем куба")
    print_colored("7. Показать историю", "purple")
    print("0.Выход")


def main():
    while True:
        show_menu()
        choice = input("Выбери фигуру: ")

        if choice == "7":
            show_history()
            continue

        if choice == "0":
            print_colored("Спасибо за использование! До встречи!", "green")
            break

        unit = get_measurement()

        if choice == "1":
            r = float(input(f"Радиус круга ({unit}): "))
            if unit == "см":
                r = Shapes.convert_to_meters(r, "см")
            result = Shapes.circle_area(r)
            save_to_history(f"Круг (r={r * 100 if unit == 'см' else r}{unit})", f"{result:.2f} м²")
            print_colored(f"Площадь круга = {result:.2f} м²", "yellow")

        elif choice == "2":
            w = float(input(f"Ширина ({unit}): "))
            h = float(input(f"Высота ({unit}): "))
            if unit == "см":
                w = Shapes.convert_to_meters(w, "см")
                h = Shapes.convert_to_meters(h, "см")
            result = Shapes.rectangle_area(w, h)
            save_to_history(f"Прямоугольник ({w * 100 if unit == 'см' else w}x{h * 100 if unit == 'см' else h}{unit})",
                            f"{result:.2f} м²")
            print_colored(f"Площадь прямоугольника = {result:.2f} м²", "yellow")

        elif choice == "3":
            b = float(input(f"Основание ({unit}): "))
            h = float(input(f"Высота ({unit}): "))
            if unit == "см":
                b = Shapes.convert_to_meters(b, "см")
                h = Shapes.convert_to_meters(h, "см")
            result = Shapes.triangle_area(b, h)
            save_to_history(
                f"Треугольник (осн={b * 100 if unit == 'см' else b}, выс={h * 100 if unit == 'см' else h}{unit})",
                f"{result:.2f} м²")
            print_colored(f"Площадь треугольника = {result:.2f} м²", "yellow")

        elif choice == "4":
            r = float(input(f"Радиус шара ({unit}): "))
            if unit == "см":
                r = Shapes.convert_to_meters(r, "см")
            result = Shapes.sphere_volume(r)
            save_to_history(f"Шар (r={r * 100 if unit == 'см' else r}{unit})", f"{result:.2f} м³")
            print_colored(f"Объем шара = {result:.2f} м³", "yellow")

        elif choice == "5":
            r = float(input(f"Радиус цилиндра ({unit}): "))
            h = float(input(f"Высота цилиндра ({unit}): "))
            if unit == "см":
                r = Shapes.convert_to_meters(r, "см")
                h = Shapes.convert_to_meters(h, "см")
            result = Shapes.cylinder_volume(r, h)
            save_to_history(f"Цилиндр (r={r * 100 if unit == 'см' else r}, h={h * 100 if unit == 'см' else h}{unit})",
                            f"{result:.2f} м³")
            print_colored(f"✅ Объем цилиндра = {result:.2f} м³", "yellow")

        elif choice == "6":
            s = float(input(f"Сторона куба ({unit}): "))
            if unit == "см":
                s = Shapes.convert_to_meters(s, "см")
            result = Shapes.cube_volume(s)
            save_to_history(f"Куб (сторона={s * 100 if unit == 'см' else s}{unit})", f"{result:.2f} м³")
            print_colored(f"Объем куба = {result:.2f} м³", "yellow")

        else:
            print_colored("Не понял, выбери 1-7 или 0", "red")


if __name__ == "__main__":
    main()