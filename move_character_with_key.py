from pico2d import *

WIDTH, HEIGHT = 800, 600
open_canvas(WIDTH, HEIGHT)

ground_img = load_image('TUK_GROUND.png')
player_img = load_image('animation_sheet.png')

running = True
x,y= WIDTH//2, HEIGHT//2
dir = 0
frame =0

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
while running:
    clear_canvas()
    ground_img.draw(WIDTH // 2, HEIGHT // 2)
    player_img.clip_draw(frame * 100, 100, 100, 100, x, y)
    update_canvas()

    handle_input()
    frame = (frame + 1) % 8
    x = max(35, min(WIDTH - 35, x + dir * 5))
    delay(0.01)

close_canvas()