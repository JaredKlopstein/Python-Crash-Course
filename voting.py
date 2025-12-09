age = 14
voting_registered = False
if age >= 18:
    print('you are old enough to vote!')
    if voting_registered == False:
        print('You should register to vote!')
    else:
        print('You are registered to vote! Go you!')
else:
    print(f"You are not old enough to vote! Just {18 - age} years to go! ")