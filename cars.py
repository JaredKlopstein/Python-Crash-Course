def build_car(manufacturer,model,**car_info):
    car_info['manufacturer'] = manufacturer
    car_info['model'] = model
    return car_info

car_profile = build_car('ford','taurus',color='black',seats=5)

print(car_profile)