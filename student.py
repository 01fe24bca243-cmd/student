import sys

if len(sys.argv) == 6:
    marks = [int(m) for m in sys.argv[1:6]]
else:
    print("No input provided. Using default marks...")
    marks = [80, 75, 90, 85, 95]   # default

average = sum(marks) / 5
print("Average Marks:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 60:
    print("Grade: C")
elif average >= 50:
    print("Grade: D")
else:
    print("Grade: Fail")
