import pygame, random

W, H = 500, 400
speed = 5

pygame.init()
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Sprite Color Change Event")
font = pygame.font.SysFont("Times New Roman", 48)

CHANGE_COLOR_EVENT = pygame.USEREVENT + 1

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color):
        super().__init__()
        self.image = pygame.Surface((40, 30))
        self.image.fill(color)
        self.rect = self.image.get_rect(
            topleft=(random.randint(0, W - 40), random.randint(0, H - 30))
        )

    def move(self, dx, dy):
        self.rect.x = max(0, min(self.rect.x + dx, W - self.rect.width))
        self.rect.y = max(0, min(self.rect.y + dy, H - self.rect.height))

    def change_color(self):
        new_color = (random.randint(0, 255),
                     random.randint(0, 255),
                     random.randint(0, 255))
        self.image.fill(new_color)

player = Sprite('#e68bbe')
enemy = Sprite('#6b66c6')
sprites = pygame.sprite.Group(player, enemy)

clock = pygame.time.Clock()
running = True

while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_x):
            running = False

        if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
            pygame.event.post(pygame.event.Event(CHANGE_COLOR_EVENT))

        if e.type == CHANGE_COLOR_EVENT:
            player.change_color()
            enemy.change_color()

    keys = pygame.key.get_pressed()
    dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * speed
    dy = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * speed
    player.move(dx, dy)

    screen.fill((255, 255, 255))
    sprites.draw(screen)

    text = font.render("Press SPACE to change colors", True, '#333333')
    screen.blit(text, (20, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()