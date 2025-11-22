import numpy as np   

def num_letters(rows, columns):
    
    return rows * columns

assert num_letters(3, 4) == 12
assert num_letters(13, 4) == 52
assert num_letters(4, 4) == 16
assert num_letters(2, 6) == 12
assert num_letters(1, 5) == 5
print("Assertions passed.\n")


filename = "loop1.csv"  

data = np.loadtxt(filename, delimiter=",", dtype=str, encoding="utf-8-sig")

rows, columns = data.shape

letters = data.flatten().tolist()

letters = [x for x in letters if x.strip() != "" and x.lower() != "nan"]

assert len(letters) == num_letters(rows, columns) - data.flatten().tolist().count('')  
print("Letters collected correctly.\n")


print("All letters:")
print(letters)
print()

words = []

for i in range(rows):
    for j in range(columns - 1):
        first = data[i][j]
        second = data[i][j + 1]
        
        if first.strip() != "" and second.strip() != "" and first.lower() != "nan" and second.lower() != "nan":
            words.append(first + second)

print("All 2-letter words:")
print(words)
