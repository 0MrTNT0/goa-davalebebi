# 1. კომენტარის სახით თქვენი სიტყვებით ახსენით რა არის def ფუნქცია და როგორ მუშაობს
# 2. შექმენით ფუნქცია: "check_number", მომხმარებელს შემოაყვანინეთ რიცხვი და შეამოწმეთ ეს რიცხვი ლუწია თუ კენტი, ბოლოს გაუშვით ფუნქცია
# 3. შექმენით ფუნქცია: "sum_of_digits", მოცემული გაქვთ რიცხვი: 58392 თქვენ უნდა გამოიტანოთ ამ ციფრების ჯამი: 5+8+3+9+2=? while loop-ის დახმარებით, ბოლოს გაშვით ფუნქცია
# 4. შექმენით ფუნქცია: "divisible_numbers", while loop-ის დახმარებით შეამოწმეთ 1-დან 200-ის ჩათვლით რიცხვები და დათვალეთ რამდენი რიცხვი იყოფა 3-ზე და 5-ზე
# 5. შექმენით ფუნქცია: "even_digit_char", მოცემული გაქვთ სტრინგი: "Hello, my name is Ben and my last name is Dover" while loop-ის დახმარებით გამოიტანეთ მხოლოდ ლუწ index-ზე მყოფი ასოები


#1
# def name(): არის ფუნქცია რომლის შიგნითაც ინახება რასაც ჩავწერთ და როცა მოგვინდებ გამოვიყენებთ გვერძე მიწერილი სახელით მაგ: name()


#2
# def check_number():
#     num = int(input("Enter Num: "))
#     if num % 2 == 0:
#         print("luwia")
#     else:
#         print("kentia")

# check_number()


#3
# def sum_of_digits():
#     number =58392
#     total = 0
#     while number > 0:
#         digit = number % 10
#         total += digit
#         number //= 10
#     print(f"ციფრების ჯამი: {total}")

# sum_of_digits()


#4
# def divisible_numbers():
#     ricxvi = 1
#     raodenoba = 0

#     while ricxvi <= 200:
#         if ricxvi % 3 == 0 and ricxvi % 5 == 0:
#             raodenoba = raodenoba + 1
#         ricxvi = ricxvi + 1

#     print(raodenoba)


# divisible_numbers()


#5
# def even_digit_char():
#     text = "Hello, my name is Ben and my last name is Dover"
#     index = 0

#     while index < len(text):
#         if index % 2 == 0:
#             print(text[index])
#         index = index + 1


# even_digit_char()