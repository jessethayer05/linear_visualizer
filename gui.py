from tkinter import * 
import linear_algebra as linear



class Gui:
    def __init__(self, window):
        self.window = window

        # Sets the label at the top of the screen to notify users of events and invalid inputs
        self.eventLabel = Label(self.window, text="Enter vector & matrix", font=('Arial', 15))
        self.eventLabel.pack()

        # Sets up the coordinate plane and vectors
        self.plane = Canvas(self.window, height="400", width="400", bg="white")
        self.plane.create_line(0,200,400,200, width=2)
        self.plane.create_line(200,0,200,400, width=2)
        for i in range(-4,5):
            self.plane.create_line(self.coordinateConverter(i, "x"), self.coordinateConverter(-0.25, "x"), self.coordinateConverter(i, "x"), self.coordinateConverter(.25, "x"), width=2)
        for i in range(-4,5):
            self.plane.create_line(self.coordinateConverter(-0.25, "x"), self.coordinateConverter(i, "y"), self.coordinateConverter(.25, "x"), self.coordinateConverter(i, "y"), width=2)
        self.transformedVectorLine = self.plane.create_line(200, 200, 0, 200, width=3, fill="blue")
        self.transformedVector = linear.Vector(-4, 0)
        self.normalVectorLine = self.plane.create_line(200, 200, 400, 200, width=5, fill="red")
        self.normalVector = linear.Vector(4, 0)
        self.plane.pack()

        # Sets up the remainder of the bottom of the screen for the input
        self.bottomFrame = Frame(self.window)
        self.bottomFrame.pack(fill="both", expand=True)
        self.vectorEntry = Frame(self.bottomFrame)

        # Sets up the bottom frame to have 3 columns to make the GUI making easier
        self.bottomFrame.grid_columnconfigure(0, weight=1)
        self.bottomFrame.grid_columnconfigure(1, weight=1)
        self.bottomFrame.grid_columnconfigure(2, weight=1)
        self.bottomFrame.grid_rowconfigure(0, weight=1)

        # Buttons
        self.buttonFrame = Frame(self.bottomFrame, bd=3, relief="ridge", bg="lightgray")
        self.buttonFrame.grid(row=0, column=2, sticky="news")
        self.buttonFrame.grid_columnconfigure(0, weight=1)
        self.buttonFrame.grid_columnconfigure(1, weight=1)
        self.buttonFrame.grid_rowconfigure(0, weight=1)
        self.buttonFrame.grid_rowconfigure(1, weight=1)

        self.scaleUp = Button(self.buttonFrame, text="2x", command=lambda: self.updateGraph("scaleUp"))
        self.scaleDown = Button(self.buttonFrame, text="1/2", command=lambda: self.updateGraph("scaleDown"))
        self.rotate = Button(self.buttonFrame, text="90deg", command=lambda: self.updateGraph("rotation"))
        self.calculate = Button(self.buttonFrame, text="=", command=lambda: self.updateGraph("matrix"))
        self.scaleUp.grid(row=0, column=0)
        self.scaleDown.grid(row=0, column=1)
        self.rotate.grid(row=1, column=0)
        self.calculate.grid(row=1,column=1)
        
        # 2nd window input (matrix entry)
        self.matrixEntryFrame = Frame(self.bottomFrame, bd=3, relief="ridge", bg="lightgray")
        self.matrixEntryFrame.grid(row=0, column=1, sticky="news")
        self.matrixEntryFrame.grid_columnconfigure(0, weight=1)
        self.matrixEntryFrame.grid_columnconfigure(1, weight=1)
        self.matrixEntryFrame.grid_rowconfigure(0, weight=1)
        self.matrixEntryFrame.grid_rowconfigure(1, weight=1)

        self.matrixA = Entry(self.matrixEntryFrame, width=3)
        self.matrixA.grid(row=0, column=0)
        self.matrixALabel = Label(self.matrixEntryFrame, text="a:")
        self.matrixALabel.grid(row=0, column=0, sticky="w")

        self.matrixB = Entry(self.matrixEntryFrame, width=3)
        self.matrixB.grid(row=0, column=1)
        self.matrixBLabel = Label(self.matrixEntryFrame, text="b:")
        self.matrixBLabel.grid(row=0, column=1, sticky="w")

        self.matrixC = Entry(self.matrixEntryFrame, width=3)
        self.matrixC.grid(row=1, column=0)
        self.matrixCLabel = Label(self.matrixEntryFrame, text="c:")
        self.matrixCLabel.grid(row=1, column=0, sticky="w")

        self.matrixD = Entry(self.matrixEntryFrame, width=3)
        self.matrixD.grid(row=1, column=1)
        self.matrixDLabel = Label(self.matrixEntryFrame, text="d:")
        self.matrixDLabel.grid(row=1, column=1, sticky="w")

        # 1st window input (vector entry)
        self.vectorEntryFrame = Frame(self.bottomFrame, bd=3, relief="ridge", bg="lightgray")
        self.vectorEntryFrame.grid(row=0, column=0, sticky="news")
        self.vectorEntryFrame.grid_columnconfigure(0, weight=1)
        self.vectorEntryFrame.grid_rowconfigure(0, weight=1)
        self.vectorEntryFrame.grid_rowconfigure(1, weight=1)

        self.vectorXEntry = Entry(self.vectorEntryFrame, width=3)
        self.vectorXEntry.grid(row=0, column=0)
        self.vextorXLabel = Label(self.vectorEntryFrame, text="X:")
        self.vextorXLabel.grid(row=0, column=0, sticky="w")

        self.vectorYEntry = Entry(self.vectorEntryFrame, width=3)
        self.vectorYEntry.grid(row=1, column=0)
        self.vectorYLabel = Label(self.vectorEntryFrame, text="Y:")
        self.vectorYLabel.grid(row=1, column=0, sticky="w")
    
    def coordinateConverter(self, value: int | float, axis: str) -> int | float:
        # tkinter deals with coordinates with the origin at the top left
        # this makes it hard to deal with when dealing with cartesian coordinates
        # this function maps values from [-4, 4] to [0, 400] for tkinter (1 unit in cartesian = 50 pixels in tkinter)
        if axis == "x":
            return value * 50 + 200
        elif axis == "y":
            return -(value * 50) + 200
        else:
            raise TypeError("coordinateConverter axis arg must be \"x\" or \"y\"")

    def populateEntries(self, matrix: linear.Matrix):
        self.matrixA.delete(0, END)
        self.matrixB.delete(0, END)
        self.matrixC.delete(0, END)
        self.matrixD.delete(0, END)
        self.matrixA.insert(0, matrix.data[0][0])
        self.matrixB.insert(0, matrix.data[0][1])
        self.matrixC.insert(0, matrix.data[1][0])
        self.matrixD.insert(0, matrix.data[1][1])

    def updateGraph(self, transformation: str):
        try:
            m1 = linear.Matrix([[self.matrixA.get(), self.matrixB.get()],
                                [self.matrixC.get(), self.matrixD.get()]])
            self.normalVector = linear.Vector(self.vectorXEntry.get(), self.vectorYEntry.get())
            self.plane.coords(self.normalVectorLine, 200, 200, self.coordinateConverter(self.normalVector.x, "x"), self.coordinateConverter(self.normalVector.y, "y"))
            if transformation == "matrix":
                self.transformedVector = self.normalVector.multiply(m1)
                self.eventLabel.config(text="Matrix applied")
            elif transformation == "rotation":
                m1.rotate()
                self.transformedVector = self.normalVector.multiply(m1)
                self.eventLabel.config(text="Vector rotated")
                self.populateEntries(m1)
            elif transformation == "scaleUp":
                m1.scale(2)
                self.transformedVector = self.normalVector.multiply(m1)
                self.eventLabel.config(text="Vector scaled up")
                self.populateEntries(m1)
            elif transformation == "scaleDown":
                m1.scale(.5)
                self.transformedVector = self.normalVector.multiply(m1)
                self.eventLabel.config(text="Vector scaled down")
                self.populateEntries(m1)
            self.plane.coords(self.transformedVectorLine, 200, 200, self.coordinateConverter(self.transformedVector.x, "x"), self.coordinateConverter(self.transformedVector.y, "y"))
        except ValueError as ve:
            self.eventLabel.config(text=f"{ve}")
        except TypeError as te:
            self.eventLabel.config(text=f"{te}")
