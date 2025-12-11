import pygame
import random

pygame.init()

# --- BASIC SETTINGS ---
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Small Car Game")

clock = pygame.time.Clock()
fps = 60

font = pygame.font.SysFont(None, 40)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE  = (0, 100, 200)
RED   = (200, 0, 0)


# --- YOUR ORIGINAL CAR CLASS (used as data model) ---
class Car:
    def __init__(self, brand, model, year, color):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.speed = 0

    def accelerate(self, amount):
        self.speed += amount

    def brake(self, amount):
        self.speed -= amount
        if self.speed < 0:
            self.speed = 0

    def repaint(self, new_color):
        self.color = new_color

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}, color: {self.color}")


# --- SPRITES ---
class CarSprite(pygame.sprite.Sprite):
    def __init__(self, car_obj, x, y):
        super().__init__()
        self.car = car_obj
        self.image = pygame.Surface((50, 80))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = 6  # movement speed

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

        # keep inside screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH


class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, speed=5):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.y = y
        self.speed = speed

    def update(self):
        self.rect.y += self.speed


def draw_text(text, x, y, color=WHITE):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))


def reset_obstacle(obstacle):
    obstacle.rect.y = -60
    obstacle.rect.centerx = random.randint(40, SCREEN_WIDTH - 40)


# --- CREATE OBJECTS ---
my_car_data = Car("Toyota", "Corolla", 2020, "Blue")
my_car_data.display_info()  # just prints in console once

car_sprite = CarSprite(my_car_data, SCREEN_WIDTH // 2, SCREEN_HEIGHT - 10)
obstacle = Obstacle(random.randint(40, SCREEN_WIDTH - 40), -60)

car_group = pygame.sprite.Group(car_sprite)
obstacle_group = pygame.sprite.Group(obstacle)

score = 0
game_over = False
running = True

# --- GAME LOOP ---
while running:
    clock.tick(fps)

    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # restart with SPACE when game over
        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_SPACE:
                score = 0
                game_over = False
                car_sprite.rect.centerx = SCREEN_WIDTH // 2
                car_sprite.rect.bottom = SCREEN_HEIGHT - 10
                reset_obstacle(obstacle)

    # update
    if not game_over:
        car_group.update()
        obstacle_group.update()

        # obstacle gone off screen → increase score + respawn
        if obstacle.rect.top > SCREEN_HEIGHT:
            score += 1
            reset_obstacle(obstacle)

        # collision?
        if pygame.sprite.spritecollide(car_sprite, obstacle_group, False):
            game_over = True

    # draw
    screen.fill(BLACK)
    car_group.draw(screen)
    obstacle_group.draw(screen)
    draw_text(f"Score: {score}", 10, 10)

    if game_over:
        draw_text("GAME OVER", SCREEN_WIDTH // 2 - 110, SCREEN_HEIGHT // 2 - 40)
        draw_text("Press SPACE to restart", SCREEN_WIDTH // 2 - 170, SCREEN_HEIGHT // 2)

    pygame.display.update()

pygame.quit()
