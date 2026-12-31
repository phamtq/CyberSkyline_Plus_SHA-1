# [Cyber Skyline Plus - Gymnasium] : SSH

## Challenge
Analyze this ssh log file to answer the following questions.

_Q1 - 10 points_
What is the hostname of the ssh server that was compromised?
	
_Q2 - 15 points_
What was the first IP address to attack the server?
	
_Q3 - 15 points_
What was the second IP address to attack the server?
	
_Q4 - 15 points_
What was the third IP address to attack the server?
	
_Q5 - 20 points_
Which user was targeted in the attack?
	
_Q6 - 25 points_
From which IP address was the attacker able to successfully log in?

[Download File](files/auth.log)

## Status
**Complete!**

![Finished! This one took awhile](images/slayed.gif)

## Summary
1. Use `grep` to find the information needed.
2. Pipe the output of one Linux command into another to further sort the information you need. 

## Approach

Let's assume you haven't seen a log before and work from there. What you're presented here is a list of entries containing some kind of record. Looking at the first part of the line we can see something familar which is the date (October), the day (the 11th), and something that looks like the time. 

You could could make the guess, and rightfully so, that each line presents an event that occurred with some of them happening within less than a second because there are some entries with the exact same time. 

You might also notice that the information is arranged in somewhat neat columns or at least until you reach the `:`. Therefore you could make another assumption that each column represents a piece of information like you might find in a spreadsheet. 

And with that, we can start to answer the capture the flag challenges.

**Q1** _What is the hostname of the ssh server that was compromised?_

So what do the columns containing `myraptor` and `sshd[...]:` mean? Doing a quick web search we find that `sshd` refers to the SSH daemon which handles connections from users that want to connect to a computer. 

`myraptor` therefore might be the answer to Q1. But let's take a look at the rest of the log after the `:` to make sure we're not missing anything. 

Scrolling through the rest of the log we're given various "status" messages and a lot of IP addresses and ports. While one of these IP addresses might be the host, we're specifically asked for the hostname. So that can't be it. The other information looks like the username `harvey` and not a hostname. 

So we can make a pretty confident guess that `myraptor` is the hostname for this server and that's the answer they're looking for!

**Q2** _What was the first IP address to attack the server?_

Let's look at the server log more holistically and see what's going on. We have someone trying to access the account for the user named `harvey` and they're entering in the incorrect password. Additionally, they're trying to login from very different locations. While it's certainly possible for this person to login in from different IP addresses, the speed in which they're doing it (check the timestamp) makes that very unlikely. 

Using the `grep` Linux command line, we can see that the first IP address that tries to connect (and fail) is `169.139.243.218` and that's the answer for Q2:

```bash
$ grep "Connection from" auth.log 
Oct 11 10:12:24 myraptor sshd[29463]: Connection from 169.139.243.218 port 57273
Oct 11 10:12:27 myraptor sshd[29469]: Connection from 169.139.243.218 port 57274
Oct 11 10:13:03 myraptor sshd[29477]: Connection from 56.13.188.38 port 55319
Oct 11 10:13:15 myraptor sshd[29483]: Connection from 30.167.206.91 port 55320
Oct 11 10:13:18 myraptor sshd[29489]: Connection from 30.167.206.91 port 55321
...
```

**Q3** _What was the second IP address to attack the server?_

Using the same technique as Q2, we can see that `56.13.188.38` is the second IP address the attacker used.

**Q4** _What was the third IP address to attack the server?_

Ditto for this one. It gives us `30.167.206.91`.

**Q5** _Which user was targeted in the attack?_

As previously stated, the account of `harvey` was the target of the attack. 

**Q6** _From which IP address was the attacker able to successfully log in?_

A quick scroll to line `273` shows us that the IP address of the successfull connection is `30.167.206.91`. But let's say the entry was buried in a much bigger log file and with other, valid attempts and connections. What would we do then?

A quick web search for "sshd log succesful login" tells us that `sshd` writes to the log `Accepted password ...` when anyone successfully logs in. Using this information, we can us `grep` again to search for the lines containing `Accepted password` and pipe that into another `grep` for the IP addresses we suspect of being from the attacker.

## Lessons
- How to evaluate a log holistically to tell a story about what's going on.
- Using `grep` to remove all the extra information and allow us to focus on finding the information we need.

From a cybersecurity perspective, while there may be a lot of programs you use in the SOC that displays log information and run analysis on it, it's a good tool to have in your toolbelt just in case one of them is down or there's a pattern that's harder to pick up with the given rules. 
