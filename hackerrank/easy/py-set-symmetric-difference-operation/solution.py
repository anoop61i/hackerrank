# Enter your code here. Read input from STDIN. Print output to STDOUT
A = int(input())
Eng = set(map(int, input().split()))
B = int(input())
Feh = set(map(int, input().split()))

print(len(Eng.symmetric_difference(Feh)))
