import pygame

# Инициализировать библиотеку Pygame
pygame.init()

# Создать окно размером 800×600 точек (или пикселей)
screen = pygame.display.set_mode((800, 600))
# Задать окну заголовок
pygame.display.set_caption('Пример графического окна Pygame')


running = True

# Описание главного цикла игры
# Этот цикл работает до тех пор, пока пользователь не закроет окно
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.draw.line(screen, (0, 128, 0), (100, 100), (700, 500), 5)
    pygame.draw.rect(screen, (255, 0, 0), (300, 200, 200, 200))
    pygame.display.update()

# Деинициализирует все модули Pygame, которые были инициализированы ранее
pygame.quit()
