
import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2 Player Pong")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

p1 = pygame.Rect(30, 250, 15, 100)
p2 = pygame.Rect(855, 250, 15, 100)

ball = pygame.Rect(442, 292, 16, 16)
ball_speed_x = 5
ball_speed_y = 5

score1 = 0
score2 = 0
font = pygame.font.Font(None, 60)

AI_MODE = True

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_m:
                AI_MODE = not AI_MODE

    keys = pygame.key.get_pressed()

    # Player 1 controls
    if keys[pygame.K_z] and p1.top > 0:
        p1.y -= 6
    if keys[pygame.K_x] and p1.bottom < HEIGHT:
        p1.y += 6

    # Player 2 AI or controls
    if AI_MODE:
        if p2.centery < ball.centery and p2.bottom < HEIGHT:
            p2.y += 5
        if p2.centery > ball.centery and p2.top > 0:
            p2.y -= 5
    else:
        if keys[pygame.K_k] and p2.top > 0:
            p2.y -= 6
        if keys[pygame.K_l] and p2.bottom < HEIGHT:
            p2.y += 6

    # Ball movement
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Wall collisions
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    # Paddle collisions
    if ball.colliderect(p1) and ball_speed_x < 0:
        ball_speed_x *= -1

    if ball.colliderect(p2) and ball_speed_x > 0:
        ball_speed_x *= -1

    # Scoring
    if ball.left <= 0:
        score2 += 1
        ball.center = (WIDTH // 2, HEIGHT // 2)
        ball_speed_x *= -1

    if ball.right >= WIDTH:
        score1 += 1
        ball.center = (WIDTH // 2, HEIGHT // 2)
        ball_speed_x *= -1

    # Drawing
    screen.fill(BLACK)

    pygame.draw.rect(screen, WHITE, p1)
    pygame.draw.rect(screen, WHITE, p2)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.line(screen, WHITE, (450, 0), (450, HEIGHT), 2)

    text1 = font.render(str(score1), True, WHITE)
    text2 = font.render(str(score2), True, WHITE)

    screen.blit(text1, (350, 30))
    screen.blit(text2, (520, 30))

    # AI indicator
    mode_text = font.render(
        "AI" if AI_MODE else "2 PLAYER", True, WHITE
    )
    screen.blit(mode_text, (WIDTH // 2 - mode_text.get_width() // 2, 540))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
