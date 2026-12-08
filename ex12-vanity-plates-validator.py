def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

#TODO : To check each condition at once:
def is_valid(s):
    if len(s) < 2 or len(s) >6:
        return False
        
    if not s[:2].isalpha():
        return False
    if not s.isalnum():
        return False
    for i in range(len(s)):
        if s[i].isdigit():
            if s[i] == "0":
                return False
            if not s[i:].isdigit():
                return False
            break
    return True


# TODO: call main() here once is_valid is written
main()
