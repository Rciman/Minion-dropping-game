import pygame
import random
import sys

# initialize Pygame
pygame.init()

# screen setup
WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dropping Game")

# load images
player_img = pygame.image.load("minion.png")
bomb_img = pygame.image.load("bomb.png")
bomb2_img = pygame.image.load("bomb2.png")
coin_img = pygame.image.load("coin.png")
bg_img = pygame.image.load("background.jpeg")

# scale images (bigger sizes)
player_img = pygame.transform.scale(player_img, (90, 90))
bomb_img = pygame.transform.scale(bomb_img, (60, 60))
bomb2_img = pygame.transform.scale(bomb2_img, (60, 60))
coin_img = pygame.transform.scale(coin_img, (50, 50))
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

# Player setup
player = player_img.get_rect(center=(WIDTH//2, HEIGHT-70))
speed = 7

# game variables
lives = 3
font = pygame.font.SysFont("Arial", 28)
clock = pygame.time.Clock()

# falling objects list
objects = []

# difficulty progression
fall_speed = 3
last_increase = pygame.time.get_ticks()

def spawn_object():
    obj_type = random.choices(
        ["bomb", "bomb2", "coin"], 
        weights=[5, 2, 3]  # bomb more likely
    )[0]

    if obj_type == "bomb":
        img = bomb_img
        damage = -1
    elif obj_type == "bomb2":
        img = bomb2_img
        damage = -2
    else:
        img = coin_img
        damage = +1

    rect = img.get_rect(center=(random.randint(40, WIDTH-40), -50))
    return {"img": img, "rect": rect, "damage": damage}

def game_over():
    screen.fill((0,0,0))
    text = font.render("GAME OVER", True, (255,0,0))
    screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2))
    pygame.display.flip()
    pygame.time.wait(3000)
    pygame.quit()
    sys.exit()

def you_won():
    screen.fill((0,0,0))
    text = font.render("YOU WON!", True, (0,255,0))
    screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2))
    pygame.display.flip()
    pygame.time.wait(3000)
    pygame.quit()
    sys.exit()

# main loop
running = True
while running:
    screen.blit(bg_img, (0,0))

    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # player movement with A and D keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and player.left > 0:
        player.x -= speed
    if keys[pygame.K_d] and player.right < WIDTH:
        player.x += speed

    # spawn objects (random bursts)
    if random.randint(1, 40) == 1:
        objects.append(spawn_object())

    # Update objects
    for obj in objects[:]:
        obj["rect"].y += fall_speed
        screen.blit(obj["img"], obj["rect"])
        if obj["rect"].colliderect(player):
            lives += obj["damage"]
            objects.remove(obj)
        elif obj["rect"].top > HEIGHT:
            objects.remove(obj)

    # draw player
    screen.blit(player_img, player)

    # draw lives counter
    lives_text = font.render(f"Lives: {lives}", True, (255,255,255))
    screen.blit(lives_text, (10,10))

    # difficulty increases every 5 seconds
    current_time = pygame.time.get_ticks()
    if current_time - last_increase >= 5000:
        fall_speed += 1
        last_increase = current_time

    # Check win/lose
    if lives <= 0:
        game_over()
    elif lives >= 30:   
        you_won()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
