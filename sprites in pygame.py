import pygame as py
import random
import time

py.init()
screen=py.display.set_mode((700, 700))
py.display.set_caption("Sprites test")
person=py.image.load("Screenshot 2026-05-31 191526.png")
person2=py.image.load("Bee.png")
person=py.transform.scale(person, (150, 150))
person2=py.transform.scale(person2, (50, 50))
personsprite=person.get_rect()
person2sprite=person2.get_rect()
personsprite.center=(350,350)
person2sprite.center=(200, 200)
running=True
timeup=False
score=0
count=0
increasetimer=py.USEREVENT+1
timeevent=py.time.set_timer(increasetimer, 1000)

font1=py.font.SysFont("Arial", 20)
text1=font1.render("Score= "+ str(score), True, "black")

font2=py.font.SysFont("Arial", 20)
text2=font2.render("Time surpassed= "+ str(count) + "/ 30", True, "black")
while running:
    starttime= time.time()
    for e in py.event.get():
        if e.type == py.QUIT:
            running = False
        if e.type==increasetimer and timeup == False:
            count=count+1
            text2=font2.render("Time surpassed= "+ str(count) + "/ 30", True, "black")
    if count==30:
        text2=font2.render("Time has run out! (30/30)", True, "black")
        timeup=True

    keys=py.key.get_pressed()
    if keys[py.K_RIGHT] and person2sprite.x<700:
        person2sprite.x=person2sprite.x+6

    if keys[py.K_LEFT] and person2sprite.x>0:
        person2sprite.x=person2sprite.x-6

    if keys[py.K_UP] and person2sprite.y>0:
        person2sprite.y=person2sprite.y-6

    if keys[py.K_DOWN] and person2sprite.y<700:
        person2sprite.y=person2sprite.y+6
    
    if personsprite.colliderect(person2sprite) and timeup==False:
        rx=random.randint(5, 695)
        ry=random.randint(5, 695)
        personsprite.center= (rx, ry)
        score=score+1
        text1=font1.render("Score= "+ str(score), True, "black")
    




    screen.fill("light yellow")
    screen.blit(person, personsprite)
    screen.blit(text1, (5, 50))
    screen.blit(person2, person2sprite)
    screen.blit(text2, (5, 75) )
    py.display.update()
   # endtime=time.time()
   # elapsedtime= endtime-starttime
py.quit()

