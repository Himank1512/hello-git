def is_valid_in(s):
    if len(s) not in (9, 10):
        return False

    if not (s[:2].isalpha() and s[:2].isupper()):
        return False

    if not s[2:4].isdigit():
        return False

    middle = s[4:-4]
    if not (middle.isalpha() and middle.isupper()):
        return False

    if not s[-4:].isdigit():
        return False

    return True


if __name__ == "__main__":
    test_plates = [
        "MH02AB1234",   # True
        "MH02A1234",    # True
        "mh02ab1234",   # False (lowercase)
        "MH2AB1234",    # False (only 1 district digit)
        "MH02ABC1234",  # False (3 middle letters)
        "MH02AB123",    # False (only 3 trailing digits)
    ]

    for plate in test_plates:
        print(f"{plate}: {is_valid_in(plate)}")
