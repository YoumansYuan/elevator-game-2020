# simple pygame setup

# import and intialize the pygame
import pygame
import asyncio
# import pygame, for easier access to key coordinates
from pygame.locals import (
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
    K_ESCAPE,
    KEYDOWN,
    K_r,
    QUIT,
)


people = 0
bushu = 0
list1 = []
listman = [805,620,440,260,85]
win1 = 0

import random
floorList = []
A = 1
B = 5
COUNT = 5

def generateRand(counter):
    tempInt = random.randint(A, B)
    if (counter <= COUNT):
        if (tempInt not in floorList ) :
            floorList.append(tempInt)
            counter += 1
        generateRand(counter)

generateRand(1)
#print(floorList)
#print(floorList[0])

pygame.init()
# set up the game window
screen = pygame.display.set_mode((1200, 900))

# to give your game a nameca
pygame.display.set_caption('大你人们也超级呆')
# to add a background image to the game

font = pygame.font.Font('11.ttf', 33)
font1 = pygame.font.Font('Sansation-Italic.ttf', 29)
text1 = font.render('Go '+ str(floorList[0]) , True, (200, 0, 0))
text2 = font.render('Go '+ str(floorList[1]) , True, (200, 0, 0))
text3 = font.render('Go '+ str(floorList[2]) , True, (200, 0, 0))
text4 = font.render('Go '+ str(floorList[3]) , True, (200, 0, 0))
text5 = font.render('Go '+ str(floorList[4]) , True, (200, 0, 0))
text13 = font1.render('Game guide:', True, (200, 2, 2))
text14 = font1.render('Take passengers to the', True, (200, 2, 2))
text15 = font1.render('floor they want to go', True, (200, 2, 2))
text16 = font1.render('Note:', True, (200, 2, 2))
text17 = font1.render('Few steps if possible,', True, (200, 2, 2))
text18 = font1.render('No more than 2 people in elevator,', True, (200, 2, 2))
text19 = font1.render('click R key to restart', True, (200, 2, 2))
text20 = font1.render('(when nobody is in elevaror)', True, (200, 2, 2))

# add an image to the game window
playerImg = pygame.image.load('elevator.png')
playerX = 400
playerY = 750

XiaorenIMG1 = pygame.image.load('jogging.png')
XiaorenX1 = 30
XiaorenY1 = 805
panduan1 = True
louceng1 = 2

XiaorenIMG2 = pygame.image.load('jogging.png')
XiaorenX2 = 30
XiaorenY2 = 620
panduan2 = True
louceng2 = 5

XiaorenIMG3 = pygame.image.load('jogging.png')
XiaorenX3 = 30
XiaorenY3 = 440
panduan3 = True
louceng3 = 1

XiaorenIMG4 = pygame.image.load('jogging.png')
XiaorenX4 = 30
XiaorenY4 = 260
panduan4 = True
louceng4 = 3

XiaorenIMG5 = pygame.image.load('jogging.png')
XiaorenX5 = 30
XiaorenY5 = 85
panduan5 = True
louceng5 = 4

toumingIMG1 = pygame.image.load('tm.png')
toumingX1 = 230
toumingY1 = 805

toumingIMG2 = pygame.image.load('tm.png')
toumingX2 = 230
toumingY2 = 620

toumingIMG3 = pygame.image.load('tm.png')
toumingX3 = 230
toumingY3 = 440

toumingIMG4 = pygame.image.load('tm.png')
toumingX4 = 230
toumingY4 = 260

toumingIMG5 = pygame.image.load('tm.png')
toumingX5 = 230
toumingY5 = 85

def player(x, y):
    screen.blit(playerImg, (x, y))

def Xiaoren1(x, y):
    screen.blit(XiaorenIMG1, (x, y))

def Xiaoren2(x, y):
    screen.blit(XiaorenIMG2, (x, y))

def Xiaoren3(x, y):
    screen.blit(XiaorenIMG3, (x, y))

def Xiaoren4(x, y):
    screen.blit(XiaorenIMG4, (x, y))

def Xiaoren5(x, y):
    screen.blit(XiaorenIMG5, (x, y))

def touming1(x, y):
    screen.blit(toumingIMG1, (x, y))

def touming2(x, y):
    screen.blit(toumingIMG2, (x, y))

def touming3(x, y):
    screen.blit(toumingIMG3, (x, y))

def touming4(x, y):
    screen.blit(toumingIMG4, (x, y))

def touming5(x, y):
    screen.blit(toumingIMG5, (x, y))

floor1 = ''
floor2 = ''
floor3 = ''
floor4 = ''
floor5 = ''

bgm = pygame.mixer.music.load('VariousArtists.ogg')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.1)

errorsound = pygame.mixer.Sound('windows_error.ogg')
winsound = pygame.mixer.Sound('12697.ogg')

# run until the user asks to quit
running = True

async def main():
    global XiaorenIMG1, XiaorenIMG2, XiaorenIMG3, XiaorenIMG4, XiaorenIMG5, XiaorenX1, XiaorenX2, XiaorenX3, XiaorenX4, XiaorenX5, XiaorenY1, XiaorenY2, XiaorenY3, XiaorenY4, XiaorenY5, b_image, bushu, event, floor, floor1, floor2, floor3, floor4, floor5, louceng1, louceng2, louceng3, louceng4, louceng5, panduan1, panduan2, panduan3, panduan4, panduan5, people, playerImg, playerX, playerY, running, text10, text11, text12, text21, text6, text7, text8, toumingIMG1, toumingIMG2, toumingIMG3, toumingIMG4, toumingIMG5, toumingX1, toumingX2, toumingX3, toumingX4, toumingX5, toumingY1, toumingY2, toumingY3, toumingY4, toumingY5, win1
    while running:
        b_image = pygame.image.load('background.png')
        screen.blit(b_image, (0, 0))
        # did the user close the window
        for event in pygame.event.get():
            # did the user hit a key?
            if event.type == KEYDOWN:
                # was it the escape key? if so, stoop the loop
                if event.key == K_ESCAPE:
                    running = False
                elif event.key == K_UP:
                    if playerY < 180:
                        break
                    playerY -= 180
                    bushu += 1
                elif event.key == K_DOWN:
                    if playerY > 592:
                        break
                    playerY += 180
                    bushu += 1
                elif event.key == K_RIGHT:
                    if len(list1) > 1:
                        break
                    if str(1) == floor:
                        if panduan1 == False:
                            break
                        XiaorenIMG1 = pygame.image.load('tm.png')
                        XiaorenX1 = 30
                        XiaorenY1 = 805
                        #floor1 = str(floorList[0])+' floor'
                        panduan1 = False
                        people += 1
                        bushu += 1
                        list1.append(int(floorList[0]))
                    elif str(2) == floor:
                        if panduan2 == False:
                            break
                        XiaorenIMG2 = pygame.image.load('tm.png')
                        XiaorenX2 = 30
                        XiaorenY2 = 620
                        #floor2 = str(floorList[1])+' floor'
                        panduan2 = False
                        people += 1
                        bushu += 1
                        list1.append(int(floorList[1]))
                    elif str(3) == floor:
                        if panduan3 == False:
                            break
                        XiaorenIMG3 = pygame.image.load('tm.png')
                        XiaorenX3 = 30
                        XiaorenY3 = 440
                        #floor3 = str(floorList[2])+' floor'
                        panduan3 = False
                        people += 1
                        bushu += 1
                        list1.append(int(floorList[2]))
                    elif str(4) == floor:
                        if panduan4 == False:
                            break
                        XiaorenIMG4 = pygame.image.load('tm.png')
                        XiaorenX4 = 30
                        XiaorenY4 = 260
                        #floor4 = str(floorList[3])+' floor'
                        panduan4 = False
                        people += 1
                        bushu += 1
                        list1.append(int(floorList[3]))
                    elif str(5) == floor:
                        if panduan5 == False:
                            break
                        XiaorenIMG5 = pygame.image.load('tm.png')
                        XiaorenX5 = 30
                        XiaorenY5 = 85
                        #floor5 = str(floorList[4])+' floor'
                        panduan5 = False
                        people += 1
                        bushu += 1
                        list1.append(int(floorList[4]))
                elif event.key == K_LEFT:
                    if str(1) == floor:
                        if 1 not in list1:
                            errorsound.play()
                            break
                        toumingIMG1 = pygame.image.load('man.png')
                        toumingX1 = 230
                        toumingY1 = 805
                        #floor3 = ''
                        people -= 1
                        bushu += 1
                        list1.remove(1)
                        win1 += 1
                        if win1 == 5:
                            winsound.play()
                            #Tk().wm_withdraw()  # to hide the main window
                            #messagebox.showinfo('You win!', 'The step you have taken is ' + str(
                                #bushu) + '!Press button R to refresh the game and see if it is possible to be reduced')
                    if str(2) == floor:
                        if 2 not in list1:
                            errorsound.play()
                            break
                        toumingIMG2 = pygame.image.load('man.png')
                        toumingX2 = 230
                        toumingY2 = 620
                        #floor5 = ''
                        people -= 1
                        bushu += 1
                        list1.remove(2)
                        win1 += 1
                        if win1 == 5:
                            winsound.play()
                            #Tk().wm_withdraw()  # to hide the main window
                            #messagebox.showinfo('You win!', 'The step you have taken is ' + str(
                                #bushu) + '!Press button R to refresh the game and see if it is possible to be reduced')
                    if str(3) == floor:
                        if 3 not in list1:
                            errorsound.play()
                            break
                        toumingIMG3 = pygame.image.load('man.png')
                        toumingX3 = 230
                        toumingY3 = 440
                        #floor2 = ''
                        people -= 1
                        bushu += 1
                        list1.remove(3)
                        win1 += 1
                        if win1 == 5:
                            winsound.play()
                            #Tk().wm_withdraw()  # to hide the main window
                            #messagebox.showinfo('You win!', 'The step you have taken is ' + str(
                                #bushu) + '!Press button R to refresh the game and see if it is possible to be reduced')
                    if str(4) == floor:
                        if 4 not in list1:
                            errorsound.play()
                            break
                        toumingIMG4 = pygame.image.load('man.png')
                        toumingX4 = 230
                        toumingY4 = 260
                        #floor1 = ''
                        people -= 1
                        bushu += 1
                        list1.remove(4)
                        win1 += 1
                        if win1 == 5:
                            winsound.play()
                            #Tk().wm_withdraw()  # to hide the main window
                            #messagebox.showinfo('You win!', 'The step you have taken is '+str(bushu)+'!Press button R to refresh the game and see if it is possible to be reduced' )
                    if str(5) == floor:
                        if 5 not in list1:
                            errorsound.play()
                            break
                        toumingIMG5 = pygame.image.load('man.png')
                        toumingX5 = 230
                        toumingY5 = 85
                        #floor4 = ''
                        people -= 1
                        bushu += 1
                        list1.remove(5)
                        win1 += 1
                        if win1 == 5:
                            winsound.play()
                            #Tk().wm_withdraw()  # to hide the main window
                            #messagebox.showinfo('You win!', 'The step you have taken is ' + str(
                                #bushu) + '!Press button R to refresh the game and see if it is possible to be reduced')
                elif event.key == K_r:
                    if people == 0:
                        bushu = 0
                        win1 = 0
                        playerImg = pygame.image.load('elevator.png')
                        playerX = 400
                        playerY = 750

                        XiaorenIMG1 = pygame.image.load('jogging.png')
                        XiaorenX1 = 30
                        XiaorenY1 = 805
                        panduan1 = True
                        louceng1 = 2

                        XiaorenIMG2 = pygame.image.load('jogging.png')
                        XiaorenX2 = 30
                        XiaorenY2 = 620
                        panduan2 = True
                        louceng2 = 5

                        XiaorenIMG3 = pygame.image.load('jogging.png')
                        XiaorenX3 = 30
                        XiaorenY3 = 440
                        panduan3 = True
                        louceng3 = 1

                        XiaorenIMG4 = pygame.image.load('jogging.png')
                        XiaorenX4 = 30
                        XiaorenY4 = 260
                        panduan4 = True
                        louceng4 = 3

                        XiaorenIMG5 = pygame.image.load('jogging.png')
                        XiaorenX5 = 30
                        XiaorenY5 = 85
                        panduan5 = True
                        louceng5 = 4

                        toumingIMG1 = pygame.image.load('tm.png')
                        toumingX1 = 230
                        toumingY1 = 805

                        toumingIMG2 = pygame.image.load('tm.png')
                        toumingX2 = 230
                        toumingY2 = 620

                        toumingIMG3 = pygame.image.load('tm.png')
                        toumingX3 = 230
                        toumingY3 = 440

                        toumingIMG4 = pygame.image.load('tm.png')
                        toumingX4 = 230
                        toumingY4 = 260

                        toumingIMG5 = pygame.image.load('tm.png')
                        toumingX5 = 230
                        toumingY5 = 85

                        floor1 = ''
                        floor2 = ''
                        floor3 = ''
                        floor4 = ''
                        floor5 = ''

            elif event.type == pygame.QUIT:
                running = False
            # elif event.typr==K_r:


        floor = str(int(6 - playerY / 180))
        text6 = font.render('People in elevator: ' + str(int(people)), True, (200, 0, 0))
        text7 = font.render('The floor shold go: ', True, (200, 0, 0))
        text21 = font.render( str(list1[0:4]) + ' floors', True, (200, 0, 0))
        # text9 = font.render(str(floor1) + ' ' + str(floor2) + ' ' + str(floor3) + ' ' + str(floor4) + ' ' + str(floor5),True, (200, 0, 0))
        text8 = font.render('The elevator in floor: ' + floor, True, (100, 29, 59))
        text10 = font.render(str(bushu) + ' steps taken', True, (100, 29, 59))
        text11 = font.render('There are ' + str(len(list1)) + ' people in the ', True, (100, 29, 59))
        text12 = font.render('elevator,and maximum is 2', True, (100, 29, 59))
        # text13 = font.render('Here are the floors the elevator should go to:'+str(list1[0:4]), True, (100, 29, 59))

        screen.blit(text1, (100, 800))
        screen.blit(text2, (100, 620))
        screen.blit(text3, (100, 440))
        screen.blit(text4, (100, 260))
        screen.blit(text5, (100, 80))
        #    screen.blit(text6, (760, 80))
        screen.blit(text7, (760, 450))
        screen.blit(text21, (760, 490))
        screen.blit(text8, (760, 580))
        # screen.blit(text9, (760, 490))
        screen.blit(text10, (760, 820))
        screen.blit(text11, (760, 680))
        screen.blit(text12, (760, 720))
        screen.blit(text13, (755, 20))
        screen.blit(text14, (755, 60))
        screen.blit(text15, (755, 100))
        screen.blit(text16, (755, 180))
        screen.blit(text17, (755, 220))
        screen.blit(text18, (755, 260))
        screen.blit(text19, (760, 300))
        screen.blit(text20, (760, 340))

        # call the function
        player(playerX, playerY)
        touming1(toumingX1, toumingY1)
        touming2(toumingX2, toumingY2)
        touming3(toumingX3, toumingY3)
        touming4(toumingX4, toumingY4)
        touming5(toumingX5, toumingY5)
        Xiaoren1(XiaorenX1, XiaorenY1)
        Xiaoren2(XiaorenX2, XiaorenY2)
        Xiaoren3(XiaorenX3, XiaorenY3)
        Xiaoren4(XiaorenX4, XiaorenY4)
        Xiaoren5(XiaorenX5, XiaorenY5)
        pygame.display.update()
        await asyncio.sleep(0)


asyncio.run(main())
