from Window import Window
from Geometry import Point, Line

if __name__ == "__main__":
    win = Window(800, 600, "randomtitle")
    win.draw_line(Line(Point(100, 100), Point(200, 200)), "red")
    win.draw_line(Line(Point(200, 100), Point(100, 200)), "blue")
    win.draw_line(Line(Point(400, 300), Point(600, 300)), "green")
    win.draw_line(Line(Point(500, 200), Point(500, 400)), "black")
    win.wait_for_close()
