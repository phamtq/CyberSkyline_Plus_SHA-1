# [Cyber Skyline Plus - Gymnasium] : Strings

## Challenge
The hackers have hidden a message in this image. Find out what it is.

![Strings Challenge Image - Leaves](files/Steg1.jpg)
[Download image...](files/Steg1.jpg)

_Q1 - 35 points_
What is the hidden flag in the image?

## Summary

1. Use the `strings` command or an online tool to extract the text in the image file. 

## Status
**Complete!**

![Finished the challenge!](images/slayed.gif)

## Approach

**Q1** _What is the hidden flag in the image?_

With this challenge, we trying to figure out the flag hidden in the image above. One of the first things to try as a quick, lower approach is to run the Linux command `strings` on the image. In fact, it's such a good first approach you could try it with other files too in order to get the flag quickly.

Since we know what the format of the flag is (`SKY-LLLL-NNNN`), we can utilize another Linux command line tools, `grep` in order to just give us the lines with the part of the flag that's constant through many challenges.

```bash
$ strings Steg1.jpg | grep SKY
SKY-TVJI-2063
```

And that nets us the flag, `SKY-TVJI-2063`!

## Lessons
- Learn how to use the `strings` and `grep` command. 

In terms of cybersecurity, some files have these strings that help you figure out what it does or how it works. For example, if someone's program was accidently compiled with `-g` in `gcc` then you might get function names that describe what's going on with a program.