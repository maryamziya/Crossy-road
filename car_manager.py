import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green4", "blue", "purple"]
STARTING_MOVE_DISTANCE = 10
MOVE_INCREMENT = 5


class CarManager:
    def __init__(self):
        self.all_cars = []

    def create_car(self):
        new_car = Turtle()
        new_car.shape("square")
        new_car.shapesize(stretch_wid=1, stretch_len=2)
        new_car.color(random.choice(COLORS))
        new_car.penup()
        new_car.setpos(300, random.randint(-250, 250))
        new_car.setheading(180)
        self.all_cars.append(new_car)

    def move(self,level):
        for car in self.all_cars:
            car.forward(STARTING_MOVE_DISTANCE + level * MOVE_INCREMENT)






