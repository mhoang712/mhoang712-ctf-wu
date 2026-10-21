# Problem
> You’re given a seemingly ordinary JPG image. Something is tucked away out of sight inside the file. Your task is to discover the hidden payload and extract the flag. Download the jpg image [here](img.jpg).
- Category: Forensics
- Level: Easy
# Write up
Getting started.

First, I used `exiftool` to briefly check the file.
```Bash
$ exiftool img.jpg
ExifTool Version Number         : 13.55
File Name                       : img.jpg
Directory                       : .
File Size                       : 73 kB
File Modification Date/Time     : 2026:10:21 10:55:33-04:00
File Access Date/Time           : 2026:10:21 10:56:03-04:00
File Inode Change Date/Time     : 2026:10:21 10:55:33-04:00
File Permissions                : -rw-rw-r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Resolution Unit                 : None
X Resolution                    : 1
Y Resolution                    : 1
Comment                         : c3RlZ2hpZGU6Y0VGNmVuZHZjbVE9
Image Width                     : 640
Image Height                    : 640
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 640x640
Megapixels                      : 0.410
```
Well, we can see an unsual comment in this file. Noted.

I continued my procedure, using `binwalk` and `stegseek` *(wordlist is `rockyou.txt`)* but didn't find or extract anything.

Going back to the unsual comment. I pasted it to `Cyberchef` and chose `From Base64` mode.
```Bash
From Base64
Input: c3RlZ2hpZGU6Y0VGNmVuZHZjbVE9
Output steghide:cEF6endvcmQ=
```

At this point, i tried using `cEF6endvcmQ=` as passphrase but not succeed. But when looking closer, there is a `=` at the end, so maybe it is written in Base64?

I decoded `cEF6endvcmQ=` from Base64 and revealed the real passphrase.

`pAzzword`

Now we have the passphrase, let's extract the image and submit the flag!
```Bash
$ steghide extract -sf img.jpg
Enter passphrase: pAzzword
wrote extracted data to "flag.txt".

$ cat flag.txt           
academy{h1dd3n_1n_1m4g3_a2158aa5}
```
