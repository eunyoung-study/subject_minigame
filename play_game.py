import pygame
import random
import sys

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
        self.image = pygame.image.load("images\snowball.png")
        self.image = pygame.transform.scale(self.image, (self.radius * 2, self.radius * 2))

    def update(self):
        # 공 떨어지기
        self.y += self.speed
        self.rect.y = self.y

    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))

# Game 클래스
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("🎮 짱구의 눈덩이 피하기 🎮")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)

        self.player = Player()
        self.balls = []
        self.spawn_delay = 25  # 공 생성 간격
        self.frame_count = 0
        self.score = 0
        self.running = True
        self.background = pygame.image.load("images\\background_winter.jpg")
        self.background = pygame.transform.scale(self.background, (SCREEN_WIDTH, SCREEN_HEIGHT))

    def spawn_ball(self):
        self.balls.append(Ball())

    def check_collision(self):
        for ball in self.balls:
            if self.player.rect.colliderect(ball.rect):
                self.running = False  # 충돌 시 게임 종료

    def draw_text(self, text, x, y, color=BLACK):
        img = self.font.render(text, True, color)
        self.screen.blit(img, (x, y))

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            keys = pygame.key.get_pressed()

            # 이벤트 처리
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            # 업데이트
            self.player.move(keys)

            # 공 생성
            self.frame_count += 1
            if self.frame_count % self.spawn_delay == 0:
                self.spawn_ball()

            # 공 이동
            for ball in self.balls:
                ball.update()

            # 화면 아래로 떨어진 공 삭제 및 점수 증가
            self.balls = [b for b in self.balls if b.y < SCREEN_HEIGHT + b.radius]
            self.score += 1

            # 충돌 체크
            self.check_collision()

            # 화면 그리기
            self.screen.blit(self.background, (0, 0))
            self.player.draw(self.screen)
            for ball in self.balls:
                ball.draw(self.screen)

            self.draw_text(f"Score: {self.score}", 10, 10, WHITE)
            pygame.display.flip()
        
        # --- 게임 오버 화면 ---
        self.game_over_screen()

    def game_over_screen(self):
        # 게임 오버 후 다시하기/종료하기 선택
        self.screen.fill(WHITE)
        self.draw_text("Game Over !", SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 60, RED)
        self.draw_text(f"Score: {self.score}", SCREEN_WIDTH // 2 - 60, SCREEN_HEIGHT // 2 - 20, BLACK)
        self.draw_text("Press R to Restart", SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 50, BLUE)
        self.draw_text("or Q to Quit", SCREEN_WIDTH // 2 - 60, SCREEN_HEIGHT // 2 + 90, BLUE)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:  # 다시하기
                        waiting = False
                        self.restart()
                    elif event.key == pygame.K_q:  # 종료
                        pygame.quit()
                        sys.exit()

    def restart(self):
        # 게임 재시작 (상태 초기화)
        self.player = Player()
        self.balls = []
        self.score = 0
        self.frame_count = 0
        self.running = True
        self.run()

# 실행
if __name__ == "__main__":
    Game().run()