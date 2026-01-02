i = 1
while i <= 10:
    if i == 5 or i == 6:  # numbers to skip
        i += 1            # increment before continue!
        continue
    print(i)
    i += 1
