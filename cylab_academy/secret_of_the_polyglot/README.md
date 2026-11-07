# Problem
> The Network Operations Center (NOC) of your local institution picked up a suspicious file, they're getting conflicting information on what type of file it is. They've brought you in as an external expert to examine the file. Can you extract all the information from this strange file?
> Download the suspicious file [here](flag2of2-final.pdf).
# Write up
Getting started!

When opening the .pdf file, we will see an uncompleted text `1n_pn9_&_pdf_96385309}`. Actually that may be a hint but i didnt get it :v

Continuing, open the file with hexdump, the first thing i saw is `PNG` header.
```bash
$ hexdump flag2of2-final.pdf -C

00000000  89 50 4e 47 0d 0a 1a 0a  00 00 00 0d 49 48 44 52  |.PNG........IHDR|
00000010  00 00 00 c8 00 00 00 28  04 03 00 00 00 49 32 a8  |.......(.....I2.|
00000020  2f 00 00 00 01 73 52 47  42 01 d9 c9 2c 7f 00 00  |/....sRGB...,...|
```
However, examining other parts, i also saw `PDF`
```bash
00001b0  01 18 a0 ca 91 5f ff c2  8d 00 00 00 00 49 45 4e  |....._.......IEN|
000001c0  44 ae 42 60 82 25 50 44  46 2d 31 2e 34 0a 25 c7  |D.B`.%PDF-1.4.%.|
000001d0  ec 8f a2 0a 25 25 49 6e  76 6f 63 61 74 69 6f 6e  |....%%Invocation|
000001e0  3a 20 70 61 74 68 2f 67  73 20 2d 50 2d 20 2d 64  |: path/gs -P- -d|
```
At this point, i just thought maybe i just need to change the extension file. I tried changing it to .png but cannot open. I stuck at the point, confusing why it couldnt open. I tried `binwalk` to see if i can get sth
```bash
└─$ binwalk flag2of2-final.pdf

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 200 x 40, 4-bit colormap, non-interlaced
453           0x1C5           PDF document, version: "1.4"
688           0x2B0           Zlib compressed data, default compression
```
Probably there was an image, but i didnt know how to get it.
At that time, i remembered that Cyberchef has some magic funcs that can extract data (like image) for us, so i tried again with Cyberchef.
![screenshot](screenshot_of_cyberchef.png)

Okay, we have all we need about this flag

`academy{f1u3n7_1n_pn9_&_pdf_96385309}`

Then i looked againt at what actually in the pdf file. I suspect that who created this chall merge 2 files together by just attaching the binary of this file to other file. That's may be the reason i couldnt open the file by just change the extension.

I tried cutting the pdf binary and open it like an image, yup, and with the other one, it still a pdf.
