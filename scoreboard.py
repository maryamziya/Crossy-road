from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.font = ("Courier", 24, "bold")
        self.setpos(-280,220)
        self.hideturtle()
        self.level = 0
        self.write(arg=f"Level {self.level + 1}" , font=self.font)

    def upd_score(self):
        self.clear()
        self.level += 1
        self.write(f"Level {self.level + 1}", font=self.font)

    def game_over(self):
        self.goto(-20,0)
        self.write(arg="GAME OVER",align="center",font=("Courier", 16, "bold"))




