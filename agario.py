import pygame
from random import randint
from threading import Thread
from pygame import*
from menu import ConnectWindow
from socket import socket, AF_INET, SOCK_STREAM
from math import hypot

window = ConnectWindow()
window._set_appearance_mode("dark")
window.mainloop()


name= window.name
host =window.host
port =window.port

sock = socket(AF_INET,SOCK_STREAM)
sock.connect((host,port))

my_data = list(map(int,sock.recv(64).decode().strip().split(',')))
my_id = my_data[0]
my_player = my_data[1:]
sock.setblocking(False)


init()
window_size = 1000,600
window = display.set_mode(window_size)
clock = time.Clock()
display.set_caption('okno')

my_player =[400,400,20, 5]
lose=False
running = True

def receive_data():
    global my_data
    while running:
        try:
            data = sock.recv(4096).decode().strip()
            if data == "LOSE":
                lose = True
            elif data:
                parts = data.strip('|').split('|')

                all_players = [list(map(int, p.split(',')[:4])) + [p.split(',')[4]] for p in parts if
                                len(p.split(',')) == 5]

                print(all_players)
        except:
                pass


Thread(target=receive_data,daemon=True).start()




class Food:
   def __init__(self,x,y,radius,color):
       self.x = x
       self.y = y
       self.radius = radius
       self.color = color
   def draw(self):
       draw.circle(window,self.color,(self.x,self.y),self.radius)






   def check_collision(self,player_x,player_y,player_radius):
       dx = player_x - self.x
       dy = player_y - self.y
       distance = hypot(dx,dy)
       return distance < (self.radius+player_radius)




son_epstein = [Food(randint(-2000,2000),randint(-2000,2000),10,(
   randint(0,255),
   randint(0,255),
   randint(0,255)))
              for _ in range(1000)
              ]


running = True
while running:
   for e in event.get():
       if e.type == QUIT:
           running=False


   window.fill((0, 0, 0))
   scale = max(0.3, min(50 / my_player[2], 1.5))
   draw.circle(window, (0, 255, 0),(500,300), my_player[2]*scale)


   to_remove = []
   for p in son_epstein:
       if p.check_collision(my_player[0],my_player[1],my_player[2]):
           to_remove.append(p)
           my_player[2] += 1
       else:
           dx=int((p.x - my_player[0])*scale+500)
           dy=int((p.y - my_player[1])*scale+300)
           draw.circle(window, p.color, (dx, dy), int(p.radius))


   for p in to_remove:
       son_epstein.remove(p)


   keys = key.get_pressed()
   if keys[K_w]:
       my_player[1] -= my_player[3]
   if keys[K_s]:
       my_player[1] += my_player[3]
   if keys[K_d]:
       my_player[0] += my_player[3]
   if keys[K_a]:
       my_player[0] -= my_player[3]

   if my_player[0] > 2000:
       my_player[0] = 2000
   if my_player[0] < -2000:
       my_player[0] = -2000
   if my_player[1] > 2000:
       my_player[1] = 2000
   if my_player[1] < -2000:
       my_player[1] = -2000

   display.update()
   clock.tick(60)
quit()