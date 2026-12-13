# Problem
> We caught something on the network but we can't open it, please help us...

> Author: NG_Bao
# Write-up
Getting started.

After being unrar, the artifact gives us a pcap file named `Challenge.pcapng`. 

Opening it, we can spot a **GET HTTP Packet**. At this point, we are sure that there was an transfer with a file called `Secret.png`.
![packets_wireshark](packets_wireshark.png)

I exported that file by using `Export Objects > HTTP` in Wireshark. 
![export](export.png)

However, the extracted file cannot be opened. Running `file` command and it tells me that this is just a data file.
```bash
$ file Secret.png                                                              
Secret.png: data
```
So i tried opening with hex to inspect what is the problem.
```bash
$ xxd -C Secret.png | less

00000000: 8950 4e47 0d0a 1a0a 0000 000d 6968 6472  .PNG........ihdr
00000010: 0000 03b4 0000 03df 0806 0000 00f7 f485  ................
00000020: 3700 0000 0173 5247 4200 aece 1ce9 0000  7....sRGB.......
00000030: 0004 6741 4d41 0000 b18f 0bfc 6105 0000  ..gAMA......a...
00000040: 0009 7048 5973 0000 1625 0000 1625 0149  ..pHYs...%...%.I
00000050: 5224 f000 0001 8769 5458 7458 4d4c 3a63  R$.....iTXtXML:c
00000060: 6f6d 2e61 646f 6265 2e78 6d70 0000 0000  om.adobe.xmp....
```
At first, everything looks normal till characters *"ihdr"*. I dont remember that they are in lower capital.

I open another .png file in my machine to check and yeah there are some mistakes here.

*hexdump of another file*
`00000000: 8950 4e47 0d0a 1a0a 0000 000d 4948 4452  .PNG........IHDR`

Now we only need to edit the hex to the correct one.
![flag](Secret.png)

After editing the bit, we will get the flag!
`W1{C0ngr4tulat10n!!_Y0U_FouNd_our_FL4g}`
