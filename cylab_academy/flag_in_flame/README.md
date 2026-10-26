# Problem
> The SOC team discovered a suspiciously large log file after a recent breach. When they opened it, they found an enormous block of encoded text instead of typical logs. Could there be something hidden within? Your mission is to inspect the resulting file and reveal the real purpose of it. The team is relying on your skills to uncover any concealed information within this unusual log. Download the encoded data here: [Logs Data](logs.txt)
. Be prepared—the file is large, and examining it thoroughly is crucial.
- Category: Forensics
- Level: Easy
# Write up
Getting started.

When opening file, we would see a bunch of not understandable text. However, I saw `=` character at the end of file, so I thought this could be in `Base64` encoded. I try open the end phrase `53FSw4uBcsAAAAASUVORK5CYII=` but not the file because i saw `/` at some point, thinking that maybe extensions, or sth like in a folder,...

However, i didnt get anything :)) I saw Hint of the problem.
> Use base64 to decode the data and generate the image file.
Okay now i knew i was at the right place, just chose wrong. I decoded all the file in terminal.
```bash
base64 -d logs.txt > logs_after.txt
```
After decoding, it is still not readable, but Hint told us to generate image, and in the decoded file, at the header, i also saw `PNG`, so i just changed the extension.

Bumm, this was an image, and in the image there was a hex text. I use text-to-image tool on Internet to extract the text, and use `Cyberchef` to decode from `Hex`.
!(logs_after.png)
```bash
From Hex
Input: 61636164656D797B666F72656E736963735F616E616C797369735F69735F616D617A696E675F31633662393239647D
Output: academy{forensics_analysis_is_amazing_1c6b929d}
```

