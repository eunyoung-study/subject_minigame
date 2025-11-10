import pygame
import random


# 기본 설정
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
FPS = 60

# 색상
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 128, 255)


# Player 클래스
class Player:
    def __init__(self):
        self.width = 100
        self.height = 100
        self.x = SCREEN_WIDTH // 2 - self.width // 2
        self.y = SCREEN_HEIGHT - 80
        self.speed = 7
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

        self.image = pygame.image.load("images\jjangu.png")
        self.image = pygame.transform.scale(self.image, (self.width, self.height))

    def move(self, keys):
        # 방향키로 좌우 이동
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))


# Ball 클래스
class Ball:
    def __init__(self):
        self.radius = 15
        self.x = random.randint(self.radius, SCREEN_WIDTH - self.radius)
        self.y = -self.radius
        self.speed = random.randint(4, 8)
        self.rect = pygame.Rect(self.x - self.radius, self.y - self.radius,
                                self.radius * 2, self.radius * 2)

    def update(self):
        # 공 떨어지기
        self.y += self.speed
        self.rect.y = self.y

    def draw(self, screen):
        pygame.draw.circle(screen, RED, (self.x, self.y), self.radius)