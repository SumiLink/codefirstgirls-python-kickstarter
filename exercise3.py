#ask a user for their age and how long theyve had their subscription for in years

age = input("Please enter your age: ")
subscription_length = input("How many years have you had your subscription for?: ")

#user qualifies for a discount if they meet both the following criteria
#the user is a student (under 25 years old ) or a senior (over 65 years old)
#the user has had their subscription for at least 12 months

#print the following message if the user qualifies for a discount: 
# "You qualify for a discount!"

#or this message if they do not qualify
# "You do not qualify for a discount."

if (int(age) < 25 or int(age) > 65) and int(subscription_length) >= 1:
    print("You qualify for a discount!")
else:
    print("You do not qualify for a discount.")