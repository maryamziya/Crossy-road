import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard


screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player = Player()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.up,"Up")

car_manager = CarManager()

game_is_on = True
loop = 0
while game_is_on:
    time.sleep(0.1)
    screen.update()

    #if 6 secs passes a new car should appear
    if loop % 6 == 0:
        car_manager.create_car()

    car_manager.move(scoreboard.level)
    #detect collition w car and tim
    for car in car_manager.all_cars:
        if player.distance(car) <= 20:
            game_is_on = False
            scoreboard.game_over()

    loop += 1

    #check if finished
    if player.ycor() >= 290:
        player.goto(0, -280)
        scoreboard.upd_score()



screen.exitonclick()
