import random


class Spike:
    def __init__(self,heighta,SpeedX,PosX,width,heightb):
        self.PosY = heighta
        self.heighta =heighta
        self.SpeedX = SpeedX
        self.PosX = PosX
        self.Ticks = random.randint(0,12)*100
        self.width = width
        self.heightb = heightb
        self.point = 0
        #print("Done")

    def Move(self):
        if self.Ticks <= 0:
            self.PosX -= self.SpeedX
            #print(self.PosX)
            if self.PosX + 30 <= 0:
                self.Restart()
            else:
                self.point = 0
        else:
            self.Ticks -= 1
            self.point = 0
            #print(self.Ticks)

    def Get_Pos(self) -> tuple[int,int]:
        return self.PosX,self.PosY

    def Restart(self):
        self.Ticks = random.randint(0,4)*100
        self.PosX = self.width
        self.PosY = random.choice([self.heighta,self.heightb])
        self.point = 1
        #print("Restart")
        #print(f"Ticks: {self.Ticks}")
