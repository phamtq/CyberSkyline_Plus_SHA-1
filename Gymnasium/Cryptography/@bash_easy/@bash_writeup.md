# [Cyber Skyline Plus - Gymnasium] : @bash

## Challenge
Our analysts have obtained password dumps storing hacker passwords. See if you can crack them.

_Q1 - 25 points_

hzuvob lyerlfh xzev

## Summary

1. Determine what kind of shift cipher is being used.
2. Use an online decryptor to find the answer.

## Status
**Complete!**

![Finished the challenge!](images/slayed.gif)

## Approach
Using our strategy from the [Shift](../Shift_easy/Shift_writeup.md) challenge, let's see what kind of encryption or encoding is called "at bash". A web search tell us there is! Additionally, decode.fr has a tool for that too.

![Solution to an atbash cipher](images/atbash_output.png)

That gives us the answer of `safely obvious cave`.

## Lessons
Again, this type of cipher runs into the same problem at the [Shift](../Shift_easy/Shift_writeup.md) challenge. The number of keys are limited and can be brute forced.