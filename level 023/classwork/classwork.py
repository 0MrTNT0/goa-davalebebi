# გაქვთ რესტორნის მენიუ:
# ბურგერი - 15₾
# პიცა - 25₾
# სალათი - 12₾
# წვენი - 5₾

# მომხმარებელს კითხეთ თუ რა უნდა და ბოლოს გამოუტანეთ საბოლოო გადასახადი 

# 2.შექმენით ფუნქცია სახელად print_info პარამეტრებად გადაეცით, name და age და დაპრინტეთ: "Hello, my name is [სახელი] and i am [age] years old."

#1
# def restaurant_order():
#     print("1.ბურგერი - 15₾")
#     print("2.პიცა - 25₾")
#     print("3.სალათი - 12₾")
#     print("4.წვენი - 5₾")

#     total = 0
#     first_choice = input("რისი ყიდვა გსურთ?: ")

#     if first_choice == "1":
#         total = total + 15
#     elif first_choice == "2":
#         total = total + 25
#     elif first_choice == "3":
#         total = total + 12
#     elif first_choice == "4":
#         total = total + 5
#     else:
#         print("არასწორი არჩევანი")

#     second_choice = input("მეორე რისი ყიდვა გსურთ? (0 - არაფერი): ")

#     if second_choice == "0":
#         print("საბოლოო გადასახადი:", total, "₾")
#     elif second_choice == first_choice:
#         print("ერთი და იგივე კერძის ყიდვა ორჯერ არ შეიძლება")
#         print("საბოლოო გადასახადი:", total, "₾")
#     elif second_choice == "1":
#         total = total + 15
#         print("საბოლოო გადასახადი:", total, "₾")
#     elif second_choice == "2":
#         total = total + 25
#         print("საბოლოო გადასახადი:", total, "₾")
#     elif second_choice == "3":
#         total = total + 12
#         print("საბოლოო გადასახადი:", total, "₾")
#     elif second_choice == "4":
#         total = total + 5
#         print("საბოლოო გადასახადი:", total, "₾")
#     else:
#         print("არასწორი არჩევანი")
#         print("საბოლოო გადასახადი:", total, "₾")

# restaurant_order()


#2
def print_info(name, age):
    print("Hello, my name is", name, "and i am", age, "years old.")

print_info("Saba", 15)
print_info("Nika", 16)
print_info("Luka", 20)
print_info("Gio", 18)