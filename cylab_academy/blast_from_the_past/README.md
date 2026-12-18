# Problem
> The judge for these pictures is a real fan of antiques. Can you age this photo to the specifications?

> Set the timestamps on this picture to 1970:01:01 00:00:00.001+00:00 with as much precision as possible for each timestamp. In this example, +00:00 is a timezone adjustment. Any timezone is acceptable as long as the time is equivalent. As an example, this timestamp is acceptable as well: 1969:12:31 19:00:00.001-05:00. For timestamps without a timezone adjustment, put them in GMT time (+00:00). The checker program provides the timestamp needed for each.

> Use this [picture](https://challenge-files.cylabacademy.net/library/73ebaa71bc2c07d861465efe191d4240b50855fa44894086209fafc2c86929bb/original.jpg)

- Category: Forensics
- Level: Medium
# Write up
Getting started.

This problem wants us to change the date, time,... whatever relating to time in an image to 1970/01/01 00:00:00.001, which is almost the start (epoch) time of Unix time system.

At first, i thought i just need to change the time of MACB (modified, accessed, birth) but it's wrong. At that point, i realized that i need to change the timestamp of file (like Captured Date,...).

Now using `exiftool` to see what do we need to change.
```bash
└─$ exiftool original.jpg

...
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
Exif Byte Order                 : Little-endian (Intel, II)
Image Description               : 
Make                            : samsung
Camera Model Name               : SM-A326U
Orientation                     : Rotate 90 CW
...
Modify Date                     : 2023:11:20 15:46:23
...
Date/Time Original              : 2023:11:20 15:46:23
Create Date                     : 2023:11:20 15:46:23
...
Sub Sec Time                    : 703
Sub Sec Time Original           : 703
Sub Sec Time Digitized          : 703
Flashpix Version                : 0100
...
Time Stamp                      : 2023:11:21 03:46:21.420+07:00
MCC Data                        : United States / Guam (310)
...
Shutter Speed                   : 1/24
Create Date                     : 2023:11:20 15:46:23.703
Date/Time Original              : 2023:11:20 15:46:23.703
Modify Date                     : 2023:11:20 15:46:23.703
Thumbnail Image                 : (Binary data 64000 bytes, use -b option to extract)
...
```
We just need to follow some features of this image. We have:
- Modify date
- Date/Time Original
- Create Date
- Sub Sec Time

At first, i didnt know that exiftool can make change on exif information, so i change the time by editing hex (using `hexedit`).

The reason i used this method at first is because when i dumped hex bit of this image, i saw the EXIF part at front of the file, so that would be a really easy way for me.
```bash
└─$ xxd -C original.jpg| less

00000000: ffd8 ffe1 ff7c 4578 6966 0000 4949 2a00  .....|Exif..II*.
00000010: 0800 0000 1300 0001 0300 0100 0000 a00f  ................
      ...  ...  ...  ...  ...
00000170: 6469 6154 656b 2043 616d 6572 6120 4170  diaTek Camera Ap
00000180: 706c 6963 6174 696f 6e00 0000 0000 3230  plication.....20
00000190: 3233 3a31 313a 3230 2031 353a 3436 3a32  23:11:20 15:46:2      # <-----<-----<
000001a0: 3300 0000 0000 0000 0000 0000 0000 0000  3...............
      ...  ...  ...  ...  ...
000002b0: 3730 3300 9192 0200 0400 0000 3730 3300  703.........703.      # <-----<-----<
000002c0: 9292 0200 0400 0000 3730 3300 00a0 0700  ........703.....
000002d0: 0400 0000 3031 3030 01a0 0300 0100 0000  ....0100........
      ...  ...  ...  ...  ...
00000350: 0807 0000 e803 0000 3230 3233 3a31 313a  ........2023:11:      # <-----<-----<
00000360: 3230 2031 353a 3436 3a32 3300 3230 3233  20 15:46:23.2023
00000370: 3a31 313a 3230 2031 353a 3436 3a32 3300  :11:20 15:46:23.
      ...  ...  ...  ...  ...
00000580: ffd8 ffe0 0010 4a46 4946 0001 0100 0001  ......JFIF......
```
Submitting, boom:
```bash
MD5 of your picture:
93f046293a34804c4684b935567fbdf3  test.out

Checking tag 1/7
Looking at IFD0: ModifyDate
Looking for '1970:01:01 00:00:00'
Found: 1970:01:01 00:00:00
Great job, you got that one!

Checking tag 2/7
Looking at ExifIFD: DateTimeOriginal
Looking for '1970:01:01 00:00:00'
Found: 1970:01:01 00:00:00
Great job, you got that one!

Checking tag 3/7
Looking at ExifIFD: CreateDate
Looking for '1970:01:01 00:00:00'
Found: 1970:01:01 00:00:00
Great job, you got that one!

Checking tag 4/7
Looking at Composite: SubSecCreateDate
Looking for '1970:01:01 00:00:00.001'
Found: 1970:01:01 00:00:00.001
Great job, you got that one!

Checking tag 5/7
Looking at Composite: SubSecDateTimeOriginal
Looking for '1970:01:01 00:00:00.001'
Found: 1970:01:01 00:00:00.001
Great job, you got that one!

Checking tag 6/7
Looking at Composite: SubSecModifyDate
Looking for '1970:01:01 00:00:00.001'
Found: 1970:01:01 00:00:00.001
Great job, you got that one!

Checking tag 7/7
Timezones do not have to match, as long as it's the equivalent time.  # <== <=== <== <== <== <===
Looking at Samsung: TimeStamp
Looking for '1970:01:01 00:00:00.001+00:00'
Found: 2023:11:20 20:46:21.420+00:00
Oops! That tag isn't right. Please try again.
```
Everything is good, except for `Samsung : Timestamp` ?
Checking with `exiftool`, we have this:
```bash
└─$ exiftool -s -time:all original_modified.jpg

FileModifyDate                  : 2026:12:18 15:57:02+07:00
FileAccessDate                  : 2026:12:18 15:57:02+07:00
FileInodeChangeDate             : 2026:12:18 15:57:02+07:00
ModifyDate                      : 1970:01:01 00:00:00
DateTimeOriginal                : 1970:01:01 00:00:00
CreateDate                      : 1970:01:01 00:00:00
SubSecTime                      : 001
SubSecTimeOriginal              : 001
SubSecTimeDigitized             : 001
TimeStamp                       : 2023:11:21 03:46:21.420+07:00 # <== <== <== <== <== <==
SubSecCreateDate                : 1970:01:01 00:00:00.001
SubSecDateTimeOriginal          : 1970:01:01 00:00:00.001
SubSecModifyDate                : 1970:01:01 00:00:00.001
```
Okay why had left that? Maybe editing hex byte doesnt change full?

I google about `exiftool`, accessing ubuntu manpage, exiftool.org, stackoverflow,... I quite learn how to write
`exiftool [OPTIONS] -TAG[+-^<]=[VALUE]... FILE...`
To know the tag for each type of data, we use `-s` option to show nametag (like i used above).
```bash
└─$ exiftool -overwrite_original -TimeStamp='197001010000.00' original\(1\).jpg
Warning: Not an integer for XMP-apple-fi:TimeStamp
    0 image files updated
    1 image files unchanged
```
At this point, i wondered why some tags are named like *"XMP:DateTimeOriginal",...* some kind of that. Where are those "XMP, apple-fi,..."
# 
Digging exiftool.org and wikipedia, i learned that EXIF part of JPG file only contains some kind of information. A brand using `.JPG` may want to embedded more information, so they create new tags, or trailer tags,... And `exiftool` **may not be able to change** this information

In exiftool.org, i found this page `https://exiftool.org/TagNames/Samsung.html` for Samsung device, and yes i discovered there is `TimeStamp` tag but i couldnt make any changes with tag named `Samsung:TimeStamp`.

So i continued googling and found this question:
[How to edit Samsung trailer tag?](https://stackoverflow.com/questions/78185037/how-to-edit-the-samsung-trailer-tag-timestamp)

Oh dear, that question really help me to get through this problem.
# Flag
`academy{71m3_7r4v311ng_p1c7ur3_4d2cbfbd}`
# Some websites that helped me
[https://manpages.ubuntu.com/manpages/jammy/man1/hexedit.1.html](https://manpages.ubuntu.com/manpages/jammy/man1/hexedit.1.html)

[https://manpages.ubuntu.com/manpages/tenacious/man1/exiftool.1p.html](https://manpages.ubuntu.com/manpages/tenacious/man1/exiftool.1p.html)

[https://stackoverflow.com/questions/78185037/how-to-edit-the-samsung-trailer-tag-timestamp](https://stackoverflow.com/questions/78185037/how-to-edit-the-samsung-trailer-tag-timestamp)

[https://rapidtoolset.com/en/tool/unix-milliseconds-to-yyyy-mm-dd-converter](https://rapidtoolset.com/en/tool/unix-milliseconds-to-yyyy-mm-dd-converter)

[https://unix.stackexchange.com/questions/26205/why-does-unix-time-start-at-1970-01-01](https://unix.stackexchange.com/questions/26205/why-does-unix-time-start-at-1970-01-01)

[https://exiftool.org/TagNames/Samsung.html](https://exiftool.org/TagNames/Samsung.html)
