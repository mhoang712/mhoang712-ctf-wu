# Problem

> This file doesn't look like much... just a bunch of 1s and 0s. But maybe it's not just random noise. Can you recover anything meaningful from this? Download the file from [here](digits.bin)

- Category: Forensics
- Level: Easy

# Write up

Getting started.

First, I opened it in terminal through `cat digits.bin` and it showed a bunch of *0* and *1*. I just coundn't understand anything :v

Then, I tried to translate it by `Cyberchef`, choosing ***From Binary*** mode.

Bummm, looking at the header, i saw 
```
ÿØÿà......JFIF...........ÿÛ
```

I knew that this file may be some kind of picture :)? but didnt know why it is in binary.

I did some searching but not found anything useful. 

Then, I found ***Magic*** mode, i put it after *Binary* and it said `Render image {raw}`. Oh, interesting, i downloaded it and there is a flag in that picture :))

![screenshot from cyberchef](image.png)
