import turtle


def draw_pithagoras_tree(branch_len, level, angle):
    if level == 0:
        return

    turtle.forward(branch_len)
    turtle.right(angle)
    draw_pithagoras_tree(branch_len * 0.75, level - 1, angle)
    turtle.left(2 * angle)
    draw_pithagoras_tree(branch_len * 0.75, level - 1, angle)
    turtle.right(angle)
    turtle.backward(branch_len)


def main():
    try:
        level = int(
            input("Введіть рівень рекурсії (рекомендовано від 5 до 10): ")
        )
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return

    screen = turtle.Screen()
    screen.setup(width=800, height=600)
    screen.title("Фрактал: Дерево Піфагора")

    turtle.speed(0)
    turtle.left(90)
    turtle.up()
    turtle.backward(200)
    turtle.down()
    turtle.color("green")
    turtle.pensize(2)

    initial_branch_len = 100
    branch_angle = 30

    print("Малюю дерево... Зачекайте.")
    draw_pithagoras_tree(initial_branch_len, level, branch_angle)

    print("Малювання завершено! Закрийте графічне вікно для виходу.")
    screen.mainloop()


if __name__ == "__main__":
    main()