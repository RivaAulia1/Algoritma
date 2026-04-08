while True:
    print("\n======= MENU OPERASI MATRIKS =======")
    print("1. Penjumlahan (A=B+C)")
    print("2. Pengurangan (A=B-C)")
    print("3. Perkalian (A=BxC)")
    print("0. Exit")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        B = [
            [2, 4],
            [6, 8]
        ]

        C = [
            [1, 3],
            [5, 7]
        ]

        A = []
        for i in range(len(B)):
            row = []
            for j in range(len(B[0])):
                row.append(B[i][j] + C[i][j])
            A.append(row)

        print("A = B + C")
        for r in A:
            print(r)

    elif pilih == "2":
        B = [
            [12, 30],
            [23, 11]
        ]

        C = [
            [10, 19],
            [13, 7]
        ]

        A = []
        for i in range(len(B)):
            row = []
            for j in range(len(B[0])):
                row.append(B[i][j] - C[i][j])
            A.append(row)

        print("A = B - C")
        for r in A:
            print(r)

    elif pilih == "3":
        B = [
            [5, 2, 1],
            [3, 7, 5]
        ]

        C = [
            [4, 5],
            [7, 8],
            [6, 6]
        ]

        A = []
        for i in range(len(B)):
            row = []
            for j in range(len(C[0])):
                total = 0
                for k in range(len(B[0])):
                    total += B[i][k] * C[k][j]
                row.append(total)
            A.append(row)

        print("A = B × C")
        for r in A:
            print(r)

    elif pilih == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")