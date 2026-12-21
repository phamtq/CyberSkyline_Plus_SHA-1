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

1. 

## Status
**Complete!**

![Finished the challenge!](images/slayed.gif)

## Approach
This one's a really fun one to tackle! To complete this challenge, we'll need to learn a little bit about the RSA encryption algorithm. 

**Q1** _What is the value of p (the smaller prime)?_
**Q2** _What is the value of q (the larger prime)?_

The challenge gives us a few numbers to work with. One of them is `n` which the result of multiplying two prime numbers `p` and `q`. In order to find them, we can do some [prime factorization](https://en.wikipedia.org/wiki/Integer_factorization) with `n` (`1079`). 

Using a tool like [Wolfram Alpha](https://www.wolframalpha.com/), we can find these values easily. We're given the value of `13` and `83` for `p` and `q`, respectively which is what we're asked to find for Q1 and Q2. 




## Lessons
