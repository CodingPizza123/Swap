import pygame,sys,time
from math import *
import Spike

# Dev Mode
Dev_Mode = False
# Ultra Dev Mode
Ultra_Dev_Mode = False
Username = input("Username: ")
if Username == "Ujilus_Dev":
    print("Recognised Dev...")
    time.sleep(1)
    print("Admin Permission Granted.")
    if input("Activate Ultra_Dev_Mode?: ") == "Yes":
        Ultra_Dev_Mode = True
        print("Ultra_Dev_Mode has been activated.")
    else:
        if input("Regular Dev_Mode?: ") == "Yes":
            Dev_Mode = True
            print("Dev_Mode has been activated.")
else:
    print(f"Have Fun {Username}")
if Ultra_Dev_Mode:
    Dev_Mode=True

Normal_Font = "Segoe Print"
Dev_Font = "Futura"
Ultra_Dev_Font = "Verdana"

if Ultra_Dev_Mode:
    Fond = Ultra_Dev_Font
elif Dev_Mode:
    Fond = Dev_Font
else:
    Fond = Normal_Font


# initialise Pygame
pygame.init()

# Display
size=(500,500)
screen=pygame.display.set_mode(size)
edge_width = 30
width = screen.get_width()-edge_width
height = screen.get_height()-edge_width

# Spikes
SpikeList = [Spike.Spike(edge_width,2,500,500,height-50) for i in range(5)]
spike = pygame.image.load("Spike.png")
pikeS = pygame.transform.flip(spike,0,1)

# Display Cosmetics
pygame.display.set_caption("Swap")
FunnyIcon = False
if not FunnyIcon:
    pygame.display.set_icon(spike)

# Fps
Fps = 60
Clock = pygame.time.Clock()

#Points
Counter = pygame.font.SysFont(Fond,size=100)
end = pygame.font.SysFont("Impact",size=200)
Points = 0
Pointmode = 1

# Colors:
bg_color=(255,0,180)
Player_Color = (255,255,255)

# Player
Player_size=(50,50)
Player_pos=(250,400)
Player= pygame.rect.Rect(Player_pos,Player_size)
Player_speed = 10
Max_Vel = 10
Vel_y = 0

# Hurtbox
Hurtbox = Player.inflate(-20,-20)
Hurtbox.move_ip(10,10)

# gravity
gravity = 1

#Logic
Space = False




# Background
Bg_1 = pygame.image.load("Swap_Bg_1.png")
Scroll_Speed = -1
Bg_Rect = pygame.rect.Rect((0,0),Bg_1.get_size())
Bgx = 0
Bgy = 0

# main Game loop
Jump = False
while 1:
    if Dev_Mode:
        PHBC=(0,255,0)

    # Event Handling
    key = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT or key[pygame.K_ESCAPE]==True:
            pygame.quit()
            sys.exit()

    # Make x and y usable
    x,y = Player_pos

    # Key Input
    if key[pygame.K_d]:
        x += Player_speed
    if key[pygame.K_a]:
        x -= Player_speed
    if key[pygame.K_SPACE]:
        if Space == False :
            if Jump:
                gravity = 0 - gravity
        Space = True
    else:
        Space = False
    # Gravity
    if not (y-Player.height >= height or y < edge_width):
        Vel_y += gravity
    y += Vel_y

    # Edge Collision
    if x+Player.width > width:
        x = min(x, width-Player.width)
    if x < edge_width:
        x = max(edge_width,x)
    if y+Player.height > height:
        Jump = True
        Vel_y = 0
        y = min(y+Player.height,height-Player.height)
    elif y < edge_width:
        Jump = True
        Vel_y = 0
        y = max(edge_width,y)
    else:
        Jump = False

    # Update Positions
    Player_pos=(x,y)
    Player.topleft = Player_pos
    Hurtbox.x,Hurtbox.y = x+10,y+10
    # Frame Limiting
    Clock.tick(Fps)

    # Background scrolling
    Bgx += Scroll_Speed
    Bgx %= 500
    Bgy += sin(Bgx*0.1)*0.5
    Bg_Rect.midtop = (Bgx,Bgy)



    # Drawing
    screen.fill(bg_color)
    screen.blit(Bg_1,Bg_Rect,Bg_1.get_bounding_rect())
    pygame.draw.rect(screen,(0,0,0),screen.get_bounding_rect(),edge_width)
    pygame.draw.rect(screen,Player_Color,Player)

    # Spikes
    for pike in SpikeList:
        SpikeRect = pygame.rect.Rect(pike.Get_Pos(),(30,30))
        SpikeRect.move_ip(10,10)
        if SpikeRect.colliderect(Hurtbox):
            if Dev_Mode:
                PHBC=(255,0,0)
            else:
                print("Starting Shutoff in:")
                for i in range(10,0,-1):
                    screen.fill("Black")
                    lol = end.render(f"{i}", True, "White")
                    screen.blit(lol, (screen.get_width() / 2 - lol.get_width() / 2,screen.get_height() / 2 - lol.get_height() / 2))
                    print(i)
                    pygame.display.update()
                    time.sleep(1)
                screen.fill("Black")
                lol = end.render("Bye!", True, "Red")
                screen.blit(lol, (screen.get_width() / 2 - lol.get_width() / 2,screen.get_height() / 2 - lol.get_height() / 2))
                print("Shutting off...")
                pygame.display.update()
                time.sleep(2)
                pygame.quit()
                sys.exit()
        screen.blit(spike,pike.Get_Pos(),screen.get_bounding_rect())
        if Dev_Mode:
            pygame.draw.rect(screen,(255,255,0),SpikeRect,3)
        if Ultra_Dev_Mode:
            pygame.draw.line(screen,(0,0,255),SpikeRect.center,Player.center,3)
        pike.Move()
        Points += pike.point
    Point = Counter.render(f"{Points}",True,(255,192, 210))
    screen.blit(Point,(screen.get_width()/2-Point.get_width()/2,screen.get_height()/2-Point.get_height()/2))



    pygame.draw.rect(screen,(0,0,0),screen.get_bounding_rect(),edge_width)
    if Dev_Mode:
        pygame.draw.rect(screen,PHBC,Hurtbox,3)


    #update display
    pygame.display.update()

    # Funny Icon
    if FunnyIcon:
        pygame.display.set_icon(screen)
