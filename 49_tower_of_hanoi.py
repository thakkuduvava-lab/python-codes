# Program 49: Tower Of Hanoi
def hanoi(n, src, aux, dst):
    if n == 1:
        print(f"Move disk 1 from {src} to {dst}")
        return
    hanoi(n - 1, src, dst, aux)
    print(f"Move disk {n} from {src} to {dst}")
    hanoi(n - 1, aux, src, dst)

n = int(input("Number of disks: "))
hanoi(n, "A", "B", "C")
