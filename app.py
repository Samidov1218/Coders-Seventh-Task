while True:
    print("=== MENYU ===")
    print("1) 5-ə bölünürmü?")
    print("2) 3 ədədin ən böyüyünü tap")
    print("3) Sadə kalkulyator")
    print("4) 1-dən N-ə qədər cəmi")
    print("5) Faktorial hesabla")
    print("0) Çıxış")

    choice = input("Seçiminizi daxil edin: ")

    if choice == "1":
        num = int(input("Ədəd daxil edin: "))
        if num % 5 == 0:
            print("5-ə bölünür")
        else:
            print("5-ə bölünmür")

    elif choice == "2":
        a = int(input("Birinci ədədi daxil edin: "))
        b = int(input("İkinci ədədi daxil edin: "))
        c = int(input("Üçüncü ədədi daxil edin: "))
        print("Ən böyük ədəd:", max(a, b, c))

    elif choice == "3":
        a = float(input("Birinci ədədi daxil edin: "))
        b = float(input("İkinci ədədi daxil edin: "))
        sum = input("Əməliyyatı daxil edin (+, -, *, /): ")

        if sum == "+":
            print("Nəticə:", a + b)
        elif sum == "-":
            print("Nəticə:", a - b)
        elif sum == "*":
            print("Nəticə:", a * b)
        elif sum == "/":
            if b != 0:
                print("Nəticə:", a / b)
            else:
                print("0-a bölmək olmaz!")
        else:
            print("Yanlış əməliyyat seçdiniz!")

    elif choice == "4":
        N = int(input("N ədədini daxil edin: "))
        sum = 0
        for i in range(1, N+1):
            cem += i
        print("1-dən", N, "ədədinə qədər cəm:", sum)

    elif choice == "5":
        n = int(input("Ədəd daxil edin: "))
        fakt = 1
        for i in range(1, n+1):
            fakt *= i
        print(n, "faktorial =", fakt)

    elif choice == "0":
        print("Proqramdan çıxılır...")
        break

    else:
        print("Yanlış seçim etdiniz!")
