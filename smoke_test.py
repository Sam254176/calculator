from difflib import Differ

print("--------------- normal file results --------------------")

with open('results.txt') as normal, open('intended_result.csv') as intended:
    differ = Differ()

    for line in differ.compare(normal.readlines(), intended.readlines()):
        print(line)

print("--------------- mixed file results ---------------------")

with open('results_mixed.txt') as mixed, open('intended_results_mixed.csv') as intended_mixed:
    differ = Differ()

    for line in differ.compare(mixed.readlines(), intended_mixed.readlines()):
        print(line)



