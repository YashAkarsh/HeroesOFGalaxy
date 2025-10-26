import pygame
import random
import keyboard
import math,time
import pygame.mixer
import os
import sys

# pygame.font.init()
pygame.init()
# pygame.mixer.init()

# Variables
cd = os.getcwd()
WIDTH=1030
HEIGHT=600
bullet_state="ready"
enemy_bullet_state="ready"
multiple_bullets=[]
bulletTimeLimit=5000
level=1
activ=False
escaped=False
enemy_state='ready'
restart=False
hiscore_value=0
hiscore_switch=False
timer=0
FPS=90

# canvas
canvas=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('Heroes OF Galaxy')
background=pygame.image.load(os.path.join('Assets','images','background4.jpg'))
icon=pygame.image.load(os.path.join('Assets','images','last_icon.png'))
pygame.display.set_icon(icon)

pygame.mixer.music.load(os.path.join('Assets','Sounds','background.wav'))
pygame.mixer.music.play(-1)

# creating hiscore files
if not os.path.isdir("C:\\ProgramData\\HeroesOFGalaxy_Score"):
    os.mkdir("C:\\ProgramData\\HeroesOFGalaxy_Score")
    os.chdir('C:\\ProgramData\\HeroesOFGalaxy_Score')
    with open('HISCORE.txt','w') as f:
        hiscore_storer=f.write("0")
    
    os.chdir(cd)
# os.chdir(cd)
    

# player
player=pygame.image.load(os.path.join('Assets','images','player.png'))
player_x=460
player_y=480

# enemy - 1st wave
enemyIMG=pygame.image.load(os.path.join('Assets','images','enemy.png'))
enemy_x=[]
enemy_y=[]
# enemyY_change=[]
num_enemies=5
for i in range(num_enemies):
    # enemyIMG.append(pygame.image.load("Assets\\enemy.png"))
    enemy_x.append(random.randint(-10,930))
    enemy_y.append(-10)
    # enemyY_change.append(1)

enemyIMG=pygame.transform.scale(enemyIMG,(100,90))
enemyIMG=pygame.transform.rotate(enemyIMG,(180))

escaped_enemy=0

# enemy bullet
bullet=pygame.image.load(os.path.join('Assets','images','bullet.png'))
enemy_bullet_y=enemy_y[i]+20
enemy_bullet_x=0
enemy_bullet_y_2=enemy_y[i]+30

# player bullet
player_bullet_y=player_y-40
player_bullet_x=0
bullet_x=player_x

# Score
temp_score=0
score=0
font=pygame.font.SysFont("comicsans.ttf",52)
font_change=pygame.font.SysFont("comicsans.ttf",42)
score_x=850
score_y=10

# escaped enemies
font=pygame.font.SysFont("comicsans.ttf",52)
escaped_x=10
escaped_y=10

# button text
font2=pygame.font.SysFont("comicsans.ttf",28)
font3=pygame.font.SysFont("comicsans.ttf",38)

# scaling images
player=pygame.transform.scale(player,(100,100))
background=pygame.transform.scale(background,(WIDTH,HEIGHT))
bullet=pygame.transform.scale(bullet,(50,30))

# rotating images
bullet=pygame.transform.rotate(bullet,(90))

# health
temp_health=10
health=10

# endscreen
endscreen_y=-700
endscreen=pygame.image.load(os.path.join('Assets','images','endscreen.jpg'))
endscreen=pygame.transform.scale(endscreen,(WIDTH,HEIGHT+30))


# Functions
# This function detetcs weather the player collides with the enemy
def collide_enemy(enemy_x,enemy_y,player_x,player_y):
    distance=math.sqrt(math.pow(enemy_x-player_x,2) + math.pow(enemy_y-player_y,2))
    if distance<45:
        return True
    else:
        return False

# This function detetcts weather player's bullet is hits enemy 
def collide_bullet(enemy_x,enemy_y,bullet_x,bullet_y,i):
    distance=math.sqrt(math.pow(enemy_x-bullet_x,2) + math.pow(enemy_y-bullet_y,2))
    if distance<47:
        return True
    else:
        return False

# This fuction detects weather enmy's bullet hits the player or not
def collide_bullet_player(player_x,player_y,enemy_bullet_x,enemy_bullet_y,i):
    distance=math.sqrt(math.pow(player_x-enemy_bullet_x,2) + math.pow(player_y-enemy_bullet_y,2))
    if distance<50:
        return True
    else:
        return False

def pl_bullet_spawn(x,y,a):
    global bullet_state
    bullet_state="fire"
    canvas.blit(bullet,(x,y))
    canvas.blit(bullet,(a,y))

def enm_bullet_spawn(x,y):
    global enemy_bullet_state
    enemy_bullet_state="fire"
    canvas.blit(bullet,(x,y))

# SECOND WAVE
def second_wave():
    global bulletTimeLimit,level,num_enemies
    # num_enemies=len(enemy_x)*2
    level=2
    bulletTimeLimit=1000

# THIRD WAVE
def third_wave():
    global enemy_y,level
    level=3
    enemy_y[i]+=2
    

def enemy_spawner(enm_x,enm_y,f):
    global timer
    canvas.blit(enemyIMG,(enm_x,enm_y))

# show score
def show_score():
    if activ:
        score_render2=font.render(f"Score: {int(score)}",3,(255,255,255))
        canvas.blit(score_render2,(580,480))
    else:
        score_render=font.render(f"Score: {int(score)}",3,(255,255,255))
        canvas.blit(score_render,(score_x,score_y))

# credits show:
def credits_show1():
    credits_render_title=font.render(f'''Credits''',1,(255,255,255))
    credits_render1=font3.render(f'''Main Game Background- Designed by WallpaperAccess''',1,(255,255,255))
    credits_render2=font3.render(f'''Protagnist image- Designed by pngegg''',1,(255,255,255))
    credits_render3=font3.render(f'''enemy image- Designed by clipartmax''',1,(255,255,255))

    canvas.blit(credits_render_title,(400,20))
    canvas.blit(credits_render1,(150,150))
    canvas.blit(credits_render2,(150,220))
    canvas.blit(credits_render3,(150,300))

# controls show
def controls_Screen():
    controls_render_title=font.render(f'''Controls''',1,(255,255,255))
    controls_render1=font.render(f'''Move Right-  right arrow /  d''',1,(255,255,255))
    controls_render2=font.render(f'''Move Left-  left arrow /  a''',1,(255,255,255))
    controls_render3=font.render(f'''Move Down-  down arrow /  s''',1,(255,255,255))
    controls_render4=font.render(f'''Fire- spacebar''',1,(255,255,255))

    canvas.blit(controls_render_title,(400,50))
    canvas.blit(controls_render1,(150,150))
    canvas.blit(controls_render2,(150,220))
    canvas.blit(controls_render3,(150,300))
    canvas.blit(controls_render4,(150,380))


# level show
def level_show():
    global score_x
    level_y=score_y+40
    level_render=font.render(f"Level: {level}",1,(255,255,255))
    canvas.blit(level_render,(score_x+5,score_y+50))

# Health bar
bar_width=80
bar_height=10
def Health_Bar():
    pygame.draw.rect(canvas, (255,0,0), pygame.Rect(player_x+10, player_y+90, 80, 10))
    pygame.draw.rect(canvas, (0,255,0), pygame.Rect(player_x+10, player_y+90, bar_width, bar_height))
    
# show escaped enemies
def escaped_enm():
    escaped_render=font.render(f"Escaped Enemies: {int(escaped_enemy)}",1,(255,255,255))
    canvas.blit(escaped_render,(escaped_x,escaped_y))

# endscreen show
def endscrn():
    global endscreen_y
    if activ:
        canvas.blit(endscreen,(0,endscreen_y))

# exit due to escaped enimies
def escaped_quit():
    if escaped_enemy>=5:
        escaped_render2=font_change.render(f"The enemies escaped!",1,(255,0,0))
        canvas.blit(escaped_render2,(350,350))

# BUTTONS:-
#define colours
bg = (204, 102, 0)
red = (255, 0, 0)
black = (0, 0, 0)
white = (255, 255, 255)

#define global variable
clicked = False
class button():

	#colours for button and text
	button_col = (0, 0, 0)
	hover_col = (0, 225, 0)
	click_col = (50, 150, 255)
	text_col = white
	width = 80
	height = 30

	def __init__(self, x, y, text):
		self.x = x
		self.y = y
		self.text = text

	def draw_button(self):

		global clicked
		action = False

		#get mouse position
		pos = pygame.mouse.get_pos()

		#create pygame Rect object for the button
		button_rect = pygame.Rect(self.x, self.y, self.width, self.height)
		
		#check mouseover and clicked conditions
		if button_rect.collidepoint(pos):
			if pygame.mouse.get_pressed()[0] == 1:
				clicked = True
				pygame.draw.rect(canvas,self.click_col, button_rect)

			elif pygame.mouse.get_pressed()[0] == 0 and clicked == True:
				clicked = False
				action = True
			else:
				pygame.draw.rect(canvas, self.hover_col, button_rect)
		else:
			pygame.draw.rect(canvas, self.button_col, button_rect)
		
		#add shading to button
		# pygame.draw.line(canvas, white, (self.x, self.y), (self.x + self.width, self.y), 2)
		# pygame.draw.line(canvas, white, (self.x, self.y), (self.x, self.y + self.height), 2)
		# pygame.draw.line(canvas, black, (self.x, self.y + self.height), (self.x + self.width, self.y + self.height), 2)
		# pygame.draw.line(canvas, black, (self.x + self.width, self.y), (self.x + self.width, self.y + self.height), 2)

		#add text to button
		text_img = font2.render(self.text, True, self.text_col)
		text_len = text_img.get_width()
		canvas.blit(text_img, (self.x + int(self.width / 2) - int(text_len / 2), self.y + 8))
		return action

class endscrenn_buttons():

	#colours for button and text
	button_col = (0, 0, 0)
	hover_col = (0, 225, 0)
	click_col = (50, 150, 255)
	text_col = white
	width = 80
	height = 30

	def __init__(self, x, y, text):
		self.x = x
		self.y = y
		self.text = text

	def draw_button(self):

		global clicked
		action = False

		#get mouse position
		pos = pygame.mouse.get_pos()

		#create pygame Rect object for the button
		button_rect = pygame.Rect(self.x, self.y, self.width, self.height)
		
		#check mouseover and clicked conditions
		if button_rect.collidepoint(pos):
			if pygame.mouse.get_pressed()[0] == 1:
				clicked = True
				pygame.draw.rect(canvas,self.click_col, button_rect)

			elif pygame.mouse.get_pressed()[0] == 0 and clicked == True:
				clicked = False
				action = True
			else:
				pygame.draw.rect(canvas, self.hover_col, button_rect)
		else:
			pygame.draw.rect(canvas, self.button_col, button_rect)
		
		#add shading to button
		# pygame.draw.line(canvas, white, (self.x, self.y), (self.x + self.width, self.y), 2)
		# pygame.draw.line(canvas, white, (self.x, self.y), (self.x, self.y + self.height), 2)
		# pygame.draw.line(canvas, black, (self.x, self.y + self.height), (self.x + self.width, self.y + self.height), 2)
		# pygame.draw.line(canvas, black, (self.x + self.width, self.y), (self.x + self.width, self.y + self.height), 2)

		#add text to button
		text_img = font3.render(self.text, True, self.text_col)
		text_len = text_img.get_width()
		canvas.blit(text_img, (self.x + int(self.width / 2) - int(text_len / 2), self.y + 10))
		return action

class homescreen_buttons():

	#colours for button and text
	button_col = (0, 0, 0)
	hover_col = (0, 225, 0)
	click_col = (50, 150, 255)
	text_col = white
	width = 80
	height = 30

	def __init__(self, x, y, text):
		self.x = x
		self.y = y
		self.text = text

	def draw_button(self):

		global clicked
		action = False

		#get mouse position
		pos = pygame.mouse.get_pos()

		#create pygame Rect object for the button
		button_rect = pygame.Rect(self.x, self.y, self.width, self.height)
		
		#check mouseover and clicked conditions
		if button_rect.collidepoint(pos):
			if pygame.mouse.get_pressed()[0] == 1:
				clicked = True
				pygame.draw.rect(canvas,self.click_col, button_rect)

			elif pygame.mouse.get_pressed()[0] == 0 and clicked == True:
				clicked = False
				action = True
			else:
				pygame.draw.rect(canvas, self.hover_col, button_rect)
		else:
			pygame.draw.rect(canvas, self.button_col, button_rect)
		
		# add shading to button
		# pygame.draw.line(canvas, white, (self.x, self.y), (self.x + self.width, self.y), 2)
		# pygame.draw.line(canvas, white, (self.x, self.y), (self.x, self.y + self.height), 2)
		# pygame.draw.line(canvas, black, (self.x, self.y + self.height), (self.x + self.width, self.y + self.height), 2)
		# pygame.draw.line(canvas, black, (self.x + self.width, self.y), (self.x + self.width, self.y + self.height), 2)

		#add text to button
        # font4=pygame.font.SysFont("comicsans.ttf",52)
		text_img = font.render(self.text, True, self.text_col)
		text_len = text_img.get_width()
		canvas.blit(text_img, (self.x + int(self.width / 2) - int(text_len / 2), self.y + 10))
		return action

# main loop
def main():
    global bulletTimeLimit,activ,bar_width,health,temp_health,num_enemies,i,bullet_state,player_bullet_y,cd
    global enemy_bullet_y,player_x,player_y,enemy_x,enemy_y,enemy_bullet_y_2,score,endscreen_y,timer,bullet_x

    switch=True

    clock=pygame.time.Clock()
    while switch:
        
        clock.tick(FPS)

        # blitting images
        canvas.blit(background,(0,0))
        Health_Bar()
        canvas.blit(player,(player_x,player_y))
        if timer>=200:
            enm_bullet_spawn(enemy_x[i]+35,enemy_bullet_y)

        # main functions

        # player movement:-
        key_pressed=pygame.key.get_pressed()
        right_move=key_pressed[pygame.K_d] and player_x<810 or key_pressed[pygame.K_RIGHT] and player_x<810
        left_move=key_pressed[pygame.K_a] and player_x>10 or key_pressed[pygame.K_LEFT] and player_x>10

        if key_pressed[pygame.K_a] and player_x>10 or key_pressed[pygame.K_LEFT] and player_x>10:
            player_x-=10

        elif key_pressed[pygame.K_d] and player_x<810 or key_pressed[pygame.K_RIGHT] and player_x<910:
                player_x+=10

        if right_move and left_move:
            player_x-=10

        if key_pressed[pygame.K_UP] and player_y>-1 or key_pressed[pygame.K_w] and player_y>-1 :
            player_y-=10

        elif key_pressed[pygame.K_DOWN] and player_y<480 or key_pressed[pygame.K_s] and player_y<480 :
            player_y+=10

        if keyboard.is_pressed('space'):
            if bullet_state=='ready':
                player_bullet_sound=pygame.mixer.Sound(os.path.join('Assets','Sounds','bullet.wav'))
                player_bullet_sound.set_volume(1)
                player_bullet_sound.play()
                pl_bullet_spawn(bullet_x+20,player_bullet_y+10,bullet_x+50 )

        if timer>=100:
            for i in range(num_enemies):
                global escaped_enemy,escaped,restart
                # restarting
                if restart:
                    enemy_bullet_y=enemy_y[i]+1
                    multiple_bullets.append(enm_bullet_spawn(enemy_x[i]+35,enemy_bullet_y))
                    score=0
                    health=10
                    escaped=0
                    bar_width=80

                    enemy_x[i]=random.randint(10,930)
                    enemy_y[i]=-20

                    player_x=460
                    player_y=480
                    
                else:
                    pass

                # enemy movement:-
                enemy_spawner(enemy_x[i],enemy_y[i],i)
                enemy_y[i]+=1
                if enemy_y[i]>=630:
                    escaped_enemy+=1
                    escaped_enm()
                    enemy_x[i]=random.randint(10,930)
                    enemy_y[i]=-20
                if escaped_enemy>=5:
                    escaped=True
                    activ=True
                    END_SCREEN()
                    switch=False

                # enemy bullet movement
                if enemy_bullet_y>=bulletTimeLimit :
                    enemy_bullet_y=enemy_y[i]+1
                    multiple_bullets.append(enm_bullet_spawn(enemy_x[i]+35,enemy_bullet_y))
                    
                if enemy_bullet_state=='fire':
                    # enemy_bullet_y=enemy_y[i]+1
                    enm_bullet_spawn(enemy_x[i]+35,enemy_bullet_y)
                    enemy_bullet_y+=1

                # COLLISIONS:-

                # player's bullet hits enemy
                bullet_x=player_x
                collision_blt=collide_bullet(enemy_x[i],enemy_y[i],bullet_x,player_bullet_y,i)
                if collision_blt and bullet_state=='fire':
                    bullet_state='ready'
                    enemy_x[i]=random.randint(10,930)
                    enemy_y[i]=-10
                    score+=0.1
                    os.chdir("C:\\ProgramData\\HeroesOFGalaxy_Score")
                    with open('HISCORE.txt','r') as f:
                        hiscore_storer=f.read()
                    hiscore_value=hiscore_storer
                    if int(hiscore_value)<int(score):
                        # os.remove(os.path.join('Assets','Score','HISCORE.txt'))
                        with open('HISCORE.txt','w') as l:
                            data4=l.write(str(int(score)))
                    else:
                        pass
                    # os.chdir(cd)
                    os.chdir(cd)

                if score>=2:
                    # num_enemies-=1
                    second_wave()
                
                if score>=50:
                    third_wave()

                # enemy's bullet hits player
                collision_blt2=collide_bullet_player(enemy_x[i]+35,enemy_bullet_y,player_x,player_y,i)
                if collision_blt2:
                    if restart==False:
                        temp_health-=0.1
                    if int(temp_health)%1==0:
                        health-=1

                    if health<=-1000:
                        player_x=850
                        activ=True
                        timer=0
                        END_SCREEN()
                        switch=False

                    if health<10 and health>=0:
                        bar_width-=0.5
                    elif health<0:
                        bar_width-=0.5
                    
                    if bar_width<=0:
                        activ=True
                        END_SCREEN()
                        switch=False

                # player and enemy collides
                collision_enm=collide_enemy(enemy_x[i],enemy_y[i],player_x,player_y)
                if collision_enm:
                    if restart==False:
                        health-=1
                    if health<=0:
                        if restart==False:
                            player_x=12990
                        activ=True
                        END_SCREEN()
                        switch=False

        # player bullet movement
        if player_bullet_y<=-20:
            player_bullet_y=player_y-60
            bullet_state='ready'

        if bullet_state=='fire':
            pl_bullet_spawn(bullet_x+20,player_bullet_y+30,bullet_x+50)
            player_bullet_y-=30

        # exit button
        exit_btn=button(10,50,"EXIT")

        if exit_btn.draw_button():
            switch=False
            pygame.quit()
            sys.exit()
        
        
        restart=False
        level_show()
        escaped_enm()
        show_score()
        pygame.display.update()

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                switch=False
                
        if switch==False:
            pygame.quit()
            sys.exit()
            break
        
        timer+=1

# ---------------------------------------------------------------------------------------------------------------------------------   
# END SCREEN

def END_SCREEN():
    time.sleep(1)
    global endscreen,activ,endscreen_y,restart,escaped_enemy,health,bar_width,level,score,bulletTimeLimit,player_x,player_y,hiscore_switch,activ,hiscore_value
    end_switch=True
    hiscore_switch=True
    while end_switch:
        if endscreen_y!=0:
            for i in range(690):
                endscreen_y+=1
                endscrn()
                break
        elif endscreen_y==0:
            # show hiscore score
            def hiscore_show():
                global hiscore_value,hiscore_switch
                os.chdir('C:\\ProgramData\\HeroesOFGalaxy_Score')
                with open('HISCORE.txt','r') as f:
                    store_hiscore=f.read()
                hiscore_value=store_hiscore
                hiscore_render=font.render(f"Hi-Score: {int(hiscore_value)}",1,(255,255,255))
                canvas.blit(hiscore_render,(270,480))
                # os.chdir(cd)
                os.chdir(cd)

            # endscrn()
            escaped_quit()
            show_score()
            hiscore_show()

            # exit button2
            exit_button=endscrenn_buttons(200,400,'Exit')
            exit_button.width=(200)
            exit_button.height=(40)
            if exit_button.draw_button():
                end_switch=False
                pygame.quit()
                sys.exit()
            else:
                pass
            
            # play again button
            play_again=endscrenn_buttons(640,400,'Play Again')
            play_again.width=(200)
            play_again.height=(40)
            if play_again.draw_button():
                activ=False
                restart=True
                endscreen_y=-1000
                escaped_enemy=0
                player_x=460
                player_y=480
                escaped=False
                health=10
                bar_width=80
                level=1
                score=0
                bulletTimeLimit=5000
                enemy_bullet_state='ready'
                main()
                end_switch=False
                
            else:
                pass

            # goto homescreen
            home_button=endscrenn_buttons(420,400,'HOME')
            home_button.width=(200)
            home_button.height=(40)
            if home_button.draw_button():
                endscreen_y=-1000
                activ=False
                Home_Screen()
                end_switch=False

            
            # reset hiscore 
            reset_button=endscrenn_buttons(420,530,'Reset Hiscore')
            reset_button.width=(200)
            reset_button.height=(40)
            if reset_button.draw_button():
                endscrn()
                os.chdir('C:\\ProgramData\\HeroesOFGalaxy_Score')
                with open('HISCORE.txt','w') as f:
                    hiscore_scorer=f.write('0')
                os.chdir(cd)
                hiscore_show()
            else:
                pass
        
        pygame.display.update()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                end_switch=False

        if end_switch==False:
            pygame.quit()
            sys.exit()

        
# ---------------------------------------------------------------------------------------------------------------------------------  
# HOME SCREEN

def Home_Screen():
    global endscreen,activ,endscreen_y,restart,escaped_enemy,health,bar_width,level,score,bulletTimeLimit,player_x,player_y
    home_switch=True
    while home_switch:
        homescreen=pygame.image.load(os.path.join('Assets','images','Homescreen.jpg'))
        homescreen=pygame.transform.scale(homescreen,(WIDTH,HEIGHT+30))
        canvas.blit(homescreen,(0,0))
        # pygame.display.update()

        # exit button-3
        exit_button3=homescreen_buttons(190,500,'Exit')
        exit_button3.width=(170)
        exit_button3.height=(50)
        if exit_button3.draw_button():
            home_switch=False
        
        # PLAY button
        play_button=homescreen_buttons(250,400,'PLAY')
        play_button.width=(550)
        play_button.height=(50)
        if play_button.draw_button():
            activ=False
            restart=True
            endscreen_y=-1000
            escaped_enemy=0
            player_x=460
            player_y=480
            escaped=False
            health=10
            bar_width=80
            level=1
            score=0
            bulletTimeLimit=5000
            enemy_bullet_state='ready'
            main()

        # credits button
        credits_button=homescreen_buttons(660,500,'Credits')
        credits_button.width=(200)
        credits_button.height=(50)
        if credits_button.draw_button():
            Credits_Screen()

        # controls button
        controls_button=homescreen_buttons(410,500,'Controls')
        controls_button.width=(200)
        controls_button.height=(50)
        if controls_button.draw_button():
            Controls_Screen()

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                home_switch=False

        if home_switch==False:
            pygame.quit()
            sys.exit()
            break
            
        pygame.display.update()

# ----------------------------------------------------------------------------------------------------------------------------------
# credits page

def Credits_Screen():
    global restart
    cred_switch=True
    cred_x=900
    while cred_switch:
        credit_page=pygame.image.load(os.path.join('Assets','images','Black-Motion-Background.jpg'))
        credit_page=pygame.transform.scale(credit_page,(WIDTH,HEIGHT))
        # credits_show1()

        if cred_x!=0:
            for i in range(900):
                cred_x-=60
                canvas.blit(credit_page,(cred_x,0))
                break
        elif cred_x==0:
            canvas.blit(credit_page,(0,cred_x))
            credits_show1()
             # back
            back_button=homescreen_buttons(150,500,'back')
            back_button.width=(200)
            back_button.height=(50)
            if back_button.draw_button():
                Home_Screen()
                cred_switch=False

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                cred_switch=False

        if cred_switch==False:
            pygame.quit()
            sys.exit()
            break
            
        pygame.display.update()

# controls screen
def Controls_Screen():
    global restart
    control_switch=True
    control_x=900
    while control_switch:
        control_page=pygame.image.load(os.path.join('Assets','images','Black-Motion-Background.jpg'))
        control_page=pygame.transform.scale(control_page,(WIDTH,HEIGHT))
        # credits_show1()

        if control_x!=0:
            for i in range(900):
                control_x-=60
                canvas.blit(control_page,(control_x,0))
                break
        elif control_x==0:
            canvas.blit(control_page,(0,control_x))
            controls_Screen()
            # back2
            back_button2=homescreen_buttons(150,500,'back')
            back_button2.width=(200)
            back_button2.height=(50)
            if back_button2.draw_button():
                Home_Screen()
                control_switch=False

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                control_switch=False

        if control_switch==False:
            pygame.quit()
            sys.exit()
            break
            
        pygame.display.update()



Home_Screen()
 

    