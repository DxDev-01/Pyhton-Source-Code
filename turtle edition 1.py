from turtle import *
from colorsys import *

# use 1.0 color mode so hsv_to_rgb returns 0..1 floats

bgcolor("black")
pensize(2)
h = 0.3
tracer(0,0)
hideturtle()
up()
goto(0 ,0)
down()
for i in range(150):
	c = hsv_to_rgb(h ,1, 1)
	color(c)
	h += 0.005
	# single set of movements per iteration
	fd(170)
	lt(89)
	circle(100)
	if i % 10 == 0:
		update()


done()
done()