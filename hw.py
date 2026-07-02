import pygame
import random

pygame.init()
pygame.mixer.init()

screen_width = 800
screen_height = 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Player and Enemy Sprites")

background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (screen_width, screen_height))

pygame.mixer.music.load("background_music.mp3")
pygame.mixer.music.play(-1)

blue = (0, 0, 255)
red = (255, 0, 0)
black = (0, 0, 0)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, colour, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(colour)
        self.rect = self.image.get_rect()

player = Sprite(blue, 40, 40)
player.rect.x = screen_width // 2
player.rect.y = screen_height - 60

enemy_group = pygame.sprite.Group()

for i in range(7):
    enemy = Sprite(red, 40, 40)
    enemy.rect.x = random.randint(0, screen_width - 40)
    enemy.rect.y = random.randint(0, screen_height - 200)
    enemy_group.add(enemy)

all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(enemy_group)

score = 0

font = pygame.font.SysFont(None, 36)

running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.rect.x -= 5
    if keys[pygame.K_RIGHT]:
        player.rect.x += 5
    if keys[pygame.K_UP]:
        player.rect.y -= 5
    if keys[pygame.K_DOWN]:
        player.rect.y += 5

    player.rect.x = max(0, min(player.rect.x, screen_width - player.rect.width))
    player.rect.y = max(0, min(player.rect.y, screen_height - player.rect.height))

    collisions = pygame.sprite.spritecollide(player, enemy_group, True)

    if collisions:
        score += len(collisions)

    screen.blit(background, (0, 0))

    all_sprites.draw(screen)

    score_text = font.render("Score: " + str(score), True, black)
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()