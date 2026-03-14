from Window import Window


class Cell:
    def __init__(self, window: Window):
        self.has_left_wall: bool = True
        self.has_right_wall: bool = True
        self.has_top_wall: bool = True
        self.has_bottomleft_wall: bool = True
        self.__X1 = -1
        self.__X2 = -1
        self.__X3 = -1
        self.__X4 = -1
        self.__win = window
