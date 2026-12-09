def convert(number):
    if number % 3 ==0 and number % 5 == 0 and number % 7 ==0:
        say = 'PlingPlangPlong'
    elif number % 3 ==0 and number % 5 == 0:
        say = 'PlingPlang'
    elif number % 3 == 0 and number % 7 == 0:
        say = 'PlingPlong'
    elif number % 5 ==0 and number % 7 == 0:
        say = 'PlangPlong'
    elif number % 3 == 0:
        say = 'Pling'
    elif number % 5 == 0:
        say = 'Plang'
    elif number % 7 == 0:
        say = 'Plong'
    else:
        say = str(number)
    return say
