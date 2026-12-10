import random

def isPrime(num):
    if num < 2:
        return False
    for i in range(2,int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def get_random_prime(start, end):
    while True:
        num = random.randint(start, end)
        if isPrime(num):
            return num

def factors(num):
    listFactors = []

    for i in range(1, int(num ** 0.5) + 1):
        if num % i == 0:
            listFactors.append(i)
            listFactors.append(num // i)
    listFactors = sorted(list(set(listFactors)))

    return listFactors

def get_random_E(T):
    while True:
        E = get_random_prime(100000, T - 1)
        for i in factors(T):
            if i != E:
               return E
def gen_P_Q_N_T_E_D():
    while True:
        P = get_random_prime(1000, 10000)
        Q = get_random_prime(1000, 10000)

        if P != Q:
            break

    N = P * Q
    T = (P-1) * (Q-1)

    E = get_random_E(T)
    D = pow(E, -1, T)

    return {"P" : P,"Q" : Q,"N" : N,"T" : T,"E" : E,"D" : D}

def encrypt(message, keys):
    message_bytes = message.encode("utf-8")

    cipher = []

    for byte in message_bytes:
        cipher.append(pow(byte, keys["E"], keys["N"]))

    return cipher

def decrypt(cipher, keys):
    message = []

    for byte in cipher:
        message.append(pow(byte, keys["D"], keys["N"]))

    message_bytes = bytes(message)

    return message_bytes.decode("utf-8")