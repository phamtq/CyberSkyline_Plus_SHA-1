# [Cyber Skyline Plus - Gymnasium] : WHOIS

## Challenge
Conduct open source intelligence data collection about cityinthe.cloud. Answer the following questions as they relate to the `cityinthe.cloud` domain.

_Q1 - 10 points_

Who is the registrar of this domain?
	
_Q2 - 10 points_

On what day was this domain first registered?
	
_Q3 - 10 points_

What is this domain's registry domain ID?
	
_Q4 - 10 points_

What is the Top-Level Domain (TLD) of this domain?
	
_Q5 - 10 points_

What organization manages the TLD used by cityinthe.cloud?

## Status
**Completed!**

![Super Mario RPG defeated enemy](images/slayed.gif)

## Summary
1. Use an online WHOIS service or `WHOIS` from the command line to see various domain information.
2. Perform a web search for other information asked. 

## Approach
**Q1** _Who is the registrar of this domain?_

The registrar of a domain is the company or organization that registers the domain on another behalf. For example, if you wanted to purchase `ilovectfs.com` you could go to a domain registrar such as GoDaddy and purchase it there. This is independent of any services attached to it like web hosting or email, for example. 

To find this information, you have two approaches. You can use any number of online WHOIS tools to find this information or you can use the `whois` command line tool in Linux like this and get the (truncated) results:

```bash
$ whois -h whois.iana.org cityinthe.cloud
 ...
Domain Name: cityinthe.cloud
Registry Domain ID: D15CD1AC4DEB54207A5048A69B9FC0558-ARI
Registrar WHOIS Server: whois.dynadot.com
Registrar URL: www.dynadot.com
Updated Date: 2025-02-16T22:19:22.070Z
Creation Date: 2016-02-16T18:23:14.904Z
Registry Expiry Date: 2027-02-16T18:23:14.904Z
Registrar: Dynadot, LLC
Registrar IANA ID: 472
Registrar Abuse Contact Email: info@dynadot.com
Registrar Abuse Contact Phone: +1.6502620100
Domain Status: clientTransferProhibited https://icann.org/epp#clientTransferProhibited
...
```

The `-h` shown specifies a host for the WHOIS information. If you were to not have it, it'll likely work (as of the day this is written) but give you a message like "**NOTICE** This WHOIS server is being retired". So it's good to learn how to select alternative ones especially if no records are shown for a particular server. 

In this record we can see that `Dynadot, LLC` is the registrar for this domain. 

**Q2** _On what day was this domain first registered?_

We also see from the record that it was registered on `2016-02-16`.

**Q3** _What is this domain's registry domain ID?_

Looking at the output we see that the answer is `D15CD1AC4DEB54207A5048A69B9FC0558-ARI`

**Q4** _What is the Top-Level Domain (TLD) of this domain?_

Top-Level Domains (TLDs) are the `.com` or `.net` parts of the domain name that we're used to hearing. There are plenty of new ones that are being added frequently such as `.free`. In this case the TLD is `.cloud`.

**Q5** _What organization manages the TLD used by cityinthe.cloud?_

For this, we're going to have to do a web search. Luckily there is this [Wikipedia](https://en.wikipedia.org/wiki/.cloud) entry. It tells us that `Aruba PEC SpA` manages that TLD.

## Lessons
While much of this information might be found using AI, the lesson here is learning what a registrar is and how to use the `WHOIS` command to find this information.

From a cybersecurity perspective, this challenge displays some skills you can use to do some reconnaissance on some target(s) or learn what kind of information is publicly available that might be used on an attack (even a social engineering one).
