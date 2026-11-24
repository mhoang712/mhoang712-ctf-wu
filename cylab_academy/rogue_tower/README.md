# Problem
> A suspicious cell tower has been detected in the network. Analyze the captured network traffic to identify the rogue tower,
> find the compromised device, and recover the exfiltrated flag. Download the network capture file: [here](rogue_tower.pcap).

> Hint 1: Look for unauthorized test network broadcasts on UDP port 55000

> Hint 2: Find the device that connected to the rogue tower by checking HTTP User-Agent headers

> Hint 3: The encryption key is derived from the victim device's IMSI

> Hint 4: The exfiltrated data is split across multiple HTTP POST requests

# Write up
Getting started.

Opening the pcap file in Wireshark, we would see only 24 packets, which are small enough to inspect each one. 

Following the hint 1, I personally look at the info of each packet to find which on udp port 55000. However, there is another way
using Wireshark's filter: type `udp.port == 55000`. Then it would show you 3 packets (no. 1 2 and 14). 

No.1
```
CARRIER: Verizon PLMN=310410 CELLID=10624
CARRIER: AT&T PLMN=310410 CELLID=10625
```
No.2
```
CARRIER: Verizon PLMN=310410 CELLID=10624
CARRIER: AT&T PLMN=310410 CELLID=10625
```
No.14
```
UNAUTHORIZED-TEST-NETWORK PLMN=00101 CELLID=91729
```
Okay now we know the tower with `CELLID == 91729` is the outsider. Hint 2 tells us to find the compromised device that connected 
to that unauthorized tower, so lets go back to Wireshark.
![packet with header tells us the id of unauth tower](Screenshot_wireshark_1.png)
```
User-Agent: MobileDevice/1.0 (IMSI:310410709993882; CELL:91729)\r\n
```
The compromised device is the one with `IMSI == 310410709993882`. Hint 3 tells us the encryption key is from this IMSI number, 
but what key? Idk, move next to hint 4 first.

As you can see in the screenshot, there are 6 packets with POST requests after the packet we have just analyzed. Now, just export 
the data from it.
```
UVpYXVZVQUlCCV5MAGdbAVxVZk0DTwtAbwAKCFZZAVEARA==
```
That is clearly base64 encoded, but if we try decode it, we would just receive sth gibberish. Okay now maybe we can think again 
with Hint 3, but honestly, i cannot with what "key" it is. I google this problem on internet, read some other write up. 

I learned that people often use **XOR Cipher** in network transfering, and that requires a key to decrypt. I tried multiple times 
with different part of the IMSI of all devices in that pcap file, but still dont know which one, what length it is,...

Then, i tried using a technique that is Known Plaintext Attack (KPA). In xor, we have this `A ^ B = C; C ^ B = A`. 

Attacker encrypts plain message with key to create encypted message, we will decrypt by using encrypted xor with a plain message.
We dont need to have full plain message, we just need to know a bit, which may just enough to decrypt full message.

I use this Python script from *Vu Duc Anh Nguyen* in his [write up](https://hackmd.io/dAOMi2DfR16wP-c75ksrjQ?both)
```Python
import base64

cypher_text = "UVpYXVZVQUlCCV5MAGdbAVxVZk0DTwtAbwAKCFZZAVEARA==" # changing to our text
plain_text = "academy{" # changing to Cylab format

payload = base64.b64decode(cypher_text)

result = ""

for i in range(len(plain_text)):
    key = chr(payload[i] ^ ord(plain_text[i]))
    result += key

print(result)
```
We get the key `09993882`. The IMSI of compromised device is `310410709993882`, showing us the use only a part of IMSI.

Well now we just need to put it in a xor cipher to decrypt.
![cyberchef](Screenshot_cyberchef_1.png)
Flag is `academy{r0gu3_c3ll_t0w3r_931ea9c0}`
