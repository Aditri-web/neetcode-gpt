class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        x = float(init)
        for _ in range(iterations):
            gradient = 2*x
            x = x - (learning_rate * gradient)
        if x==0:
            return 0.0
        result= round(x, 5)
        return int(result) if result == int(result) else result
        pass
