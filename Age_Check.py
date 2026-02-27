print("Please see if you can get your driver's license.")
age = int(input("Please enter your age."))

if age >= 18:
    print("Step one complete.")
    test = int(input('Please input "1" if you have passed the test or "2" if you have not passed or haven\'t done the test yet.'))

    if test == 1:
        print("Step two complete.")
        print("Congratulations! You can get your driver's license.")
    elif test == 2:
        print("Step two incomplete.")
        print("Sorry, you cannot get your driver's license.")
    else:
        print("Invalid input. Please enter either '1' or '2'.")
else:
    print("Sorry, you cannot get your driver's license. Please wait until you are 18+")