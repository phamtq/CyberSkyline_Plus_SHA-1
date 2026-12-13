# [Cyber Skyline Plus - Gymnasium] : Custom File Format

## Challenge
We need to analyze a custom log format that we use to monitor data transfers on a secure network. Unfortunately, the parser was not committed to our code repository, but we do have a copy of the file format spec. See if you can use it and help us answer questions about the log file. Provide all date/timestamps as UTC.

_Q1 - 10 points_
What is the hostname of the server?
	
_Q2 - 10 points_
What is the plaintext flag in the log file?
	
_Q3 - 10 points_
On what date was the file created (in UTC)?
	
_Q4 - 10 points_
How many entries are in the log file?
	
_Q5 - 10 points_
How many total transferred bytes were recorded in the log?
	
_Q6 - 10 points_
How many unique IP addresses (both senders and receivers) are recorded?
	
_Q7 - 10 points_
Which IP address sent the most amount of data?
	
_Q8 - 10 points_
How many total bytes were sent by the above IP address that sent the most amount of data?
	
_Q9 - 20 points_
What was the busiest day (day with the most bytes transferred)? (Answer format is yyyy-mm-dd)

[Download File](files/Custom.File.Format.sky)
[Download File Format Info](files/file.format.md)

## Status
**Complete!**

![Finished! This one took awhile](images/slayed.gif)

## Summary
1. Use a hex editor to view the binary log file
2. Use the custom file specification to figure out which chunk(s) of bytes contain a particular field.
3. Write a program to extract each of the entries from the binary file.
4. Use supplemental programs such as spreadsheets to solve the challenge.

## Approach
We're given a log file and a description of it's format for this challenge. We can start out by seeing what's in the file like we have with other Log Analysis challenges.

```bash
$ cat file.format.md
... a bunch of unreadable information ...
```

Given that it's likely a binary file, let's see if the `file` command can determine if it's actually a custom file or one based off another.

```bash
$ file Custom.File.Format.sky 
Custom.File.Format.sky: data
```

So it looks like we're going to have to dig into the file format information in order to complete this challenge. 

**Q1** _What is the hostname of the server?_

According to the file format specification, `hostname` information is contained in the 5th set of bytes of the header which beings at `0` (offset `0`). Using a program like `xxd`, a creation and analysis program for hexadecimal dump, we can see what the values are for the `hostname` field.

```bash
$ xxd Custom.File.Format.sky
00000000: 9153 4b59 0d0a 1a0a 015a 9a2b d000 0000  .SKY.....Z.+....
00000010: 0e73 6b79 2d73 6572 7665 722d 3731 3100  .sky-server-711.
00000020: 0000 1455 3074 5a4c 5642 4255 6c4d 744e  ...U0tZLVBBUlMtN
00000030: 7a4d 794e 513d 3d00 0000 a232 c7cc b7e5  zMyNQ==....2....
00000040: d415 d45a 9a44 f500 0006 c3e0 3a07 88e5  ...Z.D......:...
00000050: d415 d45a 9a7a bb00 0007 87f7 cd50 17b8  ...Z.z.......P..
00000060: ee00 205a 9a92 0b00 001d 858f 6e23 f0af  .. Z........n#..
00000070: 8634 715a 9ab6 6b00 0001 f6f7 cd50 174d  .4qZ..k......P.M
00000080: ff25 3c5a 9acc 0800 0000 d0af 8634 714d  .%<Z.........4qM
00000090: ff25 3c5a 9ad5 7c00 0013 ef58 ab65 efb1  .%<Z..|....X.e..
...
```

The magic bytes, which are the first few bytes of a file that help the system determine what file type a file is, are the first 8 bytes of the file. 

As a review, each character of a hex digit is 4 bits (a nibble) because digits can be between `0` through `F` or 0 through 15 (for 16 total digits). So if we look at this chart we can see that you can represent any number from 0 to 15 with 4 bits:

_ _ _ _
8 4 2 1

For example, if a hex value was `f` then it would be 15 and 15 can be represented by 1111 by adding up the numbers under the lines that have a 1 above the line (8+4+2+1). 

Given that, if we look at the first 8 bytes (64 bits or 16 hex digits) for the magic bytes, we get `9153 4b59 0d0a 1a0a` which matches what the spec tells us.

The `Version` is a single byte (8 bits or 2 hex digits) so it's `01`. 

With the `Creation Timestamp` the spec says that it "is a 32-bit Unix Timestamp, or 4 bytes".  Therefore the next few bytes we get `5a 9a2b d0`. 

The `Hostname Length` field is next and tells us how long the `hostname` is. According to the file format spec, it's a single 	`int` value and that `int` values are 32 bits, 4 bytes, or 8 hex digits). That gives us `00 0000 0e` which translates to a size of 14. It's important to note that we're working with Big-Endian notation. That's why there's a lot of zeros before we get the `e`.

The `Hostname` is the next 14 bytes because each ASCII character is 1 byte. So the hex values of `73 6b79 2d73 6572 7665 722d 3731 31` results in `sky-server-711` which is confirmed by the output of `xxd`. 

```bash
00000000: 9153 4b59 0d0a 1a0a 015a 9a2b d000 0000  .SKY.....Z.+....
00000010: 0e73 6b79 2d73 6572 7665 722d 3731 3100  .sky-server-711.
```

And when we pop `sky-server-711` in for the answer we see that's the correct answer.

**Q2** _What is the plaintext flag in the log file?_

The next field is `Flag Length` which is `00 0000 14` which translate to `20` in decimal. 

So we need the next 20 bytes for the value for the `Flag` field. That's going to be `55 3074 5a4c 5642 4255 6c4d 744e 7a4d 794e 513d 3d`. When we convert that to ASCII values we get `U0tZLVBBUlMtNzMyNQ==`. That looks like a base64 encoding which, when translated, becomes `SKY-PARS-7325` which matches what the format of the flag is. And indeed, putting that in for the answers tells us we're correct!

**Q3** _On what date was the file created (in UTC)?_

We figured out what the hex values of this field previously in Q1 which was `5a 9a2b d0`. Translating this into an integer gives us `1520053200`. Using a Epoch & Unix timestamp conversion tool we get the date of `03-03-2018` which is the answer to this question.

**Q4** _How many entries are in the log file?_

The next field after `Flag` is `Number of entries` which is an integer (4 bytes, 8 hex digits). This gives us this series of hex values `00 0000 a2`. Translating that into an integer gives us `162` entries which is the correct answer.

**Q5** _How many total transferred bytes were recorded in the log?_

The field `Bytes Transferred` is the very last field for the body so one way to approach this is to just count the number of bytes are used up by the other remaining fields (`Source IP`, `Destination IP`, etc...) and multiple it by the number of entries to get to the next `Bytes Transferred` field.

But given that the remaining questions ask for things that can be handled with tools like `grep`, `wc`, etc... to extract information we should write a program. Since Python allows us to quickly prototype a solution, we'll use that. 

One thing you'll encounter is the value for the `Source IP/Destination IP` fields. Typically it's expressed in dotted-decimal notation like `192.168.1.1` but we're given it as an integer. A quick web search shows that it can also be shown as a decimal IP, typically for storage in databases.

### Decimal to IP Address Method
There's a Python library to convert it (of course there is) but it's worth learning to do it by hand. A little background before we get started.

Each octet is a base-256 number just like a digit is a base-10 in your everyday numbers. To get the first digit, in say `4321`, you divide by `1000` and drop the reminder to get the first digit in `4321`. Likewise you divide the the first octet by `16777216` because `256 x 256 x 256` (or `256^3`) covers that octet. The next octet is divided by `256^2`, then `256^1` (or just `256`, and lastly `256^0` (or `1`). So using our actual values for the first `Source IP` address, we do these steps:

1. Take your integer (`851954871`) and divide by `16777216`. That gives us `50` and a remainder of `13094071`. So the first octet is `50.xxx.xxx.xxx`.
2. Then we take the remainder, `13094071`, and divide by `65536` (or `256^2`) and that gives us `199` and a remainder of `52407`. Our next octet is `199` giving us thus far `50.199.xxx.xxx`.
3. Like before we take the remainder `52407` and divide by `256` (or `256^1` or just `256`) and that gives us `204` with a remainder of `183`. 
4. Since this last remainder if just the final octet (because `256^0` is `1`), we now have our final IP address form `50.199.203.183`.

### Python Program
Here's the [link](files/challenge.py) to the Python program that displays the log contents. Now that we have that working, we can use the other Linux tools to get the information we need.

**Q5** _How many total transferred bytes were recorded in the log?_

Let's run the program and output the results to a file (ex: `output.txt`). Then we'll modify it in something like `vim` or `emacs` to remove the stuff before the log entries so that we have 162 entries. That'll potentially make it easier to answer the other challenge questions.

Using `awk` or `cut` we can display the last column of the file which has the `Bytes Transferred` field. 

```bash 
$ awk '{print $4}' output.txt
```

And the output of that can be cut and paste into a spreadsheet like Excel or Google Sheets to total it up. You don't always have to use command line tools. Sometimes a GUI is nice too. Doing that gives us `811167` bytes which is the answer to Q5.

**Q6** _How many unique IP addresses (both senders and receivers) are recorded?_

Again, by using `awk` we can pipe the result of the first column into other Linux tools to give us an answer:

```bash
$ awk '{print $1}' output.txt | sort | uniq -c | sort -n | wc -l
13
```

And just to double check, let's see if we get the same answer if we use the second column (`Destination IP`):

```bash
$ awk '{print $2}' output.txt | sort | uniq -c | sort -n | wc -l
13
```

And we do! So popping that answer in tell's use we're correct.

**Q7** _Which IP address sent the most amount of data?_

With this one we have to be careful. We can't just `awk` the last column and pipe that info into `sort -n`. That just gets us the _entry_ with the most data sent and not necessarily the IP that sent the most data. 

There's a programmatic way to solve this but that might take longer than just using some well selected Linux commands and a spreadsheet. Here's one way to do it:

```bash
$ awk '{print $1}' output.txt | sort | uniq -c | sort -n
      4 184.238.0.32
      7 50.199.204.183
      7 77.255.37.60
      8 177.132.224.221
     10 171.233.106.117
     11 143.110.35.240
     11 224.58.7.136
     12 175.134.52.113
     13 88.171.101.239
     15 23.101.47.99
     16 137.216.107.80
     17 247.205.80.23
     31 229.212.21.212
```

Now there's nothing to say that the `Source IP` with the most entries must also have the most amount of data sent but it's a good start. We just have to be a big more strategic about it. 

Looking at the `Bytes Transferred` column we can see that none of the values exceed `9999`. If the total amount of bytes transferred for `229.212.21.212` is less than the maximum number of entries for a `Source IP` times `9999`, then we have to run the numbers in the spreadsheet because it might beat the total `Bytes Transferred` for `Source IP` with 31 entries despite having less entries. We can stop running the numbers when that's no longer true.

So, let's start by seeing that the threshold number is:

```bash
$ awk '{print $1, $4}' output.txt | grep 229.212.21.212 | awk '{print $2}'
```

That gives us `145,048` for `229.212.21.212`. Every other `Source IP` after that has a total larger than `145,048` after doing the `9999 x number of entries` calculation needs to go to the spreadsheet for totaling. 

That gives us:

- 9999 x 17 = 169,983
 
- 9999 x 16 = 159,984

- 9999 x 15 = 149,985

- 9999 x 13 = 129,987

Therefore we only have to check as far as the `Bytes Transferred` for `23.101.47.99` because the one after is only `129,987` while our guess of what's the biggest is `145,048`.

Running the numbers gives us `89,048.00` for `247.205.80.23`; `88,981.00` for `137.216.107.80`; `52,181.00` for `23.101.47.99`. That shows none of the other `Source IP` addresses transferred more than `229.212.21.212` with `145,048` bytes transferred. So the answer for Q7 is `229.212.21.212`.

**Q8** _How many total bytes were sent by the above IP address that sent the most amount of data?_

That's easy because we already solved for that while solving for Q7! It's `145,048`.

**Q9** _What was the busiest day (day with the most bytes transferred)? (Answer format is yyyy-mm-dd)_

We can't use the method we did for Q7 because that would mean we'd have to check all the way down to `2018-03-16` with it's 5 entries.

Let's use our friend the spreadsheet to make this really easy. We're going to use something called a pivot table to solve this challenge. 

How you do it depends on your specific spreadsheet program but in Google Sheets, you select `Insert | Pivot table`
and select the columns containing the dates and the `Bytes Transferred`. Then you click the `Add` button to the right of `Rows`. Finally, click on the `Add` button to the right of `Values` and table is generated for you that shows how much data transfer there is per day. 

From the table it looks like `2018-03-23` with `65,676` bytes transferred is the highest and indeed that's the answer for Q9. 

## Lessons
- How to read a binary file using `xxd` to obtain the HEX values.
- How to write a Python program that converts HEX to usable values
- How to convert Decimal IP Addresses to the IP address we're used to for IPv4. 
- How to strategize a little bit so you don't have to try a lot of values.
