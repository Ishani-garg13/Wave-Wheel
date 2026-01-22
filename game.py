# import cv2
# import mediapipe as mp
# import pygame
# import sys
# import random

# # ---------------- INITIALIZATION ----------------


# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.8, min_tracking_confidence=0.8, max_num_hands=1)

# pygame.init()
# WIDTH, HEIGHT = 1000, 750
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Gesture Racing: High Traffic Edition")
# clock = pygame.time.Clock()

# # --- Assets ---
# CAR_WIDTH, CAR_HEIGHT = 65, 120
# try:
#     player_img = pygame.image.load("player_car.png").convert_alpha()
#     player_img = pygame.transform.scale(player_img, (CAR_WIDTH, CAR_HEIGHT))
#     enemy_img = pygame.image.load("enemy_car.png").convert_alpha()
#     enemy_img = pygame.transform.scale(enemy_img, (CAR_WIDTH, CAR_HEIGHT))
#     has_images = True
# except:
#     has_images = False

# # ---------------- STATE ----------------
# car_x, car_y = WIDTH // 2, HEIGHT - 180
# target_x = car_x
# enemies, coins = [], []
# speed, score, high_score = 0.0, 0, 0
# game_state = "MENU" 
# shield_active = False

# cap = cv2.VideoCapture(0)

# def count_fingers(lm):
#     tips = [8, 12, 16, 20]
#     count = sum(1 for tip in tips if lm[tip].y < lm[tip - 2].y)
#     thumb_up = lm[4].y < lm[3].y and lm[4].y < lm[8].y
#     return count, thumb_up

# # ---------------- MAIN LOOP ----------------
# while True:
#     screen.fill((20, 100, 20)) # Grass
#     pygame.draw.rect(screen, (30, 30, 35), (200, 0, WIDTH - 400, HEIGHT)) # Road
    
#     # Road Animation
#     scroll_speed = speed if game_state == "PLAYING" else 2
#     offset = (pygame.time.get_ticks() // 4) % 100
#     for i in range(-100, HEIGHT, 100):
#         pygame.draw.rect(screen, (220, 220, 220), (WIDTH//2 - 5, i + offset, 10, 50))

#     # 2. Camera & Hand Input
#     ret, frame = cap.read()
#     fingers, thumb = 0, False
#     if ret:
#         frame = cv2.flip(frame, 1)
#         results = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
#         if results.multi_hand_landmarks:
#             lm = results.multi_hand_landmarks[0].landmark
#             target_x = int(lm[0].x * WIDTH) - CAR_WIDTH // 2
#             fingers, thumb = count_fingers(lm)
#         cv2.imshow("Driver Feed", frame)

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             cap.release(); cv2.destroyAllWindows(); pygame.quit(); sys.exit()

#     if game_state == "MENU":
#         overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
#         overlay.fill((0, 0, 0, 150))
#         screen.blit(overlay, (0,0))
#         font = pygame.font.SysFont("Impact", 60)
#         screen.blit(font.render("WAVE PALM TO START", True, (0, 255, 255)), (WIDTH//2-250, HEIGHT//2-50))
#         if fingers >= 4: game_state = "PLAYING"

#     elif game_state == "PLAYING":
#         shield_active = (fingers == 0 and not thumb)

#         # Steering
#         car_x += (target_x - car_x) * 0.15
#         car_x = max(210, min(WIDTH-210-CAR_WIDTH, car_x))

#         # Speed Control
#         nitro = thumb and fingers < 2
#         if nitro: speed += 1.2
#         elif fingers == 1: speed += 0.6
#         elif fingers == 2: speed -= 1.0
#         elif fingers >= 4: speed *= 0.5 
#         else: speed *= 0.96 
        
#         speed = max(-5, min(30 if nitro else 20, speed))

#         # --- FREQUENT SPAWNING LOGIC ---
#         # Increased spawn chance from 0.03 to 0.06 and max enemies to 5
#         if random.random() < 0.06 and len(enemies) < 5: 
#             enemies.append([random.randint(220, WIDTH-280), -200, random.randint(6, 12)])
        
#         if random.random() < 0.015:
#             coins.append([random.randint(220, WIDTH-280), -200])

#         player_rect = pygame.Rect(car_x, car_y, CAR_WIDTH, CAR_HEIGHT)
        
#         # Coins
#         for c in coins[:]:
#             c[1] += speed + 5
#             if player_rect.colliderect(pygame.Rect(c[0], c[1], 30, 30)):
#                 score += 10; coins.remove(c)
#             elif c[1] > HEIGHT: coins.remove(c)
#             pygame.draw.circle(screen, (255, 215, 0), (c[0], c[1]), 15)

#         # Enemies
#         for en in enemies[:]:
#             en[1] += speed + en[2]
#             enemy_rect = pygame.Rect(en[0], en[1], CAR_WIDTH, CAR_HEIGHT)
#             if player_rect.colliderect(enemy_rect):
#                 if shield_active:
#                     enemies.remove(en)
#                     score += 2
#                 else:
#                     if score > high_score: high_score = score
#                     game_state = "GAMEOVER"
#             elif en[1] > HEIGHT: 
#                 enemies.remove(en); score += 1
            
#             if has_images: screen.blit(enemy_img, (en[0], en[1]))
#             else: pygame.draw.rect(screen, (200, 0, 0), enemy_rect, border_radius=10)

#         # Player & Shield
#         if shield_active:
#             pygame.draw.circle(screen, (0, 255, 255), (int(car_x + CAR_WIDTH//2), int(car_y + CAR_HEIGHT//2)), 95, 5)
        
#         if has_images: screen.blit(player_img, (car_x, car_y))
#         else: pygame.draw.rect(screen, (0, 200, 255), player_rect, border_radius=10)

#         # UI
#         ui_font = pygame.font.SysFont("Impact", 35)
#         screen.blit(ui_font.render(f"SCORE: {score}", True, (255, 255, 255)), (30, 20))
#         if shield_active: screen.blit(ui_font.render("SHIELD ACTIVE", True, (0, 255, 255)), (30, 60))

#     elif game_state == "GAMEOVER":
#         screen.fill((0, 0, 0))
#         font = pygame.font.SysFont("Impact", 80)
#         screen.blit(font.render("CRASHED", True, (255, 0, 0)), (WIDTH//2-140, HEIGHT//2-100))
#         screen.blit(pygame.font.SysFont("Arial", 30).render(f"HIGH SCORE: {high_score} | WAVE TO RESTART", True, (255,255,255)), (WIDTH//2-220, HEIGHT//2+20))
#         if fingers >= 4:
#             game_state = "PLAYING"; score = 0; speed = 0; enemies, coins = [], []

#     pygame.display.update()
#     clock.tick(60)
#     if cv2.waitKey(1) & 0xFF == 27: break

# cap.release(); cv2.destroyAllWindows()

import cv2
import mediapipe as mp
import pygame
import sys
import random

# ---------------- INITIALIZATION ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.8,
    min_tracking_confidence=0.8,
    max_num_hands=1
)

pygame.init()
WIDTH, HEIGHT = 1000, 750
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gesture Racing: High Traffic Edition")
clock = pygame.time.Clock()

# ---------------- CONSTANTS ----------------
CAR_WIDTH, CAR_HEIGHT = 65, 120

# ---------------- STATE ----------------
car_x, car_y = WIDTH // 2, HEIGHT - 180
target_x = car_x
enemies, coins = [], []
speed, score, high_score = 0.0, 0, 0
game_state = "MENU"
shield_active = False

cap = cv2.VideoCapture(0)

# ---------------- FUNCTIONS ----------------
def count_fingers(lm):
    tips = [8, 12, 16, 20]
    count = sum(1 for tip in tips if lm[tip].y < lm[tip - 2].y)
    thumb_up = lm[4].y < lm[3].y and lm[4].y < lm[8].y
    return count, thumb_up


def draw_car(surface, x, y, color):
    # ===== SHADOW =====
    shadow = pygame.Rect(x + 4, y + 6, CAR_WIDTH, CAR_HEIGHT)
    pygame.draw.rect(surface, (0, 0, 0), shadow, border_radius=18)

    # ===== MAIN BODY =====
    body = pygame.Rect(x, y, CAR_WIDTH, CAR_HEIGHT)
    pygame.draw.rect(surface, color, body, border_radius=18)

    # ===== HOOD =====
    hood = pygame.Rect(x + 6, y + 8, CAR_WIDTH - 12, 26)
    pygame.draw.rect(surface, tuple(min(255, c + 30) for c in color), hood, border_radius=12)

    # ===== ROOF =====
    roof = pygame.Rect(x + 8, y + 36, CAR_WIDTH - 16, 34)
    pygame.draw.rect(surface, (200, 230, 255), roof, border_radius=10)

    # ===== REAR =====
    rear = pygame.Rect(x + 6, y + CAR_HEIGHT - 30, CAR_WIDTH - 12, 22)
    pygame.draw.rect(surface, tuple(max(0, c - 30) for c in color), rear, border_radius=10)

    # ===== HEADLIGHTS =====
    pygame.draw.rect(surface, (255, 255, 200), (x + 8, y + 6, 10, 8), border_radius=4)
    pygame.draw.rect(surface, (255, 255, 200), (x + CAR_WIDTH - 18, y + 6, 10, 8), border_radius=4)

    # ===== TAIL LIGHTS =====
    pygame.draw.rect(surface, (255, 60, 60), (x + 8, y + CAR_HEIGHT - 10, 10, 6), border_radius=3)
    pygame.draw.rect(surface, (255, 60, 60), (x + CAR_WIDTH - 18, y + CAR_HEIGHT - 10, 10, 6), border_radius=3)

    # ===== WHEELS =====
    wheel_color = (20, 20, 20)
    pygame.draw.rect(surface, wheel_color, (x - 4, y + 20, 6, 22), border_radius=3)
    pygame.draw.rect(surface, wheel_color, (x - 4, y + CAR_HEIGHT - 42, 6, 22), border_radius=3)
    pygame.draw.rect(surface, wheel_color, (x + CAR_WIDTH - 2, y + 20, 6, 22), border_radius=3)
    pygame.draw.rect(surface, wheel_color, (x + CAR_WIDTH - 2, y + CAR_HEIGHT - 42, 6, 22), border_radius=3)


# ---------------- MAIN LOOP ----------------
while True:
    screen.fill((20, 100, 20))  # Grass
    pygame.draw.rect(screen, (30, 30, 35), (200, 0, WIDTH - 400, HEIGHT))  # Road

    # Road animation
    offset = (pygame.time.get_ticks() // 4) % 100
    for i in range(-100, HEIGHT, 100):
        pygame.draw.rect(screen, (220, 220, 220),
                         (WIDTH // 2 - 5, i + offset, 10, 50))

    # Camera & hand input
    ret, frame = cap.read()
    fingers, thumb = 0, False

    if ret:
        frame = cv2.flip(frame, 1)
        results = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        if results.multi_hand_landmarks:
            lm = results.multi_hand_landmarks[0].landmark
            target_x = int(lm[0].x * WIDTH) - CAR_WIDTH // 2
            fingers, thumb = count_fingers(lm)
        cv2.imshow("Driver Feed", frame)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            cap.release()
            cv2.destroyAllWindows()
            pygame.quit()
            sys.exit()

    # ---------------- MENU ----------------
    if game_state == "MENU":
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))

        font = pygame.font.SysFont("Impact", 60)
        screen.blit(
            font.render("WAVE PALM TO START", True, (0, 255, 255)),
            (WIDTH // 2 - 250, HEIGHT // 2 - 50)
        )

        if fingers >= 4:
            game_state = "PLAYING"

    # ---------------- PLAYING ----------------
    elif game_state == "PLAYING":
        shield_active = (fingers == 0 and not thumb)

        # Steering
        car_x += (target_x - car_x) * 0.15
        car_x = max(210, min(WIDTH - 210 - CAR_WIDTH, car_x))

        # Speed control
        nitro = thumb and fingers < 2
        if nitro:
            speed += 1.2
        elif fingers == 1:
            speed += 0.6
        elif fingers == 2:
            speed -= 1.0
        elif fingers >= 4:
            speed *= 0.5
        else:
            speed *= 0.96

        speed = max(-5, min(30 if nitro else 20, speed))

        # Spawn enemies
        if random.random() < 0.06 and len(enemies) < 5:
            enemies.append([random.randint(220, WIDTH - 280), -200, random.randint(6, 12)])

        # Spawn coins
        if random.random() < 0.015:
            coins.append([random.randint(220, WIDTH - 280), -200])

        player_rect = pygame.Rect(car_x, car_y, CAR_WIDTH, CAR_HEIGHT)

        # Coins
        for c in coins[:]:
            c[1] += speed + 5
            if player_rect.colliderect(pygame.Rect(c[0], c[1], 30, 30)):
                score += 10
                coins.remove(c)
            elif c[1] > HEIGHT:
                coins.remove(c)
            pygame.draw.circle(screen, (255, 215, 0), (c[0], c[1]), 15)

        # Enemies
        for en in enemies[:]:
            en[1] += speed + en[2]
            enemy_rect = pygame.Rect(en[0], en[1], CAR_WIDTH, CAR_HEIGHT)

            if player_rect.colliderect(enemy_rect):
                if shield_active:
                    enemies.remove(en)
                    score += 2
                else:
                    high_score = max(high_score, score)
                    game_state = "GAMEOVER"

            elif en[1] > HEIGHT:
                enemies.remove(en)
                score += 1

            draw_car(screen, en[0], en[1], (200, 0, 0))

        # Player
        if shield_active:
            pygame.draw.circle(
                screen, (0, 255, 255),
                (int(car_x + CAR_WIDTH // 2), int(car_y + CAR_HEIGHT // 2)),
                95, 5
            )

        draw_car(screen, car_x, car_y, (0, 200, 255))

        # UI
        ui_font = pygame.font.SysFont("Impact", 35)
        screen.blit(ui_font.render(f"SCORE: {score}", True, (255, 255, 255)), (30, 20))
        if shield_active:
            screen.blit(ui_font.render("SHIELD ACTIVE", True, (0, 255, 255)), (30, 60))

    # ---------------- GAME OVER ----------------
    elif game_state == "GAMEOVER":
        screen.fill((0, 0, 0))
        font = pygame.font.SysFont("Impact", 80)

        screen.blit(
            font.render("CRASHED", True, (255, 0, 0)),
            (WIDTH // 2 - 140, HEIGHT // 2 - 100)
        )

        screen.blit(
            pygame.font.SysFont("Arial", 30).render(
                f"HIGH SCORE: {high_score} | WAVE TO RESTART",
                True, (255, 255, 255)
            ),
            (WIDTH // 2 - 260, HEIGHT // 2 + 20)
        )

        if fingers >= 4:
            game_state = "PLAYING"
            score = 0
            speed = 0
            enemies.clear()
            coins.clear()

    pygame.display.update()
    clock.tick(60)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
pygame.quit()

# ✅ THIS MUST BE AT FILE END

