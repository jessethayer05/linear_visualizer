

class Matrix:
    def __init__(self, data: list[list[int | float]]):
        self.data = data
        try:
            self.data[0] = [float(i) for i in self.data[0]]
            self.data[1] = [float(i) for i in self.data[1]]
        except:
            raise TypeError("Matrix values must be numbers")
    
    def __str__(self):
        return f"{self.data[0]}\n{self.data[1]}\n"

    def matrixMult(self, transform):
        # Used for applying linear transformations to matrices
        # Linear transformations (rotation,scaling,skewing) can be represented as their own matrices
        # The original matrix can be multiplied by the transformation

        a, b = self.data[0]
        c, d = self.data[1]
        
        e, f = transform.data[0]
        g, h = transform.data[1]
        
        # Perform the dot products
        self.data = [
            [a*e + b*g, a*f + b*h],
            [c*e + d*g, c*f + d*h]
        ]
    
    def rotate(self):
        # Applies a 90 degree CCW rotation transformation to the matrix
        rotationMatrix = Matrix([[0, -1], [1, 0]])
        self.matrixMult(rotationMatrix)
    
    def scale(self, scalar: int | float):
        # Applies a scalar linear transformation to the matrix
        scaleMatrix = Matrix([[scalar, 0], [0, scalar]])
        self.matrixMult(scaleMatrix)

class Vector:
    def __init__(self, x: int | float, y: int | float):
        try:
            self.x = float(x)
            self.y = float(y)
        except:
            raise TypeError("Vector's X and Y must be numbers")
        if self.x == 0 and self.y == 0:
            raise ValueError("Vector's X and Y can't both be zero")

    def __str__(self):
        return f"[{self.x}, {self.y}]\n"
    
    def multiply(self, mat: Matrix):
        # Applies a linear transformation in the form of a matrix to the vector
        newX = self.x * mat.data[0][0] + self.y * mat.data[0][1]
        newY = self.x * mat.data[1][0] + self.y * mat.data[1][1]
        return Vector(newX, newY)
