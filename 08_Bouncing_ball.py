import pygame 
import sys
import random
import os  

pygame.init()
# Screen
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Jumping Ball")

# Colors and setup
white = (255, 255, 255)
blue = (0, 0, 255)
red = (255, 0, 0)
black = (0,0,0)
 
# Ball properties
ball_radius = 20
ball_speed_x = 4
ball_speed_y = -4
    
# Rectangle properties
rect_width = 40
rect_height = 8
rect_y = 360  # Positioned at the bottom of the screen
speed_rect = 8


# Background image
bgimg = pygame.image.load("background.jpg")  # Ensure you have a background image named "background.jpg"
bgimg = pygame.transform.scale(bgimg, (WIDTH, HEIGHT)).convert_alpha()

clock = pygame.time.Clock() 

def reset_game():
    global x, y, ball_speed_x, ball_speed_y, rect_x
    x = random.randint(20, 580)
    y = random.randint(20, 380)
    ball_speed_x = 4
    ball_speed_y = -4
    rect_x = random.randint(0, 550)

# Start first game
reset_game()
game_over = False

# Game loop
running = True 
while running:
    # Draw background image
    screen.blit(bgimg, (0, 0))

    for event in pygame.event.get(): 
        if event.type == pygame.QUIT:
            running = False

        # Restart when game over and Enter is pressed
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                game_over = False
                reset_game()
    
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and rect_x > 0:
            rect_x -= speed_rect
        if keys[pygame.K_RIGHT] and rect_x + rect_width < WIDTH :
            rect_x += speed_rect 


        #movement of the ball 
        x += ball_speed_x
        y += ball_speed_y

        # Bounce from left wall
        if x - ball_radius <= 0:
            ball_speed_x *= -1 

        # Bounce from right wall
        if x + ball_radius >= WIDTH:
            ball_speed_x *= -1

        # Bounce from top wall
        if y - ball_radius <= 0:
            ball_speed_y *= -1

        # Paddle collision detection
        if (
            rect_y <= y + ball_radius <= rect_y + rect_height and
            rect_x <= x <= rect_x + rect_width and
            ball_speed_y > 0  ):
            
            y = rect_y - ball_radius
            ball_speed_y *= -1

        if y - ball_radius > HEIGHT:
            game_over = True

        pygame.draw.rect(screen, blue, (rect_x, rect_y, rect_width, rect_height))
        pygame.draw.circle(screen, red, (x, y), ball_radius)
    
    else:
        # Game Over screen
        font = pygame.font.Font(None, 48)
        text = font.render("Game Over! Press ENTER to Restart", True, black)
        screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2))

    pygame.display.flip()
    clock.tick(60)


pygame.quit()
sys.exit()

            


