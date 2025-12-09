def build_profile(first,last,**user_info):
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info 

def read_profile(profile):
    for key,value in profile.items():
        print(f"{key.title()}: {value}")

user_profile = build_profile('jared', 'klopstein',
                             location='watertown',
                             field='IT',
                             pets=True)


print(user_profile)
read_profile(user_profile)