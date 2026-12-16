# შექმენით ფუნქცია სადაც input-ის დახმარებით მომხმარებელს შემოაყვანინებთ სამ რიცხვს, start, stop და step და while loop-ის დახმარებით გამოიტანეთ ეს რიცხვები
# start-ი არ უნდა იყოს stop-ზე მეტი და step-ი არ უნდა იყოს უარყოფითი 

def funqcia():
    Start = int(input("Enter Your Start Number: "))
    Stop = int(input("Enter Your Stop Number: "))
    Step = int(input("Enter Your Step Number: "))
    Zero = 0

    while Start > Stop or Step < Zero:
        if Start > Stop:
            print("start-ი არ უნდა იყოს stop-ზე მეტი")
        if Step < Zero:
            print("step-ი არ უნდა იყოს უარყოფითი")

        Start = int(input("Enter Your Start Number: "))
        Stop = int(input("Enter Your Stop Number: "))
        Step = int(input("Enter Your Step Number: "))

    print("მონაცემები სწორადაა შეყვანილი!")


funqcia()