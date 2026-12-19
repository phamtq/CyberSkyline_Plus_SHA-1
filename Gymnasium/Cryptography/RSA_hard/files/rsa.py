from primePy import primes
from egcd import egcd
import math

def rsa_decode(n: int, e: int, cipher_text: list):
    p: int = 0
    q: int = 0
    p, q = primes.factors(n)
    #print(f"p: {p}, q: {q}")

    eulers: int  = (p - 1) * (q - 1)
    #print(f"Euler Totient: {eulers}")
    
    if math.gcd(e, eulers) != 1:
        print("Euler Totient or e value incorrect!\n")
    
    g, d, y = egcd(e, eulers)
    if d < 0:
        d = d % eulers
    print(f"GCD: {g}, Decryption Exponent: {d}, Y value: {y}")

    # Decryption
    for character in cipher_text:
        mValue = character ** d % n
        print(chr(mValue), end=" ")
        print()

def main():
    print("--- Weak keys RSA cracker ---")
    n: int = int(input("Enter n: "))
    e: int = int(input("Enter e: "))

    listOfMs: list = []

    cont: bool = True

    while(cont):
        cipher_input = int(input("Enter M (stop with 9999): "))
        listOfMs.append(cipher_input)
        if cipher_input == 9999:
            cont = False
           
    print("Cracking message...")
    rsa_decode(n, e, listOfMs)


if __name__ == "__main__":
    main()


