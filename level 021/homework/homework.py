# 1. კომენტარის სახით თქვენი სიტყვებით ახსენით რა არის global და local ცვლადები
# 2. შექმენით vowel_count ფუნქცია სადაც მომხმარებელს შემოაყვანინებთ ნებისმიერ ტექსტს და დათვლით თუ რამდენი ხმოვანია ამ ტექსტში
# 3. შექმენით parking_fee_calculator ფუნქცია სადაც მომხმარებელს შემოაყვანინებთ საათების რაოდენობას და ამის მიხედვით დაუპრინტავთ გადასახადს:
# პირველი ერთი საათი: 2₾
# დამატებით საათი: 1₾
# 10სთ-ზე დიდხანს თუა მაქსიმუმ გადასახადია: 12₾
# 4. შექმენით username_validator ფუნქცია სადაც მომხმარებელს შემოაყვანინებთ username-ს და შეამოწმებთ:
# აუცილებლად უნდა იყოს მინიმუმ 5 სიმბოლო
# არ უნდა შეიცავდეს space-ს
# არ უნდა იწყებოდეს რიცხვით
# 5. შექმენით electricity_bill_calculator ფუნქცია სადაც მომხმარებელს შემოაყვანინებთ თუ რამდენი კილოვატსაათი ელექტროენერგია მოიხმარა და ამის მიხედვით დაუპრინტავთ გადასახადს:
# პირველი 100 ერთეული – თითოეული 0.5₾
# შემდეგი 100 ერთეული – თითოეული 0.8₾
# 200 ერთეულზე მეტი მოხმარების შემთხვევაში – თითოეული დამატებითი ერთეულის ფასია 1.2₾


#1
# global ცვლადი არის ისეთი ცვლადი რომელიც def ფუნქციის გარეთ მაღლითა ხაზებში იქმნება და შეგვიძლია ფუნქციის შგნით გამოვიყენოთ
# local ცვლადი არის ფუნქციის შგნით შექმნილი ცვლადი რომელსაც ფუნქციის გარეთ თ გამოვიყენებთ ერრორს ამოაგდებს და არიმუშავებს


#2
# def vowel_count():
#     text = input("Enter Your Text Here: ")
#     i = 0
#     count = 0

#     while i < len(text):
#         aso = text[i]

#         if aso == "a" or aso == "e" or aso == "i" or aso == "o" or aso == "u" or aso == "A" or aso == "E" or aso == "I" or aso == "O" or aso == "U":
                    
#             count = count + 1

#         i = i + 1

#     print(count)

# vowel_count()


#3
# def parking_fee_calculator():
#     hours = float(input("Enter number of hours: "))

#     if hours <= 0:
#         fee = 0
#     elif hours > 10:
#         fee = 12
#     elif hours <= 1:
#         fee = 2
#     else:
#         extra_hours = hours - 1
#         fee = 2 + extra_hours * 1

#     print("Parking fee:", fee, "GEL")

# parking_fee_calculator()


#4
# def username_validator():
#     username = input("Enter username: ")

#     if len(username) < 5:
#         print("Invalid: must be at least 5 characters")
#     elif " " in username:
#         print("Invalid: must not contain spaces")
#     elif username[0] in "0123456789":
#         print("Invalid: must not start with a digit")
#     else:
#         print("Valid username")

# username_validator()


#5
# def electricity_bill_calculator():
#     kwh = float(input("Enter kWh used: "))

#     if kwh <= 0:
#         bill = 0
#     elif kwh <= 100:
#         bill = kwh * 0.5
#     elif kwh <= 200:
#         first_100 = 100 * 0.5
#         remaining = kwh - 100
#         bill = first_100 + remaining * 0.8
#     else:
#         first_100 = 100 * 0.5
#         second_100 = 100 * 0.8
#         remaining = kwh - 200
#         bill = first_100 + second_100 + remaining * 1.2

#     print("Electricity bill:", bill, "GEL")

# electricity_bill_calculator()