import pgzrun,random,pyautogui
score=0
WIDTH,HEIGHT=pyautogui.size()
print(pyautogui.size())

mario=Actor("mario")
mario.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
bowser=Actor("bowser")
bowser.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
print("Mario")
message=("Shoot bowser save mario")
def draw():

    screen.clear()
    mario.draw()
    bowser.draw()
    screen.draw.text(message,(50,50))
    screen.draw.text("score="+str(score),(55,80))
def on_mouse_down(pos):
    global message,score
    if mario.collidepoint(pos):
        message=("Uh Oh looks like you got the wrong guy!")
        mario.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
        score=score-5
    elif bowser.collidepoint(pos):
        bowser.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
        message="Well done you have got bowser"
        score=score+10
    else:
        message="Try catching an enemy"

pgzrun.go()