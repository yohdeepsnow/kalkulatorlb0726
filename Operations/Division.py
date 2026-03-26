from Operation import Operation 

class Divide(Operation):
    def execute(self, a, b):
        if(b==0):
            return "Error division by zero"
        return a / b