import time
import os
import keyboard
import random

class Area():
    def __init__(self, height, width):
        self.height = height
        self.width = width

    def printArea(self, snake, apple):
        for y in range(self.height):
            for x in range(self.width):
                if x == 0: print("-", end = "")
                elif x == self.width - 1: print("-", end = "")
                elif y == 0: print("-", end = "")
                elif y == self.height - 1: print("-", end = "")
                elif (y, x) in snake.snakePieces: print("*", end="")
                elif y == apple.position[1] and x == apple.position[0]: print("@", end = "")
                else: print(" ",end = "")
            print()

class Snake():
    def __init__(self, length = 1):
        self.length = length
        self.direction = 1
        self.snakePieces = [(12,25)]
        self.lastSnakePiece = [()]
    
    def appleSearch(self, apple):
        headY = self.snakePieces[0][0]
        headX = self.snakePieces[0][1]

        return apple.position[1] == headY and apple.position[0] == headX

    def relocateHead(self, area, apple, direction = None):

        self.lastSnakePiece = self.snakePieces[-1]

        y = self.snakePieces[0][0]
        x = self.snakePieces[0][1]
        
        if direction == None:
            direction = self.direction
           
        if direction == 0:
            if self.direction == 2:y += 1
            else:
                y -= 1
                self.direction = direction
        elif direction == 1:
            if self.direction == 3:x -= 1
            else:
                x += 1
                self.direction = direction
        elif direction == 2:
            if self.direction == 0:y -= 1
            else:
                y += 1
                self.direction = direction
        elif direction == 3:
            if self.direction == 1:x += 1
            else:
                x -= 1
                self.direction = direction

        if y < 1 or y > area.height - 2 or x < 1 or x > area.width - 2:
            print("Game Over")
            time.sleep(2)
            exit()
        elif (y,x) in self.snakePieces:
            print("Game Over")
            time.sleep(2)
            exit()

        firstSnake = (y,x)
        if self.appleSearch(apple):
            self.snakePieces.insert(0,firstSnake)
            apple.spawnApple(area)
        else:
            self.snakePieces.insert(0,firstSnake)
            self.snakePieces.pop()
        

    def move(self, control_keys, area, apple):
        if keyboard.is_pressed(control_keys[0]): self.relocateHead(area, apple, 0)
        elif keyboard.is_pressed(control_keys[1]): self.relocateHead(area, apple, 1)
        elif keyboard.is_pressed(control_keys[2]): self.relocateHead(area, apple, 2)
        elif keyboard.is_pressed(control_keys[3]): self.relocateHead(area, apple, 3)
        else: self.relocateHead(area, apple)
        


class Apple():
    def __init__(self):
        self.position = []

    def spawnApple(self,area):
        x = random.randint(1,area.width - 2)
        y = random.randint(1,area.height - 2)
        self.position = [x, y]




apple = Apple()
snake = Snake(1)
area = Area(25,50)
apple.spawnApple(area)
while True:
    
    area.printArea(snake,apple)
    snake.move(['w','d','s','a'], area, apple)
    time.sleep(0.1)
    os.system('cls')