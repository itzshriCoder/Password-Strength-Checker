#we have created a function that estimates the time it would take to crack a password based on its entropy. The function takes the entropy value as input and returns a string indicating the estimated crack time.
def estimate_crack_time(entropy):

    if entropy < 28:
        return "Instantly"

    elif entropy < 36:
        return "A few minutes"

    elif entropy < 50:
        return "Several hours"

    elif entropy < 60:
        return "Several days"

    elif entropy < 80:
        return "Several years"

    else:
        return "Centuries"