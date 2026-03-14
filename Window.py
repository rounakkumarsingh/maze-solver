from tkinter import Canvas, Tk

from Geometry import Line


class Window:
    def __init__(self, height: int, width: int, title: str) -> None:
        self.height = height
        self.width = width

        self.root_widget: Tk = Tk()
        self.root_widget.title = title
        self.canvas: Canvas = Canvas()
        self.canvas.pack()

        self.is_running: bool = False
        self.root_widget.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        self.root_widget.update()
        self.root_widget.update_idletasks()

    def wait_for_close(self):
        self.is_running = True
        while self.is_running:
            self.redraw()

    def close(self):
        self.is_running = False

    def draw_line(self, line: Line, fill_color: str):
        line.draw(self.canvas, fill_color)
