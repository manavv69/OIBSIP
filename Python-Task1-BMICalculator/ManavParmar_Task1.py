try:
    body_weight = float(input("Enter your weight in kilograms: "))
    height = float(input("Enter your height in meters: "))
    if body_weight <=0 or height <=0:
        print("Bodyweight and Height cannot be null or negative")
    else: 
        print("The user's bodyweight is: " ,body_weight)
        print("The user's height is: " ,height)
        bodymass_index = body_weight/(height ** 2)
        print("The user's body mass index is: ", (round(bodymass_index,2)))
        
        if bodymass_index < 18.5:
            print("The person is underweight")
            
        elif bodymass_index < 25:
            print("The person has a normal BMI")
            
        elif bodymass_index < 30:
            print("Person is overweight")
            
        else: 
            print("Person is obese")
except ValueError:
    print("Please type number only, no letters!")
