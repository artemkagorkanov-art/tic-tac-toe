import random
import pygame
import pygame_menu.themes
import MENU

pygame.init()
WIDTH = 600
HEIGHT = 600
FPS = 144
fields = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' '],
]
player_side = 'x'
comp_side = 'o'
state = 'menu'
CELL_SIZE = 200


# Шаг компьютера
def copm_step():
    while True:
        row, column = random.randint(0, 2), random.randint(0, 2)
        if fields[row][column] != ' ':
            continue
        else:
            fields[row][column] = comp_side
            break


# Функция рисования крестиков и ноликов
def draw_tic_tac_toe():
    for i in range(3):
        for j in range(3):
            if fields[i][j] == "x":
                pygame.draw.line(screen, "black", (j * 200 + 5, i * 200 + 5), (j * 200 + 195, i * 200 + 195), 3)
                pygame.draw.line(screen, "black", (j * 200 + 195, i * 200 + 5), (j * 200 + 5, i * 200 + 195), 3)
            elif fields[i][j] == "o":
                pygame.draw.circle(screen, "black", (j * 200 + 100, i * 200 + 100), 90, 3)


# Функция отключения меню и перехода к игре
def disable():
    global state
    mainMenu.disable()
    state = 'game'
    screen.fill('white')


# Функция выбора стороны
def set_side(_, side):
    global player_side, comp_side
    if side:
        player_side = 'x'
        comp_side = 'o'
    else:
        comp_side = 'x'
        player_side = 'o'


# Функция рисования сетки
def draw_grid():
    for i in range(1, 3):
        pygame.draw.line(screen, 'BLACK', (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), 3)
        pygame.draw.line(screen, 'BLACK', (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), 3)


# Функция определения победы(Если победителя нету, то return None возвращает координаты выигрышной позиции)
def win_check():
    for side in 'xo':
        for row in range(3):
            if fields[row].count(side) == 3:
                return ((0, row), (1, row), (2, row))
        for column in range(3):
            if fields[0][column] == fields[1][column] == fields[2][column] == side:
                return ((column, 0), (column, 1), (column, 2))

    if fields[0][0] == fields[1][1] == fields[2][2] in 'xo':
        return ((0, 0), (1, 1), (2, 2))
    if fields[0][2] == fields[1][1] == fields[2][0] in 'xo':
        return ((0, 2), (1, 1), (2, 0))

    return None


# Рисование линии выигрыша
def draw_win(win):
    if win:
        for x, y in win:
            pygame.draw.rect(screen, "green", (x * 200, y * 200, 200, 200))


# Основной цикл игры
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Крестики-нолики')
clock = pygame.time.Clock()
mainMenu = MENU.Menu(screen, pygame_menu.themes.THEME_BLUE)
mainMenu.add.selector('Сторона: ', [('Крестики', True), ('Нолики', False)], onchange=set_side)
mainMenu.add.button('Играть', disable)
mainMenu.add.button('Выход', quit)

run = True
while run:
    events = pygame.event.get()

    if state == 'menu':
        mainMenu.flip(events)
    elif state == 'game':
        draw_grid()
        draw_tic_tac_toe()
        win = win_check()
        draw_win(win)
        if win:
            pygame.display.set_caption(
                'Победил игрок' if fields[win[0][1]][win[0][
                    0]] == player_side else 'Победил компьютер')  # Отвечает за надпись, кто победил (Если зн. выигрышной комбинации соответ., player_side то...)

        for event in events:
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    mainMenu.enable()
                    state = 'menu'
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if fields[pos[1] // 200][pos[0] // 200] == " ":
                    fields[pos[1] // 200][pos[0] // 200] = player_side
                    copm_step()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
