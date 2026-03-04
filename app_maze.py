import pygame
import numpy
import heapq
from sys import exit

SCREEN_WIDTH=800
SCREEN_HIGHT=460
CELL_SIZE=25


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font('font/Pixeltype.ttf',50)
        self.running = True
        self.Cell = CELL_SIZE
        self.Path_color = 'cornsilk'
        self.Wall_color = 'cornsilk4'
        self.Start_color = 'maroon2'
        self.End_color = "seagreen"
        self.Winner = "orange1"

        self.input_mode="S"
        self.Visted_color = 'cyan3'
        self.TBV_color = 'darkblue'
        

        self.Start = (-1,-1)
        self.End = (-1,-1)
        self.Default_maze()

        self.clock.tick(60)

        pygame.display.set_caption("Astarinator")

    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.MOUSEBUTTONUP:
                for rect in self.rects:
                    if rect['rect'].collidepoint(event.pos) and self.input_mode == "S" and self.maze[rect['x']][rect['y']] == 1 :
                        self.maze[rect['x']][rect['y']] = -1
                        if self.Start != (-1,-1):
                            self.maze[self.Start[0]][self.Start[1]] = 1
                        self.Start = (rect['x'],rect['y'])
                    if rect['rect'].collidepoint(event.pos) and self.input_mode == "E" and self.maze[rect['x']][rect['y']] == 1 :
                        self.maze[rect['x']][rect['y']] = 10
                        if self.End != (-1,-1):
                            self.maze[self.End[0]][self.End[1]] = 1
                        self.End = (rect['x'],rect['y'])    
            
            
            if event.type == pygame.MOUSEBUTTONUP:
                if self.but_Rect.collidepoint(event.pos) and self.input_mode == "S" :
                    self.input_mode = "E"
                elif self.but_Rect.collidepoint(event.pos) and self.input_mode == "E":
                    self.input_mode = "S"
                elif self.A_rect.collidepoint(event.pos):
                    self.A_star(self.Start , self.End)


    def Intro_screen(self):
        pass

    def Custom_maze(self):
        pass

    def Default_maze(self):
        self.maze = [
            [1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1],
            [1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1],
            [1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
            [1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1],
            [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1],
            [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1],
            [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
            [1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
            [1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
            [1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
            [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1],
            [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
        ]

    def update(self):
        pygame.display.update()

    def render(self):
        self.screen.fill('azure3')
        self.rects = []
        Yoffset=15
        Xpos = 0

        if self.input_mode == "S":
            # the thing you put is the start point
            but_text=self.font.render("Start" , False , "BLACK")
            Start_End_rect = but_text.get_rect(topleft=(self.Cell*2 , self.Cell*2))
            self.but_Rect = pygame.Rect(Start_End_rect.x-5 , Start_End_rect.y - 5 , Start_End_rect.width+5 , Start_End_rect.height+5)
            pygame.draw.rect(self.screen , self.Start_color , self.but_Rect)
            self.screen.blit(but_text, Start_End_rect)
            
        elif self.input_mode == "E":
            # the thing you put is the end point
            but_text=self.font.render("End" , False , "lightcyan")
            Start_End_rect = but_text.get_rect(topleft=(self.Cell*2.4 , self.Cell*2))
            pygame.draw.rect(self.screen , self.End_color , self.but_Rect)
            self.screen.blit(but_text, Start_End_rect)

        A_text=self.font.render("A_star" , False , "BLACK")
        A_rect = A_text.get_rect(topleft=(self.Cell*1.6 , self.Cell*12))
        self.A_rect = pygame.Rect(A_rect.x-5 , A_rect.y - 5 , A_rect.width+5 , A_rect.height+5)
        pygame.draw.rect(self.screen , self.Visted_color , self.A_rect)
        self.screen.blit(A_text, A_rect)
       


        for x in self.maze:
            Ypos =0
            Xoffset=200
            for y in x:
                Myrect = pygame.Rect(Xoffset , Yoffset, self.Cell, self.Cell)
                self.rects.append({"rect":Myrect, "x" :Xpos , "y":Ypos})
                
                if y == 1:
                    pygame.draw.rect(self.screen , color=self.Path_color , rect=Myrect )
                elif  y == 0:
                    pygame.draw.rect(self.screen , color=self.Wall_color , rect=Myrect )
                elif  y == 2:
                    #To be visited
                    pygame.draw.rect(self.screen , color=self.TBV_color , rect=Myrect )
                elif  y == 3:
                    #visited
                    pygame.draw.rect(self.screen , color=self.Visted_color , rect=Myrect )
                elif  y == -1:
                    #start
                    pygame.draw.rect(self.screen , color=self.Start_color , rect=Myrect )
                elif  y == 10:
                    #start
                    pygame.draw.rect(self.screen , color=self.End_color , rect=Myrect )
                elif  y == 67:
                    #start
                    pygame.draw.rect(self.screen , color=self.Winner , rect=Myrect )
                Ypos+=1
                Xoffset += 27
            Yoffset+=27
            Xpos+=1
    

    
    class node:
        def __init__(self , x , y,currStep=0,  parent= None):
            self.x = x
            self.y = y
            self.currStep =currStep
            self.parent = parent
        
        def Manhatan_dis(self ,End):
            X_Diff= abs(self.x - End[0])
            Y_diff= abs(self.y - End[1])
            return X_Diff + Y_diff
        
        def __eq__(self, other):
            if isinstance(other , Game.node):
                return (self.x == other.x and self.y == other.y)
        
        def __lt__(self, other):
            if isinstance(other , Game.node):
                return self.Manhatan_dis(Game.current_end)+self.currStep < other.Manhatan_dis(Game.current_end)+other.currStep

    def color_To_visit(self,node):
        if self.maze[node.x][node.y] == -1 or self.maze[node.x][node.y] == 10:
            return
        self.maze[node.x][node.y]=2
        Xoffset=200 + 27 *(node.y)
        Yoffset=15 + 27 *(node.x)
        Myrect = pygame.Rect(Xoffset, Yoffset, self.Cell, self.Cell)
        pygame.draw.rect(self.screen , color=self.TBV_color , rect=Myrect )
        pygame.time.delay(80) 
        self.update()

    def color_visited(self,node):
        if self.maze[node.x][node.y] == -1 or self.maze[node.x][node.y] == 10:
            return
        self.maze[node.x][node.y]=3
        Xoffset=200 + 27 *(node.y)
        Yoffset=15 + 27 *(node.x)
        Myrect = pygame.Rect(Xoffset, Yoffset, self.Cell, self.Cell)
        pygame.draw.rect(self.screen , color=self.Visted_color , rect=Myrect )
        pygame.time.delay(80) 
        self.update()

    def color_winner(self,node):
        if self.maze[node.x][node.y] == -1 or self.maze[node.x][node.y] == 10:
            return
        self.maze[node.x][node.y]=67
        Xoffset=200 + 27 *(node.y)
        Yoffset=15 + 27 *(node.x)
        Myrect = pygame.Rect(Xoffset, Yoffset, self.Cell, self.Cell)
        pygame.draw.rect(self.screen , color=self.Winner , rect = Myrect )
        pygame.time.delay(80) 
        self.update()

    def point_checker(self, x , y , Best_node , pq , W , visited):
            if x<16 and x>=0 and y<16 and y>=0:
                if  self.maze[x][y] != 0 :
                    New_node = Game.node(x,y,Best_node.currStep+W,Best_node)
                    if (New_node.x ,New_node.y ) not in visited:
                        self.color_To_visit(New_node)
                    heapq.heappush(pq , New_node)


    def A_star(self , Start , End , RightW = 1 , LeftW = 1 ,DownW = 1 , UpW = 1):
        
        if Start == (-1,-1) or End == (-1,-1):
            return
        pq = []
        Start_node = Game.node(Start[0] , Start[1])
        heapq.heappush(pq , Start_node)#something isnt right here
        found = False
        Game.current_end = End
        self.visited = set()

        while pq:
            Best_node = heapq.heappop(pq)
            print(Best_node)

            if self.visited:
                if (Best_node.x ,Best_node.y) in self.visited:
                    continue

        
            self.color_visited(Best_node)
            
            self.visited.add((Best_node.x ,Best_node.y))


            if Best_node.x==End[0] and Best_node.y==End[1]:
                found = True
                CurrNode = Best_node.parent
                while CurrNode != None:
                    self.color_winner(CurrNode)
                    CurrNode = CurrNode.parent
                break   

            self.point_checker(Best_node.x+1 , Best_node.y , Best_node , pq, RightW ,self.visited)
            self.point_checker(Best_node.x-1 , Best_node.y , Best_node , pq, LeftW , self.visited)
            self.point_checker(Best_node.x , Best_node.y+1 , Best_node , pq, DownW , self.visited)
            self.point_checker(Best_node.x , Best_node.y-1 , Best_node , pq, UpW, self.visited)

        if not found:
            print("cant go there")


    def main(self):
        print('starting')
        while self.running:
            self.events()
            self.render()
            self.update()
        pygame.quit()


game = Game()
game.main()
