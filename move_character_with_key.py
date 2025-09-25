from pico2d import *
#완료 ~~
WIDTH, HEIGHT = 800, 600
open_canvas(WIDTH, HEIGHT)

ground_img = load_image('TUK_GROUND.png')
player_img = load_image('animation_sheet.png')

running = True
x,y= WIDTH//2, HEIGHT//2
dx,dy=0,0
frame =0
face_left=False

def handle_input():
    global running,dx,dy,face_left
    for e in get_events():
        if e.type == SDL_QUIT:
            running = False
        elif e.type == SDL_KEYDOWN:
            if e.key == SDLK_RIGHT:
                face_left=False
                dx += 1
            elif e.key == SDLK_LEFT:
                dx-=1
                face_left=True
            elif e.key ==SDLK_UP:
                dy+=1
            elif e.key ==SDLK_DOWN:
                dy-=1
        elif e.type == SDL_KEYUP:
            if e.key == SDLK_RIGHT:
                dx-=1
            elif e.key == SDLK_LEFT:
                dx+= 1
            elif e.key==SDLK_UP:
                dy-=1
            elif e.key==SDLK_DOWN:
                dy+=1
while running:
    clear_canvas()
    ground_img.draw(WIDTH // 2, HEIGHT // 2)
    update_canvas()
    if dx==0 and dy==0:
        row=300 if not face_left else 200
    elif face_left:
        row=0
    else:
        row=100
    player_img.clip_draw(frame*100,row,100,100,x,y)
    update_canvas()

    handle_input()
    frame = (frame + 1) % 8
    x = max(35, min(WIDTH - 35, x + dx* 5))
    y= max(40,min(HEIGHT-40,y+dy*5))
    delay(0.01)

close_canvas()