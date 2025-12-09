#empty list to store aliens
aliens = []

#create and store new aliens in empty list above
for alien_number in range(30):
    new_alien = {'color' : 'green', 'points' : 5, 'speed' : 'slow'}
    aliens.append(new_alien)

#change 3 aliens to yellow medium speed aliens 
for alien in aliens[:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = '10'
#show first 5 aliens created
for alien in aliens[:5]:
    print(alien)
print('...')

#print total amoun to aliens created
print(f"There are a total of {len(aliens)} aliens")

