import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
WHITE, BLACK, RED, BLUE = (255,255,255), (0,0,0), (255,0,0), (0,0,255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("벽돌깨기")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 60)  # 한국어 깨짐 방지용 기본 폰트

def run_game():
    # 패들: 화면 전체 너비
    paddle = pygame.Rect(0, HEIGHT - 20, WIDTH, 10)

    # 공 여러 개 생성
    balls = []
    for i in range(32):
        ball = pygame.Rect(WIDTH//2, HEIGHT//2, 15, 15)
        # 속도를 다양하게 주기 위해 i를 이용
        speed_x = 4 if i % 2 == 0 else -4
        speed_y = -4 if i % 3 == 0 else 4
        balls.append([ball, [speed_x, speed_y]])

    # 벽돌
    bricks = []
    brick_rows, brick_cols = 5, 10
    brick_width = WIDTH // brick_cols
    brick_height = 30
    for row in range(brick_rows):
        for col in range(brick_cols):
            brick = pygame.Rect(col * brick_width, row * brick_height, brick_width - 2, brick_height - 2)
            bricks.append(brick)

    running = True
    game_over = False

    while running:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        if not game_over:
            # 공 이동 및 충돌 처리
            for ball, ball_speed in balls:
                ball.move_ip(ball_speed[0], ball_speed[1])

                # 벽 충돌
                if ball.left <= 0 or ball.right >= WIDTH:
                    ball_speed[0] = -ball_speed[0]
                if ball.top <= 0:
                    ball_speed[1] = -ball_speed[1]
                if ball.bottom >= HEIGHT:
                    game_over = True

                # 패들 충돌
                if ball.colliderect(paddle):
                    ball_speed[1] = -ball_speed[1]

                # 벽돌 충돌
                hit_index = ball.collidelist(bricks)
                if hit_index != -1:
                    bricks.pop(hit_index)
                    ball_speed[1] = -ball_speed[1]

            # 그리기
            pygame.draw.rect(screen, BLUE, paddle)
            for ball, _ in balls:
                pygame.draw.ellipse(screen, RED, ball)
            for brick in bricks:
                pygame.draw.rect(screen, WHITE, brick)
        else:
            # 게임 오버 화면
            text = font.render("게임 오버! R키로 다시 시작 / Q키로 종료", True, WHITE)
            rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))
            screen.blit(text, rect)

            keys = pygame.key.get_pressed()
            if keys[pygame.K_r]:  # R키로 다시 시작
                return True
            if keys[pygame.K_q]:  # Q키로 종료
                return False

        pygame.display.flip()
        clock.tick(60)

# 메인 루프
while True:
    restart = run_game()
    if not restart:
        break

pygame.quit()
sys.exit()