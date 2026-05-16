from tkinter import *
import math

class KochSnowflake:
    def __init__(self):
        window = Tk()
        window.title("Koch Snowflake")

        self.width = 400
        self.height = 400

        self.canvas = Canvas(window, width=self.width, height=self.height)
        self.canvas.pack()

        frame1 = Frame(window)
        frame1.pack()

        Label(frame1, text="Enter an order: ").pack(side=LEFT)
        self.order = StringVar()
        Entry(frame1, textvariable=self.order, justify=RIGHT).pack(side=LEFT)

        Button(frame1, text="Display Koch Snowflake",
               command=self.display).pack(side=LEFT)

        window.mainloop()

    def display(self):
        self.canvas.delete("line")

        p1 = [80, 280]
        p2 = [320, 280]
        p3 = [200, 70]

        order = int(self.order.get())

        self.displayKoch(order, p1, p2)
        self.displayKoch(order, p2, p3)
        self.displayKoch(order, p3, p1)

    def displayKoch(self, order, p1, p2):
        if order == 0:
            self.drawLine(p1, p2)
        else:
            # Divide line into 3 parts
            x1, y1 = p1
            x5, y5 = p2

            dx = (x5 - x1) / 3
            dy = (y5 - y1) / 3

            pA = [x1 + dx, y1 + dy]
            pB = [x1 + 2 * dx, y1 + 2 * dy]

            # Find peak point of outward triangle
            angle = math.radians(60)

            xC = pA[0] + math.cos(angle) * dx - math.sin(angle) * dy
            yC = pA[1] + math.sin(angle) * dx + math.cos(angle) * dy

            pC = [xC, yC]

            # Recursive calls
            self.displayKoch(order - 1, p1, pA)
            self.displayKoch(order - 1, pA, pC)
            self.displayKoch(order - 1, pC, pB)
            self.displayKoch(order - 1, pB, p2)

    def drawLine(self, p1, p2):
        self.canvas.create_line(
            p1[0], p1[1], p2[0], p2[1], tags="line"
        )

KochSnowflake()