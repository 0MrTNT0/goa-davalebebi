# 1. მომხმარებელს შემოაყვანინეთ რაიმე ტექსტი და იმედენჯერ დაპრინტეთ რამდენი character-იც არის სტრინგში
# 2. მომხმარებელს შემოაყვანინეთ ნებისმიერი რიცხვი, დადები ან უარყოფითი და შემოყვანილი რიცხვიდან დაითვალეთ/დაპრინტეთ ნულამდე
# 3. მომხმარებელს შემოაყვანინეთ რაიმე ტექსტი, while loop-სა და indexing-ის დამხმარებით დაპრინეტეთ თითოეული ასო
# 4. მომხმარებელს შემოაყვანინეთ 10 რიცხვი, შეამოწმეთ თითოეული რიცხვი თუ არის ლუწი/კენტი დადებითი/უარყოფითი და დაპრინტეთ, ასევე გამოტანეთ ამ რიცხვების ჯამი მაგ: "this number: 5 is positive and even"
# 5. შექმენით ცვლადი და შეინახეთ ნებისმიერი რიცხვი, შემდეგ while loop-ის დახმარებით მომხმარებელს კითხეთ რომ გამოიცნოს ეს რიცხვი, ყოველ არასწორ პასუხზე დაუპრინტეთ მინიშნება: "Too high", "Too low"

# SUPER MEGA BOMBOCLAT BONUS TASK:
# შექმენით ბანკის სისტემა საწყისი თანხაა 1000₾ while loop-ის დახმარებით მომხმარებელს აარჩევინეთ ამ ოთხიდან ერთ-ერთი: 
# 1. check balance - ბალანსის შემოწმება
# 2. deposit - თანხის შეტანა
# 3. withdraw - თანხის გამოტანა
# 4. exit - სისტემიდან გამოსვლა
# შეამოწმეთ მომხმარებლის input-ები!


#1
# text = input("Enter Your text: ")
# Zero = 0
# character = len(text)

# while Zero < character:
#     print(text)
#     Zero +=1


#2
# num = int(input("Enter Your Number: "))
# zero = 0

# if num > zero:
#     print("Positive Number!")
#     while num >= zero:
#         print(num)
#         num -= 1
# elif num < zero:
#     print("Negative Number!")
#     while num <= zero:
#             print(num)
#             num += 1


#3
# text = input("text: ")
# zero = 0

# while zero < len(text):
#     print(text[zero])
#     zero += 1


#4
# zero = 0
# jami = 0

# while zero < 10:
#     ricxvi = int(input("number: "))
#     jami += ricxvi

#     if ricxvi > 0 and ricxvi % 2 == 0:
#         print(f"this number: {ricxvi} is positive and even")
#     elif ricxvi > 0 and ricxvi % 2 != 0:
#         print(f"this number: {ricxvi} is positive and odd")
#     elif ricxvi < 0 and ricxvi % 2 == 0:
#         print(f"this number: {ricxvi} is negative and even")
#     elif ricxvi < 0 and ricxvi % 2 != 0:
#         print(f"this number: {ricxvi} is negative and odd")
#     else:
#         print(f"this number: {ricxvi} is zero and even")

#     zero += 1

# print("jami:", jami)

#5
# mynum = 35
# guess = 0

# while guess != mynum:
#     guess = int(input("Enter Your NUmber: "))

#     if guess > mynum:
#         print("Daakeli  :P")
#     elif guess < mynum:
#         print("Moumate  :P")

# print("Gamoicani!")


#6
# balance = 1000
# archevani = ""

# while archevani != "4":
#     print("1. check balance")
#     print("2. deposit")
#     print("3. withdraw")
#     print("4. exit")
#     archevani = input("choose: ")

#     if archevani == "1":
#         print("balance:", balance)
#     elif archevani == "2":
#         tanxa = int(input("how much: "))
#         if tanxa <= 0:
#             print("araswori tanxa")
#         else:
#             balance += tanxa
#             print("balance:", balance)
#     elif archevani == "3":
#         tanxa = int(input("how much: "))
#         if tanxa <= 0:
#             print("araswori tanxa")
#         elif tanxa > balance:
#             print("ar gaqvs magdeni")
#         else:
#             balance -= tanxa
#             print("balance:", balance)
#     elif archevani == "4":
#         print("Sistemidan gamoxvedi!")
#     else:
#         print("araswori archevani")