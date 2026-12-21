# [Cyber Skyline Plus - Gymnasium] : RSA

## Challenge
Our analysts have obtained several artifacts from a message that was encrypted with RSA. We need you to decrypt the message and figure out what the hackers are up to.

_Q1 - 15 points_
What is the value of p (the smaller prime)?

_Q2 - 15 points_
What is the value of q (the larger prime)?

_Q3 - 25 points_
What is the plaintext of the encrypted message?

## Summary

1. Calculate the values of `p` and `q` by doing prime factorization.
2. Calculate the value of `d`, the decryption exponent using the formula `(e * d) mod phi(n)`.
3. Decryption the message, `c` using the calculated components. 

## Status
**Complete!**

![Finished the challenge!](images/slayed.gif)

## Approach
This one's a really fun one to tackle! To complete this challenge, we'll need to learn a little bit about the RSA encryption algorithm. A good site that helps explain a lot of the math and steps is from [Crypto Tool](https://www.cryptool.org/en/cto/rsa-step-by-step/).

**Q1** _What is the value of p (the smaller prime)?_
**Q2** _What is the value of q (the larger prime)?_

The challenge gives us a few numbers to work with. One of them is `n` (called the RSA module) which the result of multiplying two prime numbers `p` and `q`. In order to find them, we can do some [prime factorization](https://en.wikipedia.org/wiki/Integer_factorization) with `n` (`1079`). 

Using a tool like [Wolfram Alpha](https://www.wolframalpha.com/), we can find these values easily. We're given the value of `13` and `83` for `p` and `q`, respectively, which is what we're asked to find for Q1 and Q2. 

**Q3** _What is the plaintext of the encrypted message?_

Our goal for the the question is to find out the decryption exponent which we'll call `d` in order to decrypt the message we're given (`c`). 

To do that we need to find [Euler Totient / Phi Function](https://en.wikipedia.org/wiki/Euler%27s_totient_function) which can be found by calculating the result of the function `(p - 1) * (q - 1)`. That should give us a result of `984`.

Now we're given the encryption exponent, `e`, we can go ahead and try to find out what `d` is. Mathematically, `d` needs to be the [multiplicative inverse](https://en.wikipedia.org/wiki/Multiplicative_inverse) to `e` and fulfill this formula: `(e * d) mod 984 = 1`. 

Maybe you're like me and your math skills aren't enough for you to solve the formula above. No problem! We can use Python to figure it out for us in addition to automating the decryption of the message, `c`. 

Like a lot things in Python, there's a library for that. In our particular case we can use the `egcd` one and that will give us a tuple containing `d` (along with the GCD, `g` and some value `y` that we won't need for this program). 

Here is the code for the Python program that solves this question for us including the Q1 and Q2 stuff:
```python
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
        cipher_input = int(input("Enter c (stop with 9999): "))
        listOfMs.append(cipher_input)
        if cipher_input == 9999:
            cont = False
           
    print("Cracking message...")
    rsa_decode(n, e, listOfMs)


if __name__ == "__main__":
    main()

```
[Download Link...](files/rsa.py)

Running it gives us:
```bash
$ python3 rsa.py 
--- Weak keys RSA cracker ---
Enter n: 1079
Enter e: 43
Enter c (stop with 9999): 996
Enter c (stop with 9999): 894
Enter c (stop with 9999): 379
Enter c (stop with 9999): 631
Enter c (stop with 9999): 894 
Enter c (stop with 9999): 82
Enter c (stop with 9999): 379
Enter c (stop with 9999): 852
Enter c (stop with 9999): 631
Enter c (stop with 9999): 677
Enter c (stop with 9999): 677
Enter c (stop with 9999): 194
Enter c (stop with 9999): 893
Enter c (stop with 9999): 9999
Cracking message...
GCD: 1, Decryption Exponent: 595, Y value: 17
S 
K 
Y 
- 
K 
R 
Y 
G 
- 
5 
5 
3 
0
```

And that gets us the flag (`SKY-KRYG-5530`) for Q3.

## Lessons
- How a bit of the RSA encryption (or mainly decryption in our case) works.
- How to utilize publically available Python libraries to more quickly solve challenges.

From a cybersecurity perspective, the RSA algorithm requires that the primes (`p` and `q`) need to be sufficiently large in order to make it difficult for a computer to calcute the prime factorization given whatever the fastest method currently is in the field of mathematics. In our challenge, `n` was only a length of 11 bits!

Related to this matter is the lesson of not trying to "roll your own" crypto if you're not absolutely sure you know what you're doing. Any poor implementation may result easily decrypted information with the _appearance_ of strong security. 
