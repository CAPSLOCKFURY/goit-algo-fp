import turtle

def draw_tree(t, branch_length, level):
    # Базовий випадок рекурсії: якщо рівень 0, зупиняємось
    if level == 0:
        return

    # Малюємо стовбур (гілку)
    t.forward(branch_length)

    # Повертаємо направо для малювання правої підгілки
    angle = 45  # Кут розгалуження
    t.right(angle)

    # Рекурсивний виклик для правої гілки
    # Зменшуємо довжину наступної гілки
    draw_tree(t, branch_length * 0.7, level - 1)

    # Повертаємо наліво (на 2 * angle, щоб компенсувати поворот направо і повернути в інший бік)
    t.left(angle * 2)

    # Рекурсивний виклик для лівої гілки
    draw_tree(t, branch_length * 0.7, level - 1)

    # Повертаємо черепашку у вихідне положення (по центру)
    t.right(angle)

    # Повертаємось назад по стовбуру
    t.backward(branch_length)

def main():
    window = turtle.Screen()
    window.bgcolor("white")
    window.title("Фрактал 'Дерево Піфагора'")

    t = turtle.Turtle()
    t.color("brown")
    t.hideturtle()
    t.speed(0)
    t.pensize(2)

    t.left(90)

    window.tracer(0, 0)

    t.penup()
    t.goto(0, -200)
    t.pendown()

    try:
        recursion_level = int(window.textinput("Введення даних", "Введіть рівень рекурсії (рекомендовано 5-10):"))
    except (ValueError, TypeError):
        recursion_level = 7

    draw_tree(t, 100, recursion_level)

    window.update()

    window.mainloop()

if __name__ == "__main__":
    main()