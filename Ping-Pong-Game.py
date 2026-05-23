# This line creates/imports the module pygame
import pygame
# This line creates/imports the module random
import random
# This line creates/imports the module sys
import sys

# This line starts all the modules and program
pygame.init()

# This line creates the constants WIDTH,HEIGHT and give the values = 600,600
WIDTH,HEIGHT=600,600

# This line creates the screen(game screen)
screen=pygame.display.set_mode((WIDTH,HEIGHT))
# This line creats a caption on the screen(game screen)
game_name=pygame.display.set_caption("Ping Pong Game")

# This line creates the constant WHITE with the white rgb colour
WHITE=255,255,255
# This line creates the constant BLACK with the black rgb colour
BLACK=0,0,0
# This line creates the constant RED with the red rgb colour 
RED=255,0,0
# This line creates the constant GREEN with the green rgb colour
GREEN=0,133,102
# This line creates the constant PADDLE_WIDTH with the value 10
PADDLE_WIDTH=10
# This line creates the constant PADDLE_HEIGHT with the value 100
PADDLE_HEIGHT=100
# This line creates the variable paddle_speed with value 6
paddle_speed=6
# This line will set the font of all texts in the program  
font=pygame.font.SysFont(None, 36)

# This will create the variable player_bat with the place(position ofx,y coordinates) and the width and height of the bat
player_bat=pygame.Rect(30,HEIGHT//2-PADDLE_HEIGHT//2,PADDLE_WIDTH,PADDLE_HEIGHT)
# This will create the variable player_bat with the place(position ofx,y coordinates) and the width and height of the bat
computer_bat=pygame.Rect(WIDTH-30,HEIGHT//2-50,50,200)

# this line will create the ball with the shape(width and height) and the x and y coordinate positions on the screen(game screen).
ball=pygame.Rect(random.randint(0,WIDTH-20),0,20,20)
# This line will create a line that divides the court.
courtline=pygame.Rect(WIDTH//20-60,HEIGHT-600,600,-600)
# This line will create a circle in the middle of the court only where the position of the circle will make it like it is split in half I mean the line I told you the court line is the line that is dividing the circle so the position will be  at the place where the defined courtcircle can be divided eaqually by the defined courtline on the ping - pong game court . 
courtcircle=pygame.Rect(random.randint(0,WIDTH),0,20,20)
# this line will set the player bat speed to 27
player_bat_speed=27
# this line will set the computer  bat speed to 27
computer_bat_speed=27
# this line will set the ball speed to 33
ball_speed=33
# this will define the the the score text
score_text=""
# this line will create the highscore 
high_score=""
# this line will create a variabe named score which will have the value 0 but it will change throughout the program(game).
score=0
# this line will create a variable named lives which will have the value 6 but it will subrtact throughout the program(game).
lives=6
# this line will create the a variable that make sure the program goes corectly(I mean it inspects corrects the flow of pixels correctly so the program(game) goes without missing any part and the correct speed of the program()).
clock=pygame.time.Clock()
# this line will create the variable score with the value 0
score=0
# this line will create the variable highscore which value would be the the same as the score the player had made but later in the code it  will not change but will check the scores and let us take an example player A has made 54 score and in the second round he made 24 it won't take 24 four as latest score but it wil compare the scores 54 > 24 so the highscore will be fifty - four (54) only not twenty - four (24) . 
high_score=score

# this line will create the chances
chances=5

# this line will start the program
running=True

time=pygame.time.Clock()
# this line will create a variable that enable the code to do the given action(work) when a specific key is pressed.
keys=pygame.key.get_pressed()

# this line will create a loop that will check(do) the given things in the loop.
while running:
    # this line will fill the gamescreen colour green
    screen.fill("GREEN")
    # these line will move the player bat up.
if keys[pygame.K_UP] and player_bat.UP>0:
  player_bat +=1
  # these line will move the player bat down.
if keys[pygame.K_DOWN] and player_bat.DOWN>0:
   player_bat -=1
# these line will make the entire game be visible
pygame.draw.rect(screen,BLACK,player_bat)
pygame.draw.rect(screen,BLACK,computer_bat)
pygame.draw.ellipse(screen,RED,ball)

score_text=font.render(f"score: {score}",True,BLACK)
lives_text=font.render(f"lives: {lives}",True,BLACK)
screen.blit(score_text , (10,10))
screen.blit(lives_text , (10,40))
pygame.display.flip()
clock.tick(60)

if chances==0:
  pygame.display.set_caption("Game over" \
  "You Lose")  
    
# these line will stop the game
pygame.quit()     