# 1. კომენტარის სახით თქვენი სიტყვებით ახსენით თუ როგორ მუშაობს def ფუნქციის პარამეტრები/არგუმენტები/input-ები
# 2. კომენტარის სახით თქვენი სიტყვებით ახსენით თუ როგორ მუშაობს def ფუნქციის პარამეტრის/არგუმენტის/input-ის default value
# 3. კომენტარის სახით თქვენი სიტყვებით ახსენით რა არის global და local ცვლადები
# 4. შექმენით greet ფუნქცია სადაც გადასცემთ name პარამეტრს(default მნიშვნელობაა "World") და მიესალმებით მას მაგ: 
#     name = "Luka"
#     result --> "Hello, Luka!"
# 5. შექმენით count ფუნქცია სადაც გადასცემთ number პარამეტრს და while loop-ის დახმარებით დაპრინტავთ რიცხვებს ნულიდან number-ის ჩათვლით, მაგ:
#     number - 5
#     result --> 0, 1, 2, 3, 4, 5
# 6. შექმენით rectangle_info ფუნქცია სადაც გადასცემთ width და height-ს და გამოითვლით მართკუთხედის ფართობს და პერიმეტრს, ფორმულები:
#     - Area = width × height
#     - Perimeter = 2 × (width + height)
# 7. შექმენით check_number ფუნქცია სადაც გადასცემთ number, min და max-ს შეამოწმეთ:
#     პარამეტრი number-ი თუ არის მინიმუმსა და მაქსიმუმს შორის, 
#     შეამოწმეთ number-ი ლუწია თუ კენტი
# 8. შექმენით countdown ფუნქცია სადაც გადასცემთ start და step-ს, დაიწყებთ start-იდან და დაითვლით step-ის გამოტოვებით ნულამდე, მაგ:
#     start - 10
#     step - 2
#     result --> 10, 8, 6, 4, 2, 0


#1
# ფუნქციის პარამეტრები არის ცვლადები რომელიც იწერება ფრჩხილებში მაგ:
# def greet (hello):
# ამით ფუნქციას გარედან ვაწვდით და როცავიძახებთ არგუმენტი ჯდება პარამეტრშ.


#2
# default value არის წინასწარ დაწერილი მნიშვნელობა თუ გამოძახებისას არგადავცემთ პარამეტრს default values გამოიყენებს მაგ:
# def greet(name='lashagoat'):


#3
# global ცვლადი მაღლითა ლეინში დაწერილი ცვლადი რომელის გამოყენება def ფუნქციის შიგნით შეგვიძლია
# local ცვლადი არის def ფუნქციის შიგნით შექმნილი ცვლადი რომელსაც ვერგამოვიყენებთ ფუნქციის გარეტ


#4
# def greet(name="world"):
#     print (f"hello, {name}!")


# greet()


#5
# def count(num):
#     i = 0
#     while i <= num:
#         print(i)
#         i = i + 1

# count(5)


#6
# def rectangle_info(width=50, height =50 ):
#     Area = width * height
#     Perimeter = 2 * (width + height)
#     print(f"ფართობი: {Area}")
#     print (f"პარამეტრია: {Perimeter}")

# rectangle_info()


#7
# def check_number(number=10, min=1, max=20):
#     if number > min and number < max:
#         print("არის")
#     else:
#         print("არ არის")
#     if number % 2 == 0:
#         print("ლუწია")
#     else:
#         print("კენტია")

# check_number()


#8
# def countdown(start, step):
#     while start >= 0:
#         print(start)
#         start = start - step

# countdown(10, 2)