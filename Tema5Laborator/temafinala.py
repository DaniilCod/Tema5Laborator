import time
import random
import sys

sys.setrecursionlimit(15000)


def bubble(arr):
    c = 0
    m = 0
    n = len(arr)
    for i in range(n):
        ok = False
        for j in range(0, n - i - 1):
            c += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                m += 1
                ok = True
        if not ok: break
    return arr, c, m


def qsort(arr):
    c = [0]
    m = [0]

    def qs(st, dr):
        if st < dr:
            piv = arr[dr]
            i = st - 1
            for j in range(st, dr):
                c[0] += 1
                if arr[j] < piv:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    m[0] += 1
            arr[i + 1], arr[dr] = arr[dr], arr[i + 1]
            m[0] += 1
            pi = i + 1
            qs(st, pi - 1)
            qs(pi + 1, dr)

    qs(0, len(arr) - 1)
    return arr, c[0], m[0]


def merge(arr):
    c = [0]
    m = [0]

    def ms(st, dr):
        if st < dr:
            mij = (st + dr) // 2
            ms(st, mij)
            ms(mij + 1, dr)
            temp = []
            i = st
            j = mij + 1
            while i <= mij and j <= dr:
                c[0] += 1
                if arr[i] <= arr[j]:
                    temp.append(arr[i])
                    i += 1
                else:
                    temp.append(arr[j])
                    j += 1
                m[0] += 1
            while i <= mij:
                temp.append(arr[i])
                i += 1
                m[0] += 1
            while j <= dr:
                temp.append(arr[j])
                j += 1
                m[0] += 1
            for k in range(len(temp)):
                arr[st + k] = temp[k]
                m[0] += 1

    ms(0, len(arr) - 1)
    return arr, c[0], m[0]


def genereaza(n, tip):
    if tip == 'aleator':
        return [random.randint(0, n) for _ in range(n)]
    elif tip == 'crescator':
        return list(range(n))
    elif tip == 'descrescator':
        return list(range(n, 0, -1))
    elif tip == 'duplicate':
        return [random.choice([1, 2, 3]) for _ in range(n)]
    elif tip == 'aproape':
        a = list(range(n))
        for _ in range(n // 20):
            i = random.randint(0, n - 1)
            j = random.randint(0, n - 1)
            a[i], a[j] = a[j], a[i]
        return a


def verifica(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True


def testeaza():
    dimensiuni = [100, 500, 1000, 2000]
    tipuri = ['aleator', 'crescator', 'descrescator', 'duplicate', 'aproape']
    algs = {'Bubble': bubble, 'Quick': qsort, 'Merge': merge}
    rulari = 3

    print(f"{'Algoritm':<12} {'Dim':<6} {'Intrare':<15} {'Timp(s)':<10} {'Comp':<10} {'Mutari':<10}")

    for d in dimensiuni:
        for t in tipuri:
            baza = genereaza(d, t)
            for nume, func in algs.items():
                timp_tot = 0
                c_tot = 0
                m_tot = 0
                pt_verificare = []

                for _ in range(rulari):
                    copie = list(baza)

                    start = time.time()
                    rez, c, m = func(copie)
                    end = time.time()

                    timp_tot += (end - start)
                    c_tot += c
                    m_tot += m
                    pt_verificare = rez

                if not verifica(pt_verificare):
                    print(f"!!! Eroare la sortare: {nume} pe {t} {d}")
                    continue

                t_med = timp_tot / rulari
                c_med = c_tot // rulari
                m_med = m_tot // rulari

                print(f"{nume:<12} {d:<6} {t:<15} {t_med:<10.5f} {c_med:<10} {m_med:<10}")


if __name__ == "__main__":
    testeaza()