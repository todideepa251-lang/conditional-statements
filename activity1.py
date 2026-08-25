temperature = int(input("Enter today's temperature in Celsius: "))


if temperature < 20:
    outfit = "jacket"
    print("It is cold today.")
    print("Wear a", outfit)
else:
    outfit = "t-shirt"
    print("It is warm today")
    print("Wear a", outfit)


    is_raining = input("Is it raining today? (yes/no): ")


    if is_raining == "yes":
        print("Bring an umbrella!")


        wind_speed = int(input("Enter the wind speed in km/h: "))


        if wind_speed > 30:
            need-windbreaker = "yes"
            print("It is windy today.")
            print("wear a windbreaker over your", outfit)
        else: 
            need_windbreaker = "no"
            print("It is calm today.")
            print("No windreaker neded over your", outfit)


    has_puddles = input("Are there puddles on the ground? (yes/no); ")


    if      has_puddles == "yes" :
        shoes = "boots"
        print("The ground is wet.")
        print("Wear", shoes)
    else:
        shoes = "sneakers"
        print("the ground is dry.")
        print("wear", shoes)



        print("")
        print("weather check complete!")


        print("====WEATHER OUTFIT PICKER====")
        print("Temperature:" temperature)
        print("outfit chosen:" , outfit)
        print("Rainig:" , is_raining)
        print("windbreaker Neded:",needs_windbreaker)
        print("shoes chosen:", shoes)
        print("==============================")

