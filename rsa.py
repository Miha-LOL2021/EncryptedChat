import math
import secrets


RAND = secrets.SystemRandom()
PRIME_MIN = 10**12
PRIME_MAX = 10**14


def is_prime(number):
    for factor in range(2, math.isqrt(number) + 1):
        if number % factor == 0:
            return False
    return True


def generate_prime(start, end):
    while True:
        number = RAND.randint(start, end)
        if is_prime(number):
            return number


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def generate_keys():
    while True:
        p = generate_prime(PRIME_MIN, PRIME_MAX)
        q = generate_prime(PRIME_MIN, PRIME_MAX)
        if p != q:
            totient = (p - 1) * (q - 1)
            e = generate_prime(PRIME_MIN, PRIME_MAX)
            if gcd(e, totient) != 1:
                continue
            n = p * q
            d = pow(e, -1, totient)
            return (e, n), (d, n)


def encrypt(message, public_key):
    e, n = public_key
    return [pow(byte, e, n) for byte in message.encode("utf-8")]


def decrypt(cipher, private_key):
    d, n = private_key
    return bytes(pow(number, d, n) for number in cipher).decode("utf-8")
