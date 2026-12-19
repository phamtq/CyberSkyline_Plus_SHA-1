# [Cyber Skyline Plus - Gymnasium] : Shift

## Challenge
Our analysts have obtained password dumps storing hacker passwords. It seems to be using a pretty simple encryption scheme, see if you can crack them.

_Q1 - 10 points_

iveghny ynxr

## Summary

1. Determine what kind of shift cipher is being used.
2. Use an online decryptor to find the answer.

## Status
**Complete!**

![Finished the challenge!](images/slayed.gif)

## Approach
With some of the challenges, you get a bit of a clue on how to solve it from the title. In this case "Shift" may refer to some kind of encoding or encryption. Doing a web search shows us that a popular one is a Caesar cipher. Instead of doing it by hand, let's see if there are tools online to decode this.

And indeed there is! The site [decode.fr](https://www.dcode.fr/caesar-cipher) can even brute force the solution by trying out different number of shifts. All we have to do is take a look and see which ones are readable in English.

![Results from decode.fr](images/decode.fr_result.png)

The top result, `virtual lake` is definitely a readable English work or phrase. Putting that in for the answer gets us the points.

## Lessons
More than just a lesson on how to decrypt a Caesar cipher, I think the other lesson to learn is that an "offensive" approach to a problem might have you figuring out how much time and effort (or compute) it would take to try and solve a problem like this. 

In our case, there are only 26 characters in the English alphabet. So at most there are 25 shifts (26 means A = A) and that's a small enough number of "keys" that we could brute force it or have a computer do it. 