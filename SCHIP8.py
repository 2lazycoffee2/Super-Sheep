#coding:utf-8

import pygame as ga
import display as disp
import core as co
import input as controller


ga.init()
ga.display.set_caption("Super-Chip")
ga.display.set_icon(ga.image.load("assets/icon/sheep-256.png"))
ga.mixer.init()

input0 = controller.Input()
rompath = input("entrez une rom : \n")

coreprocess = co.CPU(rompath, input0.keypad)

coreprocess.load_font()
coreprocess.load_rom()

monitor = disp.Display()

beep = ga.mixer.Sound('sound/beep.wav')
beep_channel = ga.mixer.Channel(0)

running = True 

while running :

    events = ga.event.get()
    input0.update(events)
    coreprocess.decode()                                                       
    coreprocess.pipeline()                                                     
    if coreprocess.delay_timer > 0:
        coreprocess.delay_timer -=1
    if coreprocess.delay_sound > 0:
        if not beep_channel.get_busy():
            beep_channel.play(beep)
        coreprocess.delay_sound -= 1
    else:
        beep_channel.stop()
    monitor.Draw_pixel(coreprocess.Win_buffer)
    ga.time.Clock().tick(-1)
    
ga.quit()
    
     
