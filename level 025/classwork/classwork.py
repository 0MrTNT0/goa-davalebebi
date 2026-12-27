# 1. შექმენით ფუნქცია sum_numbers(n) რომელიც while loop-ის დახმარებით გამოითვლის ყველა რიცხვს 1-დან n-ის ჩათვლით, მაგ:
#     n = 5
#     result --> 1 + 2 + 3 + 4 + 5 = 15
#    შეამოწმეთ: თუ n-ი 0-ზე ნაკლებია დაუპრინტეთ: "Invalid number", თუ n-ი 0-ის ტოლია მაშინ უბრალოდ დაუპრინტეთ: 0


#1
def sum_numbers(n):
    if n < 0:
        print("Invalid number")
    elif n == 0:
        print(0)
    else:
        total = 0
        i = 1
        while i <= n:
            total = total + i
            i = i + 1
        print(total)

sum_numbers(10)
sum_numbers(0)
sum_numbers(-1)