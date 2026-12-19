# [Cyber Skyline Plus - Gymnasium] : OWASP

## Challenge
We need to verify that you can look up information about OWASP as it's critical to your mission. See what you can find out about the Open Worldwide Application Security Project using their website.

_Q1 - 5 points_

OWASP A07:2025 was renamed in the OWASP Top Ten 2025 update. What was the prior name? 
	
_Q2 - 10 points_

In 2014, what month and day did nominations for the 'WASPY' awards close? (be sure to include '2014' as the year)
	
_Q3 - 20 points_

In 2014, a LAB Project Code Analysis Report was published to the website. What is the name of the first project on the list that is designated as "Off Track"?

_Q4 - 25 points_

Who is this presentation attributed to?: `OWASPAppSec2006Seattle SecurityPCI.pdf` Format: Firstname Lastname

## Status
**Pending...**

![Still working on it](images/pending.gif)

## Summary
1.  

## Approach
**Q1** _OWASP A07:2025 was renamed in the OWASP Top Ten 2025 update. What was the prior name?_

This challenge involves utilizing some Google-ing skills (Google-Fu) and some creative thinking. Doing some standard web searches show that `AXX` (eg: `A07`), are basically entries on a Top 10 list.

Since the A07 entry for the Top 10 list was renamed to something new, it makes sense to search for what the name of the A07 entry for the previous year and see if we get anything. A web search of `OWASP A07 "2024"` shows us that it was renamed from `Identification and Authentication Failures` to `Authentication Failures`. So popping in `Identification and Authentication Failures` tells us we're correct.

**Q2** _In 2014, what month and day did nominations for the 'WASPY' awards close? (be sure to include '2014' as the year)_

Doing another web search for `OWASP WASPY award 2014 "deadline to submit"` brought up a lot of pages but the most interesting one that contained information was from a [Blogspot site](https://owasp.blogspot.com/2015/07/waspy-awards-deadline.html). This one is for the 2015 award but what if we change the address to give us the posts for 2014?

Replacing the web address with `https://owasp.blogspot.com/2014/` gives us this jumble:

![A jumbled BlogSpot page](images/blogspot_page.png)

Since the announcement for the deadline was in July, we should check that month and the months around it to see if there's another one. An indeed, there's a post that looks like what we're looking for in June 2014.

![A jumbled BlogSpot page](images/blogspot_page_02.png)

If we enter the date of `2014-06-30`, we learn that it's the correct answer for Q2. 

## Lessons
 
- Some OSINT challenges might require that you visit really pages that are buried deep in the results of a web search. 

