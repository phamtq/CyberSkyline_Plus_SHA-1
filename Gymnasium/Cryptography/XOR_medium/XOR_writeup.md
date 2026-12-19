# [Cyber Skyline Plus - Gymnasium] : XOR

## Challenge
The notorious hacker group, Liber8tion, has revealed a key within their communications. See if you can use the key below to unlock the ciphertext we also found.

`01101011 01100101 01111001`

_Q1 - 40 points_

`2*,K(,81Y>+5.$+%E.#$-K<6>E1*3<K)<*77.!Y8. F$7,)T[VM^`

## Summary

1. Convert the message to binary
2. Perform an XOR operation with the provided key.

## Status
**Complete!**

![Finished the challenge!](images/slayed.gif)

## Approach
To solve this challenge it's important to understanding what a simple XOR cipher does before we dip into some tool to decode it for us. 

Let's say you have a message like "`Hello`" and you wanted to encrypt it using the XOR cipher. "`Hello`" in binary is:

```
01001000 01100101 01101100 01101100 01101111
```

To perform the XOR encryption, we have to select a key. Let's have `B` be that key and it's binary value is `01000010`. 

With an XOR operation, when two bits are different from each other, then we get `TRUE` or `1`. Otherwise it you get `FALSE` or `0`. 

If we line up the message ("`Hello`") and the key ("`B`") we get:
```
01001000 01100101 01101100 01101100 01101111
01000010
```

So let's do an XOR operation on the first 8 bits with the key that's also 8 bits. 

```
01001000 01100101 01101100 01101100 01101111
01000010
--------
00001010
```

That `00001010` is the result of the XOR operation. If we apply the key in binary form to the remaining bits we get:

```
01001000 01100101 01101100 01101100 01101111
01000010 01000010 01000010 01000010 01000010
--------------------------------------------
00001010 00100111 00101110 00101110 00101101
```

If we were to take that result (`00001010 00100111 00101110 00101110 00101101`) and convert it to ASCII values, we get `'..-`. 

If the key is longer, then you do the same repetition until you reach the last bit of the original message.

To convert it back to the original message, we perform another XOR operation:

```
01001000 01100101 01101100 01101100 01101111     -- Original Msg
01000010 01000010 01000010 01000010 01000010     -- Key repeated
--------------------------------------------
00001010 00100111 00101110 00101110 00101101     -- XOR Msg Result
01000010 01000010 01000010 01000010 01000010     -- Key repeated
--------------------------------------------
01001000 01100101 01101100 01101100 01101111     -- Original Msg
```

We for our challenge, we going to take the encrypted message of `2*,K(,81Y>+5.$+%E.#$-K<6>E1*3<K)<*77.!Y8. F$7,)T[VM^`, convert it to binary, and apply the key to get the message back. The key provided for the challenge is `01101011 01100101 01111001` (which translates to `key` in ASCII). 

There are tools online that performs these steps for you. The site we've been using for other Cryptography challenges, [decode.fr](https://www.dcode.fr/xor-cipher), will allow us to do it. 

If we enter our encrypted message and the key, we get `YOU MUST UNLEARN WHAT YOU HAVE LEARNED SKY-ANGL-0345` as the original message which is what the answer to the challenge is. 

## Lessons
- Learning about the XOR operation

- How the XOR operation is used to encrypt and decrypt information.

In terms of cybersecurity, some more advanced types of encryption relies on the XOR operation as a part of its steps. Additionally, the repeated key method is subject to [frequency analysis](https://en.wikipedia.org/wiki/Frequency_analysis). So much so that there are tools to brute force the key. 