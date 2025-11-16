import numpy as np
import pprint

list = []
numbers = int(input("How many numbers do you wanna enter:"))
i = 0
while i < numbers:
    number = int(input("Enter a number:"))
    list.append(number)
    i +=1

def calculate(array):
    if len(array) != 9:
        raise ValueError("List must contain nine numbers.")
    A = np.array(list)
    B = np.reshape(A, (3,3))
    stats = {
        "mean": [
            B.mean(axis=0).tolist(),
            B.mean(axis=1).tolist(),
            float(B.mean())
        ],

        "variance": [
            B.var(axis=0).tolist(),
            B.var(axis=1).tolist(),
            float(B.var())
        ],

        "std": [
            B.std(axis=0).tolist(),
            B.std(axis=1).tolist(),
            float(B.std())
        ],
    
        "min": [
            B.min(axis=0).tolist(),
            B.min(axis=1).tolist(),
            float(B.min())
        ],

        "max": [
            B.max(axis=0).tolist(),
            B.max(axis=1).tolist(),
            float(B.max())
        ],

        "sum": [
            B.sum(axis=0).tolist(),
            B.sum(axis=1).tolist(),
            float(B.sum())
        ]
    }
    return(stats)

result = calculate(list)
pprint.pprint(result)