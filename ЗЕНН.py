import pygame

pygame.init()
pygame.mixer.init()

screen_width = 800
screen_height = 400

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Dino Game")

white= (245, 245, 245)
black = (0, 0, 0)

clock = pygame.time.Clock()
fps = 60

# Звуки
jump_sound = pygame.mixer.Sound("jump.mp3")
score_sound = pygame.mixer.Sound("point.mp3")
gameover_sound = pygame.mixer.Sound("die.mp3")

# Земля
ground = pygame.image.load("ground.png")
ground = pygame.transform.scale(ground, (800, 20))


class Dino:
    def __init__(self):
        self.x = 50
        self.y = 260

        self.width = 60
        self.height = 60

        self.is_jumping = False
        self.jump_count = 10

        self.run_images = [
            pygame.transform.scale(
                pygame.image.load("dino_run1.png"),
                (self.width, self.height)
            ),
            pygame.transform.scale(
                pygame.image.load("dino_run2.png"),
                (self.width, self.height)
            )
        ]

        self.animation_index = 0
        self.image = self.run_images[0]
        self.jump_image = self.run_images[0]

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def animate(self):
        if self.is_jumping:
            self.image = self.jump_image
        else:
            self.animation_index += 0.15

            if self.animation_index >= len(self.run_images):
                self.animation_index = 0

            self.image = self.run_images[int(self.animation_index)]

    def jump(self):
        if self.is_jumping:

            if self.jump_count == 10:
                jump_sound.play()

            if self.jump_count >= 0:
                neg = 1
            else:
                neg = -1

            self.y -= (self.jump_count ** 2) * 0.5 * neg
            self.jump_count -= 1

            if self.jump_count < -12:
                self.is_jumping = False
                self.jump_count = 10
                self.y = 260


class Obstacle:
    def __init__(self, speed):
        self.width = 50
        self.height = 60

        self.x = screen_width
        self.y = 260

        self.speed = speed

        self.image = pygame.image.load("cactus.png")
        self.image = pygame.transform.scale(
            self.image,
            (self.width, self.height)
        )

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def move(self):
        self.x -= self.speed

        if self.x < -self.width:
            self.x = screen_width
            return True

        return False


dino = Dino()

score = 0
passed = False

base_speed = 7
speed = base_speed

obstacle = Obstacle(speed)

running = True
game_started = False

ground_x = 0

while running:

    screen.fill(white)

    # Земля
    screen.blit(ground, (ground_x, 290))
    screen.blit(ground, (ground_x + 800, 290))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                game_started = True

                if not dino.is_jumping:
                    dino.is_jumping = True

    # Прыжок
    dino.jump()

    if game_started:

        speed = base_speed + score // 5
        obstacle.speed = speed

        # Движение земли
        ground_x -= speed

        if ground_x <= -800:
            ground_x = 0

        # Движение кактуса
        if obstacle.move():
            passed = False

        # Очки
    if not passed and obstacle.x + obstacle.width < dino.x:
        score += 1

        if score % 5 == 0:
            score_sound.play()

        passed = True

    # Стартовая надпись
    if not game_started:
        font = pygame.font.Font(None, 40)

        text = font.render(
            "Press SPACE to Start",
            True,
            black
        )

        screen.blit(text, (240, 150))

    # Хитбоксы
    cactus_hitbox = pygame.Rect(
        obstacle.x + 10,
        obstacle.y + 10,
        obstacle.width - 20,
        obstacle.height - 15
    )

    dino_hitbox = pygame.Rect(
        dino.x + 5,
        dino.y + 5,
        dino.width - 10,
        dino.height - 10
    )

    # Столкновение
    if dino_hitbox.colliderect(cactus_hitbox):

        gameover_sound.play()

        font = pygame.font.Font(None, 72)

        text = font.render(
            "GAME OVER",
            True,
            (255, 0, 0)
        )

        screen.blit(text, (220, 150))

        pygame.display.update()
        pygame.time.delay(2000)

        running = False

    # Отрисовка
    dino.animate()
    dino.draw(screen)

    obstacle.draw(screen)

    # Счёт
    font = pygame.font.Font(None, 36)

    score_text = font.render(
        f"Score: {score}",
        True,
        black
    )

    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(fps)

pygame.quit()