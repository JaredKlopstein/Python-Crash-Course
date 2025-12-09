alien = {
    'color': 'green',
    'points': 5
}
print(alien['color'])
print(alien['points'])

alien['x-axis'] = 15
print(alien)
del alien['color']
print(alien)

