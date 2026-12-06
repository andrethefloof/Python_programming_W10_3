########################################################
# Task A10_T3
# Developer Ene Vlad Andrei
# Date 2026-12-06
########################################################
import sys
def main():
    print("Program starting.")
    if len(sys.argv) == 1:
        filename = input("Insert filename: ")
    elif len(sys.argv) == 2:
        filename = sys.argv[1]
    else:
        raise ValueError(f"Invalid number of CLI arguments: {len(sys.argv)}")
    values = fileRead(filename)
    print(f"Raw '{filename}' -> {str(values).strip('[]')}")
    bubbleSort(values, PAsc=True)
    print(f"Ascending '{filename}' -> {str(values).strip('[]')}")
    bubbleSort(values, PAsc=False)
    print(f"Descending '{filename}' -> {str(values).strip('[]')}")
def bubbleSort(PValues: list[int], PAsc: bool = True) -> None:
    n = len(PValues)
    for i in range(n):
        for j in range(0, n-i-1):
            if (PAsc and PValues[j] > PValues[j+1]) or (not PAsc and PValues[j] < PValues[j+1]):
                PValues[j], PValues[j+1] = PValues[j+1], PValues[j]
def fileRead(PFile: str) -> list[int]:
    with open(PFile, 'r') as file:
        return [int(line.strip()) for line in file if line.strip()]
if __name__ == "__main__":
    main()