# [Cyber Skyline Plus - Gymnasium] : PGP Lookup

## Challenge
Individuals use PGP to securely encrypt their emails, can you find out more about the following PGP keys?

_Q1 - 15 points_

What is the key fingerprint for `security@cpanel.net`?
	
_Q2 - 15 points_

What email address is associated with the key fingerprint `7A39A56B73D1E097D57435CFCDE2DE1DCB2077F2`?
	
_Q3 - 15 points_

On what date does the above key expire (in UTC)?

## Status
**Completed!**

![Super Mario RPG defeated enemy](images/slayed.gif)

## Summary
1.  Use a online keyserver to get the required information. Some show different information than others.
2. Alternatively, you can use the `gpg` command and its various options to get the required information.

## Approach
**Q1** _What is the key fingerprint for `security@cpanel.net`?_

Every public key for [asymmetric cryptography](https://en.wikipedia.org/wiki/Public-key_cryptography) has a unique "fingerprint" to identify it from another because there's no check to see if an email address is valid or belongs to another person during its creation.

Additionally, there needs to be a way for the public to obtain a copy of the public key in an automated way so that you don't have to manually download it from that person's website, git repo, etc...

That's where keyservers come into play. They house many people's public key and coordinate with other keyservers to maintain a database of that information. 

We're going to use the [OpenPGP keyserver](https://keys.openpgp.org/) for this challenge. When we enter in `security@cpanel.net` into the form we get:

![OpenPGP Keyserver Output](images/keyserver_output.png)

The part after the `/by-fingerprint/` is our key fingerprint `B6709B4CC6F42077F69841919521BEDCABD94DDF` and our answer to the challenge!

We can use the Linux command line to query the keyserver:

```bash
$ gpg --keyserver keys.openpgp.org --search-keys security@cpanel.net
gpg: data source: http://keys.openpgp.org:11371
(1)	cPanel Security Team <security@cpanel.net>
	  4096 bit RSA key 9521BEDCABD94DDF, created: 2013-02-25
Keys 1-1 of 1 for "security@cpanel.net".  Enter number(s), N)ext, or Q)uit > 1
gpg: /home/phamtq/.gnupg/trustdb.gpg: trustdb created
gpg: key 9521BEDCABD94DDF: public key "cPanel Security Team <security@cpanel.net>" imported
gpg: Total number processed: 1
gpg:               imported: 1
```

After importing the key into our own keyring, we can display the fingerprint:

```bash
$ gpg --list-public-keys
[keyboxd]
---------
pub   rsa4096 2013-02-25 [SC]
      B6709B4CC6F42077F69841919521BEDCABD94DDF
uid           [ unknown] cPanel Security Team <security@cpanel.net>
sub   rsa4096 2013-02-25 [E]
```

Remember to remove the key once you're done:

```bash
$ gpg --delete-key security@cpanel.net
gpg (GnuPG) 2.4.9; Copyright (C) 2025 g10 Code GmbH
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.


pub  rsa4096/9521BEDCABD94DDF 2013-02-25 cPanel Security Team <security@cpanel.net>

Delete this key from the keyring? (y/N) Y
```

**Q2** _What email address is associated with the key fingerprint `7A39A56B73D1E097D57435CFCDE2DE1DCB2077F2?`_

Using the Linux command line tool as before:

```bash
$ gpg --keyserver keys.openpgp.org --search-keys 7A39A56B73D1E097D57435CFCDE2DE1DCB2077F2
gpg: data source: http://keys.openpgp.org:11371
(1)	  4096 bit RSA key CDE2DE1DCB2077F2, created: 2023-09-26
Keys 1-1 of 1 for "7A39A56B73D1E097D57435CFCDE2DE1DCB2077F2".  Enter number(s), N)ext, or Q)uit > 1
gpg: key CDE2DE1DCB2077F2: new key but contains no user ID - skipped
gpg: Total number processed: 1
gpg:           w/o user IDs: 1
```

There's no email attached to this record so let's try another keyserver like the one Ubuntu provides to see if we can get the information we're looking for:

```bash
$ gpg --keyserver keyserver.ubuntu.com --search-keys 7A39A56B73D1E097D57435CFCDE2DE1DCB2077F2
gpg: data source: http://185.125.188.27:11371
(1)	Liber8tion Hx <hx@liber8tion.cityinthe.cloud>
	  4096 bit RSA key CDE2DE1DCB2077F2, created: 2023-09-26
Keys 1-1 of 1 for "7A39A56B73D1E097D57435CFCDE2DE1DCB2077F2".  Enter number(s), N)ext, or Q)uit > 1
gpg: key CDE2DE1DCB2077F2: public key "Liber8tion Hx <hx@liber8tion.cityinthe.cloud>" imported
gpg: Total number processed: 1
gpg:               imported: 1
```

And we get `hx@liber8tion.cityinthe.cloud`.

**Q3** _On what date does the above key expire (in UTC)?_

```bash
$ gpg --list-public-keys
[keyboxd]
---------exit
pub   rsa4096 2023-09-26 [SC] [expires: 2050-12-26]
      7A39A56B73D1E097D57435CFCDE2DE1DCB2077F2
uid           [ unknown] Liber8tion Hx <hx@liber8tion.cityinthe.cloud>
sub   rsa4096 2023-09-26 [E] [expires: 2050-12-26]
```

And there we have our expiration date, `2050-12-26`. Again, remember to remove the key from your keyring.

## Lessons

- What keyservers are and how they're used
- The command line tools you can use to gather information and a website you can use too.

From a cybersecurity perspective, you need to check the fingerprint of the key against a valid verified source or its signing by people you trust before accepting it. 

Additionally, there is work done at [evil32.com](https://evil32.com/) that demonstrates how quickly an attacker can produce a colliding 32-bit key id (short key ID) on a GPU so it's important you check the entire fingerprint and use a longer key ID. 
