import pygame
import random
import sys

pygame.init()
W, H = 480, 640
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Simple Airplane Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24, bold=True)
big_font = pygame.font.SysFont("Arial", 40, bold=True)
med_font = pygame.font.SysFont("Arial", 20, bold=True)
small_font = pygame.font.SysFont("Arial", 16)

px, py = W // 2, H - 80
p_speed = 6
bullets = []
enemies = []
score = 0
lives = 3
timer = 0
cooldown = 0
game_over = False
start_screen = True

while True:
    clock.tick(60)
    screen.fill((10, 15, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if start_screen and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                start_screen = False
            if game_over and event.key == pygame.K_r:
                start_screen = True
                game_over = False
                bullets = []
                enemies = []
                score = 0
                lives = 3
                px = W // 2
                py = H - 80
                timer = 0
                cooldown = 0

    if start_screen:
        title = big_font.render("Airplane Game", True, (0, 255, 255))
        screen.blit(title, (W // 2 - title.get_width() // 2, 120))

        pygame.draw.line(screen, (0, 255, 255), (80, 180), (W - 80, 180), 2)

        t1 = med_font.render("Designed & Developed by:", True, (200, 200, 200))
        t2 = med_font.render("Mobina Khamseh En", True, (255, 215, 0))
        t3 = small_font.render("University of Applied Science & Technology", True, (200, 200, 200))
        t4 = small_font.render("Kar Qazvin", True, (200, 200, 200))
        t5 = small_font.render("Date: 1405", True, (150, 150, 150))

        screen.blit(t1, (W // 2 - t1.get_width() // 2, 240))
        screen.blit(t2, (W // 2 - t2.get_width() // 2, 270))
        screen.blit(t3, (W // 2 - t3.get_width() // 2, 330))
        screen.blit(t4, (W // 2 - t4.get_width() // 2, 355))
        screen.blit(t5, (W // 2 - t5.get_width() // 2, 400))

        pygame.draw.line(screen, (0, 255, 255), (80, 450), (W - 80, 450), 2)

        prompt = font.render("Press ENTER to Start", True, (0, 255, 100))
        screen.blit(prompt, (W // 2 - prompt.get_width() // 2, 520))

        pygame.display.flip()
        continue

    keys = pygame.key.get_pressed()

    if not game_over:
        if keys[pygame.K_LEFT] and px > 20: px -= p_speed
        if keys[pygame.K_RIGHT] and px < W - 20: px += p_speed

        if cooldown > 0: cooldown -= 1
        if keys[pygame.K_SPACE] and cooldown == 0:
            bullets.append([px, py - 20])
            cooldown = 15

        for b in bullets[:]:
            b[1] -= 10
            if b[1] < 0: bullets.remove(b)

        timer += 1
        if timer > 40:
            enemies.append([random.randint(20, W - 20), -20])
            timer = 0

        for e in enemies[:]:
            e[1] += 4
            if e[1] > H:
                enemies.remove(e)
                lives -= 1
                if lives <= 0: game_over = True

        for b in bullets[:]:
            for e in enemies[:]:
                if abs(b[0] - e[0]) < 20 and abs(b[1] - e[1]) < 20:
                    bullets.remove(b)
                    enemies.remove(e)
                    score += 10
                    break

        for e in enemies[:]:
            if abs(px - e[0]) < 25 and abs(py - e[1]) < 25:
                enemies.remove(e)
                lives -= 1
                if lives <= 0: game_over = True

    pygame.draw.polygon(screen, (0, 255, 255), [(px, py - 20), (px - 20, py + 20), (px + 20, py + 20)])
    pygame.draw.circle(screen, (255, 255, 255), (px, py), 5)

    for b in bullets:
        pygame.draw.rect(screen, (255, 255, 0), (b[0] - 2, b[1] - 8, 4, 12))

    for e in enemies:
        pygame.draw.circle(screen, (255, 50, 50), (e[0], e[1]), 15)
        pygame.draw.circle(screen, (255, 150, 150), (e[0], e[1]), 7)

    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    screen.blit(font.render(f"Lives: {lives}", True, (255, 255, 255)), (W - 100, 10))

    if game_over:
        msg = big_font.render("GAME OVER", True, (255, 50, 50))
        hint = med_font.render("Press R to Restart", True, (0, 255, 100))
        screen.blit(msg, (W // 2 - msg.get_width() // 2, H // 2 - 60))
        screen.blit(hint, (W // 2 - hint.get_width() // 2, H // 2 + 10))

    pygame.display.flip()