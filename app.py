Nested condition

marks = 70
lab = 90

if marks >= 60:
    print("pass")
    if lab >= 90:
        print("eligible for 1st grade")
    else:
        print("not eligible for 1st grade")
else:
    print("fail")