# Enter your code here. Read input from STDIN. Print output to STDOUT
K = int(input())
Room = list(map(int, input().split()))

print((sum(set(Room)) * K - sum(Room)) // (K - 1))
