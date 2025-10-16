import pgzrun,random
WIDTH,HEIGHT=400,400
TITLE="gradient"


def draw():

    r=255
    g=0
    b=random.randint(0,255)
    w=380
    h=100
    for i in range(15):
        rec=Rect((10,10),(w,h))
        rec.center=200,200
        screen.draw.rect(rec,(r,g,b))
        w-=10
        h+=10
        r-=10
        g+=10



pgzrun.go()