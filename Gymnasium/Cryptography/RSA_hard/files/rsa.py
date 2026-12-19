from primePy import primes
import math

def rsa_decode(n: int, e: int, cipher_text: list):
    p: int = 0
    q: int = 0
    p, q = primes.factors(n)
    eulers: int  = (p - 1) * (q - 1)
    if math.gcd(e, eulers) != 1:
        print("Euler Totient or e value incorrect!\n")
    d: float = (1 % eulers) / e

    # Decryption
    for character in cipher_text:
        mValue = character ** d % n
        print(mValue)

def main():
    print("--- Weak keys RSA cracker ---")
    n: int = int(input("Enter n: "))
    e: int = int(input("Enter e: "))

    listOfMs: list = []

    cont: bool = True

    while(cont):
        cipher_input = int(input("Enter M (stop with blank): "))
        listOfMs.append(cipher_input)
        if cipher_input == 9999:
            cont = False
           
    print("Cracking message...")
    rsa_decode(n, e, listOfMs)


if __name__ == "__main__":
    main()


