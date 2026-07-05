import turtle
import random

score=0
level=1
enemy_ls=[]

#Create background#
bg=turtle.Screen()
bg.bgcolor("#C1AD96")
bg.title("🤎Game🤎")
bg.setup(600,600)

#register the invader.gif#
bg.register_shape("pixel.gif")

border_pen=turtle.Turtle()
border_pen.color("white")
border_pen.speed(12)
border_pen.penup()
border_pen.setposition(-250,-250)
border_pen.pendown()
border_pen.pensize(3)

#Draw the border#
for i in range(4):
    border_pen.fd(500)
    border_pen.lt(90)
border_pen.hideturtle()

#Create player#
player=turtle.Turtle()
player.color("#F0E4D7")
player.speed(0)
player.shape("triangle")
player.penup()
player.setposition(0,-240)
player.setheading(90)
playerspeed=10

#Create Enemy#
enemy=turtle.Turtle()
enemy_ls.append(enemy)
enemy.shape("pixel.gif")
enemy.penup()
enemy.speed(0)
enemy.setposition(0,240)
enemyspeed=1

#Create pen turtle#
pen=turtle.Turtle()
pen.color("#A08679")
pen.penup()
pen.speed(0)
pen.setposition(0,260)
pen.write("Score:{}   Level:{}".format(score,level),align="center",font=("Helvetica",20,"italic","bold"))
pen.hideturtle()

#Move player#
def left():
    x=player.xcor()
    x-=playerspeed
    if x<-250:
        x=-250
    player.setx(x)

def right():
    x=player.xcor()
    x+=playerspeed
    if x>250:
        x=250
    player.setx(x)

def up():
    y=player.ycor()
    y+=playerspeed
    if y>250:
        y=250
    player.sety(y)

def down():
    y=player.ycor()
    y-=playerspeed
    if y<-250:
        y=-250
    player.sety(y)

#Binding keyboard#
bg.listen()
bg.onkeypress(left,"a")
bg.onkeypress(right,"d")
bg.onkeypress(up,"w")
bg.onkeypress(down,"s")

def level_up_enemy():
    enemy_ls.append(turtle.Turtle())
    for enemy in enemy_ls:
        enemy.shape("pixel.gif")
        enemy.penup()
        enemy.speed(12)
        enemy.setposition(random.randint(-240,240),random.randint(240,250))
        enemyspeed=3
def level_down_enemy():
    rem_enemy=enemy_ls.pop()
    rem_enemy.goto(500,500)
    for enemy in enemy_ls:
        enemy.shape("pixel.gif")
        enemy.penup()
        enemy.speed(12)
        enemy.setposition(random.randint(-240,240),random.randint(240,250))
        enemyspeed=3

while True:
    if level==0:
        pen.penup()
        pen.goto(0,0)
        pen.pendown()
        pen.write("YOU LOST <3", align="center",font=("helvetica", 40, "bold"))
        player.hideturtle()
        pen.hideturtle()
        for enemy in enemy_ls:
            enemy.hideturtle()
        break
    elif level == "Levels completed! ^-^":            
        pen.penup()
        pen.goto(0,0)
        pen.pendown()
        pen.write("THE END <3", align="center",font=("helvetica", 40, "bold"))
        player.hideturtle()
        pen.hideturtle()
        for enemy in enemy_ls:
            enemy.hideturtle()
        break
    else:
        for enemy in enemy_ls:
            y = enemy.ycor()
            y-= enemyspeed
            enemy.sety(y)
            if enemy.ycor()<-250:
                x=random.randint(-240,240)
                y=random.randint(240,250)
                enemy.goto(x,y)
                score -=5
                if score <=0 and level==1:
                    level-=1
                elif score <20 and level==2:
                    level-=1
                    level_down_enemy()
                elif score >=20 and score <35 and level==3:
                    level-=1
                    level_down_enemy()
                elif score>= 35 and score <50 and level==4:
                    level-=1
                    level_down_enemy()
                elif score>= 50 and score <65 and level==5:
                    level-=1
                    level_down_enemy()
                else:
                    pass
                pen.clear()
                pen.write("Score:{}   Level:{}".format(score,level),align="center",font=("Helvetica",18,"italic","bold"))
            
    #Check collision#
        if enemy.distance(player)<20:
            x=random.randint(-240,240)
            y=random.randint(230,240)
            enemy.goto(x,y)
            score += 5
            if score >= 20 and score <35 and level==1:
                level+=1
                level_up_enemy()
            elif score>= 35 and score <50 and level==2:
                level+=1
                level_up_enemy()
            elif score >= 50 and score <65 and level==3:
                level+=1
                level_up_enemy()
            elif score >= 65 and score <80 and level==4:
                level+=1
                level_up_enemy()
            elif score >= 80 and score <95 and level==5:
                level+=1
                level_up_enemy()
            elif score >= 95 and score <110 and level==6:
                level+=1
                level_up_enemy()
            elif score >= 110 and score <125 and level==7:
                level+=1
                level_up_enemy()
            elif score >= 125 and score <140 and level==8:
                level="Levels completed! ^-^"
            pen.clear()
            pen.write("Score:{}   Level:{}".format(score,level),align="center",font=("Helvetica",18,"italic","bold"))
      
                                                                                        
