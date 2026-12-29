import random

def create_array(n:int):
    return list(range(1, n + 1))

def shuffle_array(array:list):
    random.shuffle(array)
    return(array)

if __name__ == "__main__": #Test
    try:
        number = int(input("SIZE OF AN ARRAY: "))

        new_array = create_array(number)
        new_array = shuffle_array(new_array)

        print(new_array)
    except ValueError:
        print("PLEASE ENTER A VALID INTEGER.")