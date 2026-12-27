import tkinter as tk
import random

# Настройки
WIDTH = 400
HEIGHT = 400
DIRECTIONS = ["Up", "Down", "Left", "Right"]
CELL_SIZE = 10
DELAY = 120

# Окно
root = tk.Tk()
root.title("Змейка | Счёт: 0")
root.resizable(False, False)

canvas = tk.Canvas(
    root, width=WIDTH, height=HEIGHT,
    bg="black", highlightthickness=0
)
canvas.pack()

# Выводим окно поверх PyCharm и забираем фокус клавиатуры
root.lift()
root.attributes("-topmost", True)
root.after_idle(root.attributes, "-topmost", False)
root.focus_force()
canvas.focus_set()

# Функция создания змейки из 3 сегментов в случайной точке поля (полностью внутри границ)
def create_snake():
    # Голова ставится не левее 2-й клетки (x >= 20), чтобы два сегмента хвоста слева точно поместились в поле
    head_x = random.randint(2, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
    head_y = random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
    return [
        (head_x, head_y),
        (head_x - CELL_SIZE, head_y),
        (head_x - 2 * CELL_SIZE, head_y)
    ]

# Переменные
snake = create_snake()
direction = "Right"
score = 0
game_over = False

# Еда
def create_food():
    while True:
        x = random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
        y = random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
        if (x, y) not in snake:
            return (x, y)

food = create_food()

# Отрисовка еды
def draw_food():
    canvas.create_rectangle(
        food[0], food[1],
        food[0] + CELL_SIZE, food[1] + CELL_SIZE,
        fill="red"
    )

# Отрисовка змейки
def draw_snake():
    for segment in snake:
        canvas.create_rectangle(
            segment[0], segment[1],
            segment[0] + CELL_SIZE,
            segment[1] + CELL_SIZE,
            fill="green",
            outline="darkgreen"
        )

# Движение змейки
def move_snake():
    head_x, head_y = snake[0]

    if direction == "Up":
        new_head = (head_x, head_y - CELL_SIZE)
    elif direction == "Down":
        new_head = (head_x, head_y + CELL_SIZE)
    elif direction == "Left":
        new_head = (head_x - CELL_SIZE, head_y)
    elif direction == "Right":
        new_head = (head_x + CELL_SIZE, head_y)

    snake.insert(0, new_head)

    if not check_food_collision():
        snake.pop()

# Проверка на еду
def check_food_collision():
    global food, score
    if snake[0] == food:
        score += 1
        food = create_food()
        return True
    return False

# Проверка на столкновение со стенами
def check_wall_collision():
    head_x, head_y = snake[0]
    return (
        head_x < 0 or head_x >= WIDTH or
        head_y < 0 or head_y >= HEIGHT
    )

# Проверка на столкновение с собой
def check_self_collision():
    return snake[0] in snake[1:]

# Завершение игры
def end_game():
    global game_over
    game_over = True
    canvas.create_text(
        WIDTH // 2, HEIGHT // 2 - 15,
        text=f"Игра окончена! Счёт: {score}",
        fill="white",
        font=("Arial", 22)
    )
    canvas.create_text(
        WIDTH // 2, HEIGHT // 2 + 20,
        text="Нажмите ПРОБЕЛ для перезапуска",
        fill="gray",
        font=("Arial", 14)
    )

# Перезапуск игры (змейка появляется в новом случайном месте)
def restart_game():
    global snake, direction, score, game_over, food
    snake = create_snake()
    direction = "Right"
    score = 0
    game_over = False
    food = create_food()
    canvas.delete("all")
    draw_food()
    draw_snake()
    update_title()
    root.after(DELAY, game_loop)

# Управление (стрелки, WASD и пробел на любой раскладке)
def on_key_press(event):
    global direction
    code = event.keycode

    if game_over:
        if code == 32 or event.keysym == "space":
            restart_game()
        return

    if code in (38, 87) and direction != "Down":
        direction = "Up"
    elif code in (40, 83) and direction != "Up":
        direction = "Down"
    elif code in (37, 65) and direction != "Right":
        direction = "Left"
    elif code in (39, 68) and direction != "Left":
        direction = "Right"

root.bind_all("<KeyPress>", on_key_press)

# Обновление заголовка
def update_title():
    root.title(f"Змейка | Счёт: {score}")

# Игровой цикл
def game_loop():
    if game_over:
        return

    move_snake()

    if check_wall_collision() or check_self_collision():
        end_game()
        return

    canvas.delete("all")
    draw_food()
    draw_snake()
    update_title()
    root.after(DELAY, game_loop)

# Старт игры
draw_food()
draw_snake()
root.after(DELAY, game_loop)
root.mainloop()
