from random import choices

SYMBOLS = ["MINT", "GOLD", "GEM", "STAR", "LEAF"]

def spin():
    return choices(SYMBOLS, k=15)

def create_grid():
    result = spin()
    return [
        result[i:i + 5]
        for i in range(0, 15, 5)
    ]

if __name__ == "__main__":
    for row in create_grid():
        print(" | ".join(row))