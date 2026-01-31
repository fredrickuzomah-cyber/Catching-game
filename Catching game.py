import pgzrun,random,pyautogui
score=0
WIDTH,HEIGHT=pyautogui.size()
print(pyautogui.size())

Tom=Actor("Tom")
Tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
Jerry=Actor("Jerry")
Jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
print("Tom")
message=("Catch Jerry")
def draw():

    screen.blit("bg1.jpg",(0,0))
    Tom.draw()
    Jerry.draw()
    screen.draw.text(message,(50,50))
    screen.draw.text("score="+str(score),(55,80))
def update():
    global message,score
    if keyboard.left:
        Tom.x-=10
    if keyboard.right:
        Tom.x+=10
    if keyboard.up:
        Tom.y-=10
    if keyboard.down:
        Tom.y+=10

    if Tom.colliderect(Jerry):
        message=("You caught jerry")
        Jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
        score=score+10
   
   
    else:
        message="Try catching Jerry"

pgzrun.go()