# Problem
> Can you find the flag in this disk image? Wrap what you find in the academy{} flag format. Download the disk image [here](https://challenge-files.cylabacademy.net/library/0b369ed5974a5e777ca3bc323bd39d75a6f27762a449d16cd2a0ffc08b2a6aa8/timeline-1-partition4.img.gz).

> Hint 1: Create a Sleuthkit MAC timeline!

> Hint 2: Look at recent timestamps

> Hint 3: Pay close attention to timestamps near an anti-forensic action

> Hint 4: Filter only new files by grepping for `macb`

- Category: Forensics
- Level: Medium
# Write up
Getting started.

At first, i thought this would be like other challenges about image i have done. I created a case in Autopsy and started analyzing. I tried catching keyword like "academy", "flag",... but nothing. Then i read the first hint, i created a timeline file on Autopsy (not TSk b/c i quitely didnt how to use it). I inspected it, just a bunch of things i didnt know. In a nut shell, i couldnt do anything on this challenge because i have no idea about the structure of Unix (files, folder, how to read symbol/letter of working files like timeline,...).

After a few times trying more, searching, googling, asking AI,... I know a bit more. So the next paragraph will be about how to get the flag.

The first thing to do is to unzip the image. 

Checking a bit to know whether the given image is a normal disk with started offset, or is some kind different like ext3 and ext4 without started offset.

```bash
$ file timeline-1-partition4.img                    

timeline-1-partition4.img: Linux rev 1.0 ext4 filesystem data, UUID=7a00e9da-98f8-4f0f-b257-95edf422d902 (extents) (64bit) (large files) (huge files)
```
Okay, that is `ext4`, which means when we use some tools like `fls`, `icat`,... we dont need to give offet `-o 2048` (for instance).

Next, to create a MAC timeline, we need to have a `body` file. Just understand that we need to extract the raw data from the image. Then, we will put that raw data into a special tool to create a timeline that is examinable.
```bash
$ fls -r -m "/" timeline-1-partition4.img > body.txt
```
Explaining:
- `-r` is Recursion (*Đệ quy* in Vietnamese). Using it to list all sub folders and files.
- `m`: -m: Display output in mactime input format with dir/ as the actual mount point of the image.
  + I will see it like a default choice  when creating a MAC timeline.

Continuing, the special tool i mentioned is `mactime`. This is the description of `mactime` on TSK manual:
> mactime creates an ASCII time line of file activity based on the body file specified by `-b` or from STDIN. The time line is written to STDOUT. The body file must be in the time machine format that is created by `ils -m`, `fls -m`, or the mac-robber tool.

Okay, to be easy, we need to give the body file to it to work. We will create a .csv file which is easy to work with.
```bash
$ mactime -b body.txt -d > timeline1.csv
```
Now, if you plan to inspect that MAC timeline, you will face a huge problem.
```bash
 cat timeline1.csv| tail -n 10                     
Tue Dec 02 2025 04:50:23,11,..cb,r/rrw-r--r--,0,0,33018,"/lib/rc/cache/depconfig"
Tue Dec 02 2025 04:50:23,18082,..cb,r/rrw-r--r--,0,0,33019,"/lib/rc/cache/deptree"
Tue Dec 02 2025 04:50:23,8,macb,r/rrw-r--r--,0,0,33020,"/lib/rc/cache/softlevel"
Tue Dec 02 2025 04:50:23,9,macb,r/rrw-------,0,0,4943,"/root/.ash_history"
Tue Dec 02 2025 04:50:23,12,.a..,l/lrwxrwxrwx,0,0,64874,"/usr/bin/pgrep -> /bin/busybox"
Tue Dec 02 2025 04:50:23,1024,m.c.,d/drwx------,0,0,65277,"/var/lib/seedrng"
Tue Dec 02 2025 04:50:23,32,macb,r/rr--------,0,0,65278,"/var/lib/seedrng/seed.credit"
Tue Dec 02 2025 04:50:23,2141,m.c.,r/rrw-r-----,0,10,65279,"/var/log/messages"
Tue Dec 02 2025 04:50:23,12,.a..,l/lrwxrwxrwx,0,0,66,"/sbin/halt -> /bin/busybox"
Tue Dec 02 2025 04:50:23,12,.a..,l/lrwxrwxrwx,0,0,68,"/sbin/hwclock -> /bin/busybox"
```
Remembering that this timeline is about 2.8 MB so a lot of data. That is why we have Hint 3 & 4.

**What the heck is *"anti-forensic"* and *"macb"*?**
- In our case, an *anti-forensic* would be alter the log / history / data, those with worthy information for Inspectors. For instance, you have seen that this image has a lot of thing doing on disk, creating file, installing,... So we should expect the history file of shell would be a bit heavy (remembering that).
- `macb` refers to **Modified - Accessed - Changed - Birth/Born**.
  + Modification: Data being changed.
  + Access: just being accessed, like opening to view, to edit.
  + Change: it often refers to changed in metadata, inode, permission, ownership. However, `M` and `C` often go together.
  + Born/Birth: when file is created. If the log tells "macb", that means is created, and edited simutanously.
 
With all hint, we have these things to look for: recent timestamps, anti-forensic action, and `macb`.
```bash
$ cat timeline1.csv | grep ",macb,"         # i will show only 10 lines at the end

Tue Dec 02 2025 04:42:05,11,macb,l/lrwxrwxrwx,0,0,64936,"/usr/bin/vlock -> /bin/bbsuid"
Tue Dec 02 2025 04:42:05,3,macb,l/lrwxrwxrwx,0,0,64945,"/usr/bin/ex -> vim"
Tue Dec 02 2025 04:42:05,3,macb,l/lrwxrwxrwx,0,0,67318,"/usr/bin/rview -> vim"
Tue Dec 02 2025 04:42:05,3,macb,l/lrwxrwxrwx,0,0,67319,"/usr/bin/rvim -> vim"
Tue Dec 02 2025 04:42:05,3,macb,l/lrwxrwxrwx,0,0,67320,"/usr/bin/view -> vim"
Tue Dec 02 2025 04:50:07,49,macb,r/rrw-r--r--,0,0,32716,"/etc/chat"
Tue Dec 02 2025 04:50:23,1024,macb,d/drwxr-xr-x,0,0,33017,"/lib/rc/cache"
Tue Dec 02 2025 04:50:23,8,macb,r/rrw-r--r--,0,0,33020,"/lib/rc/cache/softlevel"
Tue Dec 02 2025 04:50:23,9,macb,r/rrw-------,0,0,4943,"/root/.ash_history"
Tue Dec 02 2025 04:50:23,32,macb,r/rr--------,0,0,65278,"/var/lib/seedrng/seed.credit"
```
The question now is: Which one is the **anti-forensic action**?

Remembering the fact i have said? If the shell history is too light, where is the rest? Right? Another thing to remember that there could be some suspicious file in wrong folder. For example, `/etc` is for system file, `/root` or `/home` is for user to save file,...

Look at the terminal, why `.ash_history` has only 4943 bytes? Something is missing. Open that file, we only have `poweroff`.
Continuing, we see a *chat* file in /etc ? Open it.
```bash
$ icat timeline-1-partition4.img 32716            

NTczNDE3aDEzcl83aDRuXzdoM18xNDU3XzU4NTI3YmIyMjIK
```
Okay sth i dont understand. Put it into Cyberchef with Magic option. It tells us that this could be Base64 encoded.
```bash
$ icat timeline-1-partition4.img 32716 | base64 -d

573417h13r_7h4n_7h3_1457_58527bb222
```
Well, could be. I wrap the text with academy{} and submit. Boom, it corrects!!
# What do i learn after this challenge
1. The structure of Unix file system
2. A glimpse of how to look for suspicous file / log
3. M-A-C-B system
