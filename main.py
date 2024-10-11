import math

def is_power_of_2(n: int) -> bool:
    result = math.log(n, 2)
    if result == math.floor(result):
        print("Power of 2.")
        return True
    print("Not a power of 2.")
    return False


if __name__ == '__main__':
    is_power_of_2(5)
    is_power_of_2(2)
    is_power_of_2(64)