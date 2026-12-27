if __name__ == '__main__':
    n = int(input())
    nums = list(map(int, input().split()))

    x = 0x345678
    mult = 1000003

    length = n

    for y in nums:
        length -= 1
        x = (x ^ y) * mult
        mult += 82520 + length + length

        # 64-bit signed integer behavior
        x &= (1 << 64) - 1
        if x >= (1 << 63):
            x -= (1 << 64)

    x += 97531

    if x == -1:
        x = -2

    print(x)
