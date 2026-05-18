import pygame
import random
import os

pygame.init()

WIDTH,HEIGHT=900,500
CENTER_X, CENTER_Y=450,250
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("cat and mouse chase game!")
BORDER=pygame.Rect(445,0,10,HEIGHT)

VEL=5

WIN_FONT=pygame.font.SysFont("Comic Sans",100)

CAT=pygame.image.load(os.path.join("assets","cat.png"))

MOUSE=pygame.image.load(os.path.join("assets","mouse.png"))

BG_IMAGE=pygame.image.load(os.path.join("assets","bg.jpg"))
BG=pygame.transform.scale(BG_IMAGE,(WIDTH,HEIGHT))

cat_x=100
cat_y=100
cat_speed=6 

def mouse_pos():
    mouse_x=random.randint(800,100)
    mouse_y=random.randint(100,400)

last_move = pygame.time.get_ticks()

def draw_window(cat, mouse):
    screen.blit(BG,(0,0))
    pygame.draw.rect(screen,"black",BORDER)

    screen.blit(CAT,(cat_x,cat_y))
    screen.blit(MOUSE,(mouse()))

    pygame.display.update()

def cat_movement(keys_pressed, cat):

    if keys_pressed[pygame.K_a] and cat.x-VEL>0:
        cat.x-=VEL

    if keys_pressed[pygame.K_d] and cat.x+VEL+cat.width<BORDER.x:
        cat.x+=VEL

    if keys_pressed[pygame.K_w] and cat.y-VEL>0:
        cat.y-=VEL

    if keys_pressed[pygame.K_d] and cat.y+VEL+cat.height<HEIGHT-15:
        cat.y+=VEL

def win_text(text):
    if text=="YOU WIN!!":
        winner_text=WIN_FONT.render(text, 1, "black") 
        screen.blit(winner_text, (CENTER_X-winner_text.get_width()/2, CENTER_Y-winner_text.get_height()/2))

def main_game():
    running=True
    while running:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                 running=False
        
        current_time = pygame.time.get_ticks()

        winner_text=""

        if current_time-last_move>=2000:
            mouse_pos()
            last_move=current_time
        
        if CAT.colliderect(MOUSE):
            winner_text="YOU WIN!!"
            
        mouse_pos()
        draw_window(cat, mouse)
        cat_movement(keys_pressed, cat)
        win_text(text)
            

        if winner_text!="":
            win_text(winner_text)
            break
    
    main_game()

main_game()