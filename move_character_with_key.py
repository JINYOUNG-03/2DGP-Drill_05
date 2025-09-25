from pico2d import *

WIDTH, HEIGHT = 800, 600
open_canvas(WIDTH, HEIGHT)

ground_img = load_image('TUK_GROUND.png')
player_img = load_image('animation_sheet.png')

running = True
dir = 0

def handle_input():
    global running, dir
    for e in get_events():
        if e.type == SDL_QUIT:
            running = False
        elif e.type == SDL_KEYDOWN:
            if e.key == SDLK_RIGHT:
                dir += 1
            elif e.key == SDLK_LEFT:
                dir -= 1
        elif e.type == SDL_KEYUP:
            if e.key == SDLK_RIGHT:
                dir -= 1
            elif e.key == SDLK_LEFT:
                dir += 1

close_canvas()