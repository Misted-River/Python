import pygame
from pygame.locals import *
from sys import exit    
from screeninfo import get_monitors
import os
import sys

def resource_path(path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, path)

for m in get_monitors():
    print(m.width, m.height)

w = m.width
h = m.height

timer = pygame.time.Clock()

pygame.init()

canvas = pygame.display.set_mode((w, h)) # canvas size -> creates screen -> background
background = pygame.image.load(resource_path('place_holder.png')).convert() # initialise image -> surface2

pygame.draw.rect(canvas, (255, 0, 0), (10, 10, 100, 100))

#fontTitle = pygame.font.SysFont("arial", 10)
#textTitle = fontTitle.render("Observe (click) on objects to examine them", True, (0, 0, 255))
#rectTitle = textTitle.get_rect(center=canvas.get_rect().center)

# constants
position = (0,0)
bottom_line_height = 100 # move based on this height, which is centered

pygame.mixer.music.load(resource_path('Untitlede.wav')) # load music

# set up objects
path = pygame.image.load(resource_path('pa_plave.png')).convert_alpha() # patyhway moves -> surface2
path_scene2 = pygame.image.load(resource_path('p.png')).convert_alpha() # patyhway moves -> surface2

player = pygame.image.load(resource_path('comet_stationary.png')).convert_alpha() # player image -> surface2
rocks = pygame.image.load(resource_path('rocks.png')).convert_alpha() # rocks on pathways, move same as path
dust = pygame.image.load(resource_path('cosmic_dust.png')).convert_alpha() # cosmic dust on pathways, move same as path
dot = pygame.image.load(resource_path('dot.png')).convert_alpha() # cosmic dust on pathways, move same as path
scrap = pygame.image.load(resource_path('city_scrap.png')).convert_alpha() # cosmic dust on pathways, move same as path
cracks = pygame.image.load(resource_path('cracks.png')).convert_alpha() # cosmic dust on pathways, move same as path
line = pygame.image.load(resource_path("line.png")).convert_alpha() # line to go to next scene

# labels in scene 1
dust_label = pygame.image.load(resource_path('dust_label.png')).convert_alpha() # cosmic dust on pathways, move same as path
ring_label = pygame.image.load(resource_path('ring_label.png')).convert_alpha() # cosmic dust on pathways, move same as path
scrap_label = pygame.image.load(resource_path('scrap_label.png')).convert_alpha() # cosmic dust on pathways, move same as path

# comet costumes (anim frames for scene 1)
comet_1 = pygame.image.load(resource_path('1.png')).convert_alpha() # cosmic dust on pathways, move same as path
comet_2 = pygame.image.load(resource_path('2.png')).convert_alpha() # cosmic dust on pathways, move same as path
comet_3 = pygame.image.load(resource_path('3.png')).convert_alpha() # cosmic dust on pathways, move same as path
comet_4 = pygame.image.load(resource_path('4.png')).convert_alpha() # cosmic dust on pathways, move same as path
comet_5 = pygame.image.load(resource_path('5.png')).convert_alpha() # cosmic dust on pathways, move same as path

back = pygame.image.load(resource_path('back.png')).convert_alpha() # cosmic dust on pathways, move same as path

# right / left -> will be flipped
# top/ down will be flipped

# #----------------------------------------------------------------------------------
path_rect = path.get_rect()
p2_rect = path_scene2.get_rect()


width_path = path_rect.width
height_path = path_rect.height

# resizing to fit
path = pygame.transform.smoothscale(path,(width_path*1.7, height_path*1.7))

comet_1 = pygame.transform.smoothscale(comet_1,(500/2,343/2))
comet_2 = pygame.transform.smoothscale(comet_2,(500/2,343/2))
comet_3 = pygame.transform.smoothscale(comet_3,(500/2,343/2))
comet_4 = pygame.transform.smoothscale(comet_4,(500/2,343/2))
comet_5 = pygame.transform.smoothscale(comet_5,(500/2,343/2))

player = pygame.transform.smoothscale(player,(500/2,343/2))

rocks = pygame.transform.smoothscale(rocks,(width_path*1.7, height_path*1.7))
dust = pygame.transform.smoothscale(dust,(width_path*1.7, height_path*1.7))
scrap = pygame.transform.smoothscale(scrap,(width_path*1.7, height_path*1.7))
cracks = pygame.transform.smoothscale(cracks,(width_path*1.7, height_path*1.7))
line = pygame.transform.smoothscale(line,(width_path*1.7, height_path*1.7))
background = pygame.transform.smoothscale(background,(w,h)) # resizing image
dot = pygame.transform.smoothscale(dot,(15,10)) # resizing image


#player.set_colorkey((255,255,255))
dot.set_colorkey((255,255,255))


path_mask = pygame.mask.from_surface(path)
dust_mask = pygame.mask.from_surface(dust)
player_mask = pygame.mask.from_surface(player)
dot_mask = pygame.mask.from_surface(dot) # create mask for circle
line_mask = pygame.mask.from_surface(line)
cracks_mask = pygame.mask.from_surface(cracks)
scrap_mask = pygame.mask.from_surface(scrap)


path_rect = path.get_rect()
player_rect = player.get_rect() #  original player position (rect(0,0,300,180))
dot_rect = dot.get_rect() # original circle position (rect(0,0,10,10))
rocks_rect = path_rect # rocks is same rect as path's recxtangle
dust_rect = path_rect # dust is same rect as path's recxtangle
scrap_rect = path_rect # scraps is same rect as path's recxtangle
cracks_rect = path_rect # cracks is same rect as path's recxtangle
line_rect = path_rect

# extra for path
width_path = path_rect.width
height_path = path_rect.height
#----------------------------------------------------------------------------------
pygame.display.set_caption("Welcome to The Pathways") # name of game for window

exit = False

scene = "none"
right = "none"
frame = 0
#velo = 2 # up down direction
#velo_path = 1 # up down direction

pygame.event.get()
pygame.display.set_icon(back) # icon for window

def canv_blit_rest():
    canvas.blit(dot, (mx,my)) # render image onto surface, original position


def canvas_blit_scene1(move,scene):
    if scene == 1:
        canvas.blit(background, dest=position) # render image onto surface, background
        canvas.blit(path, (x_path,y_path)) # render image onto surface, original position
        canvas.blit(rocks, (x_path,y_path)) # render image onto surface, rocks
        canvas.blit(dust, (x_path,y_path)) # render image onto surface, dust
        canvas.blit(scrap, (x_path,y_path)) # render image onto surface, scraps
        canvas.blit(cracks, (x_path,y_path)) # render image onto surface, cracks
        #canvas.blit(line,(x_path,y_path))
        #canvas.blit(textTitle, rectTitle)
        
        if move == True and frame == 1:
            player = comet_1
            if right == "yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
            
        elif move == True and frame == 2:
            player = comet_2
            if right=="yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
        elif move == True and frame == 3:
            player = comet_3
            if right=="yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
        elif move == True and frame == 4:
            player = comet_4
            if right=="yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
        elif move == True and frame == 5:
            player = comet_5
            if right=="yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
        else:
            player = comet_3
            if hist_right[0] == "yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(15)
                canv_blit_rest()

        
    
    elif scene == 2:
        canvas.blit(background, dest=position) # render image onto surface, background
        canvas.blit(path, (x_path,y_path)) # render image onto surface, original position
        if move == True and frame == 1:
            player = comet_1
            if right == "yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                    
        elif move == True and frame == 2:
            player = comet_2
            if right=="yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
        elif move == True and frame == 3:
            player = comet_3
            if right=="yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
        elif move == True and frame == 4:
            player = comet_4
            if right=="yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
        elif move == True and frame == 5:
            player = comet_5
            if right=="yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
        else:
            player = comet_3
            if hist_right[0] == "yes":
                player = pygame.transform.flip(player, True, False)
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)
                
            else:
                canvas.blit(player, (x,y)) # render image onto surface, original position
                timer.tick(20)

            
    
def canvas_blit_start():
    canvas.blit(background, dest=position) # render image onto surface, background
    canvas.blit(path, (x_path,y_path)) # render image onto surface, original position
    canvas.blit(rocks, (x_path,y_path)) # render image onto surface, rocks
    canvas.blit(dust, (x_path,y_path)) # render image onto surface, dust
    canvas.blit(line,(x_path,y_path))
    canvas.blit(scrap, (x_path,y_path)) # render image onto surface, scraps
    canvas.blit(cracks, (x_path,y_path)) # render image onto surface, cracks
    canvas.blit(player, (x,y)) # render image onto surface, original position
    canvas.blit(dot, (mx,my)) # render image onto surface, original position


def canvas_blit_labels(label):
    if label == "dust":
        canvas.blit(dust_label, (mx,my)) # render image onto surface, original position
    elif label == "ring":
        canvas.blit(ring_label, (mx,my)) # render image onto surface, original position
    elif label == "scrap":
        canvas.blit(scrap_label, (mx,my)) # render image onto surface, original position

def anim_walk_lr():
    print("images go here")

def anim_walk_td():
    print("images go here")

def direction_walk(direction):
    if direction == "left":
        print("insert walk anim here-> have picture and blit over each other as player moves")
    elif direction == "right":
        print("insert walk anim here-> have picture and blit over each other as player moves")
    elif direction == "top":
        print("insert walk anim here-> have picture and blit over each other as player moves")
    elif direction == "down":
        print("insert walk anim here-> have picture and blit over each other as player moves")


# player 
x = 800 # position x
y = 345 # position y

x_path = -365
y_path = 240

mx,my = pygame.mouse.get_pos()

width = player.get_width()
height = player.get_height()

items_found = 0

#----------------------------------------------------------------------------------
canvas_blit_start()

hist = ["none","none"] # history of last key pressed
hist_right = [""]

clicks = "none"
move = "none"

start = True
restraints = False

dust_click = "not found"
scrap_click = "not found"
ring_click = "not found"

pygame.mixer.music.play(-1) # start music -> plays indefinitely
pygame.mixer.music.set_volume(0.2)

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: # left click
            click_position = event.pos # location mouse -> middle
            clicks = True
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1: # left click
            click_position = event.pos # location mouse -> middle
            clicks = False

    player_mask = pygame.mask.from_surface(player)

    mx,my = pygame.mouse.get_pos()

    keys = pygame.key.get_pressed()
    w = keys[pygame.K_w]
    a = keys[pygame.K_a]
    s = keys[pygame.K_s]
    d = keys[pygame.K_d]
    shift = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]

    frame +=1
    if frame == 6:
        frame = 1
    if move == True:
        move = True
    else:
        move = False # idle

    if not s and not d and not a and not w:
        move = False
        right = "none"

        

    """if shift:
        if w and not poi:
            velo = 2 # up down direction
            velo_path = 18 # up down direction
        elif a and not poi:
            velo = 2 # up down direction
            velo_path = 18 # up down direction
        elif s and not poi:
            velo = 2 # up down direction
            velo_path = 18 # up down direction
        elif d and not poi:
           velo = 2 # up down direction
           velo_path = 18 # up down direction
"""

    #if x < 0: 
        #x = 0
   
    if x > 1920 - width/1.5: 
        x = 1920 - width/1.5
    
    #if y < 0: 
        y = 0
    
    elif y > 1080 - height/1.5: 
        y = 1080 - height/1.5


    

    #if w and poi and hist[0] == "none":
        #if a or d:
            #y_path += velo_path
            #y -= velo
    #if s and poi and hist[0] == "none":
        #if a or d:
            #y_path += velo_path
            #y -= velo

    offset = (x - x_path), (y - y_path)
    over_off = (x_path - mx ), (y_path - my)
        
    poi = path_mask.overlap(player_mask,(offset))
    poi_scraps = dot_mask.overlap(scrap_mask,(over_off))
    poi_cracks = dot_mask.overlap(cracks_mask,(over_off))
    poi_dot = dot_mask.overlap(dust_mask,(over_off))
        
    poi_next = line_mask.overlap(player_mask,(offset))
    
    if (hist[0] == "none") and poi :
        if w and a:
            hist[0] ="a"
            hist[0] ="w"
        if w and d:
            hist[0] ="d"
            hist[0] ="w"
        if s and a:
            hist[0] ="a"
            hist[0] ="s"
        if s and d:
            hist[0] ="d"
            hist[0] ="s"

        # 1. Save safe positions before moving
    old_x, old_y = x, y
    old_x_path, old_y_path = x_path, y_path
    move = False

    # 2. Move normally
    if keys[pygame.K_w]:
        move = True
        y -= velo
        y_path += velo_path
    if keys[pygame.K_s]:
        move = True
        y += velo
        y_path -= velo_path
    if keys[pygame.K_a]:
        move = True
        right = "no"
        hist_right[0] = "no"
        x -= velo
        x_path += velo_path
    if keys[pygame.K_d]:
        move = True
        right = "yes"
        hist_right[0] = "yes"
        x += velo
        x_path -= velo_path
    
    offset = (int(x - x_path), int(y - y_path))

    # Wall collision check
    if path_mask.overlap(player_mask, offset):
        x, y = old_x, old_y
        x_path, y_path = old_x_path, old_y_path

    # Next scene line check
    if scene == 1 and line_mask.overlap(player_mask, offset):
        if dust_click == "found" and scrap_click == "found" and ring_click == "found":
            scene = 2
            path = path_scene2
            path_mask = pygame.mask.from_surface(path_scene2)
            x_path, y_path = 0, 0
            x, y = 800, 345
        else:
            # Block player from crossing the line early
            x, y = old_x, old_y
            x_path, y_path = old_x_path, old_y_path
            print("You need to find all 3 items before you can go to the next scene")
    

    # variables for movement speed
    blok = "no"

    if poi:
        blok = "yes"
        velo = -1
        velo_path = -15
    else:
        velo = 1 # up down direction
        velo_path = 15 # up down direction

    #print("velo:",velo)
    print("tewst:",velo_path)

    if start:
        print("start intro cutscenes")
        start = False
        scene = 1

    
    print("dust_click:",dust_click)
    print("scrap_click:",scrap_click)
    print("ring_click:",ring_click)

    

    if scene == 1: # set of main area and secondary areas
        
        if clicks == True:
            if poi_dot:
                dust_click = "found"
                canvas_blit_labels("dust")
                
            elif poi_scraps:
                scrap_click = "found"
                canvas_blit_labels("scrap")
            elif poi_cracks:
                ring_click = "found"
                canvas_blit_labels("ring")

        #print("hist[0]",hist[0]) # one key
        #print("hist[1]",hist[1]) # second key


        if poi_next and dust_click == "found" and scrap_click == "found" and ring_click == "found":
            poi_next = False

            scene = 2

            path = path_scene2

            x_path = 0
            y_path = 0


            x = 800 # position x
            y = 345 # position y

            path_mask = pygame.mask.from_surface(path_scene2)

            

        elif poi_next and (dust_click != "found" or scrap_click != "found" or ring_click != "found"):
            print("you need to find all 3 items before you can go to the next scene")

           
    pygame.display.update()
    if scene == 1:
        canvas_blit_scene1(move,1)
    elif scene == 2:
        canvas_blit_scene1(move,2)

pygame.quit()

