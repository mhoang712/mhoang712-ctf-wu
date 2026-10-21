# Problem

Hi, intrepid investigator! 📄🔍 You've stumbled upon a peculiar PDF filled with what seems like nothing more than garbled nonsense. But beware! Not everything is as it appears. Amidst the chaos lies a hidden treasure—an elusive flag waiting to be uncovered. Find the PDF file here [Hidden Confidential Document](confidential.pdf)
and uncover the flag within the metadata.

- Category: Forensics
- Level: Easy

# Write up

Getting started.

First, I used Word to export `.pdf` back to `.docx` so that i can uncover what behind dark highlight. 

Well, it is just another *lorem iplum...* and *No flag here. Nice try though!*.

At this point, i was quietly desperated. I was looking up on [pdf file structure](https://mapsoft.com/posts/pdf-structure.html), and finding some stegano ways to hide info in a pdf file. 

Then i found these write up about a pdf file problem.
[https://ctftime.org/writeup/37014](https://ctftime.org/writeup/37014)

It's interesting that there is a `pdf-parser` tool that can parse sth in a pdf file. But in my case, there is no embedded file :( 

Damn so sad, but when i continued read the wu, i saw him catch a text that looks like mine. Oh i knew that i had to try more types of encryption.

```Bash
$ pdfinfo confidential.pdf
Author:          YWNhZGVteXtwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV8zY2M3Y2VhOX0=
Producer:        PyPDF2
Custom Metadata: no
Metadata Stream: no
Tagged:          no
UserProperties:  no
Suspects:        no
Form:            none
JavaScript:      no
Pages:           1
Encrypted:       no
Page size:       612 x 792 pts (letter)
Page rot:        0
File size:       182532 bytes
Optimized:       no
PDF version:     1.7
```

Clearly, the author name is so suspicious. I put it into `Cyberchef` and chose `From Base64` mode.
`academy{puzzl3d_m3tadata_f0und!_3cc7cea9}`
