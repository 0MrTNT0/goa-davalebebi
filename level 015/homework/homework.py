# 1. კომენტარის სახით თქვენი სიტყვებით ახსენით თუ როგორ მუშაობს while loop-ი
# 2. მომხმარებელს შემოაყვანინეთ სახელი და რიცხვი და ეს სახელი დაპრინტეთ იმდენჯერ რამდენიც რიცხვი შემოიტანა
# 3. მომხმარებელს შემოაყვანინეთ რიცხვი და while loop-ის დახმარებით დაპრინტეთ ყველა რიცხვი 1-დან შემოყვანილი რიცხვის ჩათვლით (მომხმარებლის შემოყვანილი რიცხვი შეამოწმეთ, რიცხვი აუცილებლად უნდა იყოს დადებითი)
# 4. მომხმარებელს შემოაყვანინეთ რიცხვი და მაგ რიცხვზე ჩამოწერეთ გამრავლების ტაბულა, მაგ:
#    Enter number: 7
#    7 x 1 = 7
#    7 x 2 = 14
#    7 x 3 = 21
#    ...
#    7 x 10 = 70
# 5. თქვენ ხართ კინოს ბილეთების გამყიდველი და სულ გასაყიდი გაქვთ 50 ბილეთი, მომხმარებელს შემოაყვანინეთ ბილეთების რაოდენობა იქამდე სანამ ყველა ბილეთს არ გაყიდით, მომხმარებელს შეუძლია მინიმუმ 1 ბილეთის და მაქსიმუმ 5 ბილეთის ყიდვა


#1
# while loop იქამდე ასრულებს და ამეორებს პირობას სანამ იგი false ს არმიიღებს


#2
# name = input("Enter Your NAME: ")
# num = int(input("enter your Number: "))
# start = 1

# while start <= num:
#     print(name)
#     start += 1


#3
# num1 = int(input("Enter Your NUmber: "))
# start = 0
# if num1 <= 0:
#     print("Invalid Number")
# else:
#     while start != num1:
#         start += 1
#         print(start)


#4
# num = int(input("enter Your Number: "))

# print (f"{num} x 1 = {num * 1}")
# print (f"{num} x 2 = {num * 2}")
# print (f"{num} x 3 = {num * 3}")
# print (f"{num} x 4 = {num * 4}")
# print (f"{num} x 5 = {num * 5}")
# print (f"{num} x 6 = {num * 6}")
# print (f"{num} x 7 = {num * 7}")
# print (f"{num} x 8 = {num * 8}")
# print (f"{num} x 9 = {num * 9}")
# print (f"{num} x 10 = {num * 10}")


#5
# ticket = 50

# while ticket > 0:
#     print(f"Only left {ticket} ticket.")
#     num = int(input("How Much U Want To Buy: "))

#     if num < 1 or num > 5:
#         print("U Can only buy 1-5 tickets")
#     elif num > ticket:
#         print(f"we dont have that much left {ticket}")
#     else:
#         ticket = ticket - num
#         print(f"U Bought {num} Ticket!")

# print("no more tickets left")