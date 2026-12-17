# [Cyber Skyline Plus - Gymnasium] : SSL

## Challenge
Solve the following questions about the Cyber Skyline SSL certificate.

_Note:_ if you see references to "BitDefender" in the process of solving this challenge, that means your BitDefender software is intercepting your SSL/TLS connection and will produce incorrect results.

_Q1 - 15 points_

Who is the issuer for Cyber Skyline's SSL certificate?
	
_Q2 - 15 points_

How many bits long is the SSL key??
	
_Q3 - 15 points_

How many certificates are in the certificate chain?

## Status
**Completed!**

![Super Mario RPG defeated enemy](images/slayed.gif)

## Summary
1.  Use your web browser's certificate details feature to gather the required OSINT information.

## Approach
**Q1** _Who is the issuer for Cyber Skyline's SSL certificate?_

Luckily, the answer to this and the following challenges can be obtained through the web browser itself without having to visit a specific site.

In these screenshots, I'm using Firefox so for other browser the steps may be similar. To obtain the information needed, click on the shield with a check-mark, then `Connection secure`, followed by `More Site Information`, and finally `View Certificate`.

![Step 01 in Firefox to get the info](images/firefox_SSL_screenshot01.png)

![Step 02 in Firefox to get the info](images/firefox_SSL_screenshot02.png)

![Step 03 in Firefox to get the info](images/firefox_SSL_screenshot03.png)

![Step 04 in Firefox to get the info](images/firefox_SSL_screenshot04.png)

Under the heading of `Issuer Name` it shows the company `Sectigo Limited` as the answer for Q1.

**Q2** _How many bits long is the SSL key?_

Lower down on the page under the `Public Key Info` heading, we see that the SSL key is `2048` bits which is our answer.

**Q3** _How many certificates are in the certificate chain?_

Looking at the tabs we can there are `3` certificates in the chain. 

## Lessons
- Learning the kind of information your browser sees when working with SSL certs.
- How to read some of the information contained in them.

From a cybersecurity perspective, you could look under the `Subject Alt Names` heading and see what subdomains are attached to it. Let's say there was one that had `admin.` or `staging.`. This would add to the information you're collecting for OSINT and potential targets that you might not find listed anywhere. 

