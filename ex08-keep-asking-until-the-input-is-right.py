while True:
    marks = input()
    if marks.isdigit() and 0<=int(marks)<=100:
        break
    else:
        print("Try again: a whole number from 0 to 100.")
        
print(f'Thanks, recorded {marks} marks.')
