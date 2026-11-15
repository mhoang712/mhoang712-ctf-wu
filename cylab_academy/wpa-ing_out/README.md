# Problem
> I thought that my password was super-secret, but it turns out that passwords passed over the AIR can be CRACKED, especially if I used the same wireless network password as one in the rockyou.txt credential dump. Use this ('pcap file')[wpa-ing_out.pcap] and the rockyou wordlist. The flag should be entered in the academy{XXXXXX} format.
> Hint 1: Finding the IEEE 802.11 wireless protocol used in the wireless traffic packet capture is easier with wireshark, the JAWS of the network.
> Hint 2: `Aircrack-ng` can make a pcap file catch big air...and crack a password.
# Write up
Getting started

Previous challenges were only need to use TCP/UDP Follow Stream to catch or find the keyword in data transmitted. However, this challenge uses WPA encryption, so all the packets are encrypted.
To find the password or the data inside, we need to break the WPA encryption.

WPA/WPA2 has an identical auth way, which is 4-way handshake. 

In a nut shell, instead of transmitting the raw password to the router and to the client, they will put the raw pwd into some kind of encryption, transmitting that encrypted pwd with a key. 
Our job is to catch that key, then reversing the password and decrypting the data.

Fortunately, they give us a .pcap file that catched all 4 handshakes that carrying encrypted password, keys,... between client and router. We just need to use a special tool that can reverse the password.

For this problem, I used `aircrack-ng` as hinted.
```bash
$ aircrack-ng -w rockyou.txt wpa-ing_out.pcap

Reading packets, please wait...
Opening wpa-ing_out.pcap
Resetting EAPOL Handshake decoder state.
Resetting EAPOL Handshake decoder state.
Read 23523 packets.
   #  BSSID              ESSID                     Encryption
   1  00:5F:67:4F:6A:1A  Gone_Surfing              WPA (1 handshake)
Choosing first network as target.

Reading packets, please wait...
Opening wpa-ing_out.pcap
Resetting EAPOL Handshake decoder state.
Resetting EAPOL Handshake decoder state.
Read 23523 packets.

1 potential targets
                               Aircrack-ng 1.7 
      [00:00:15] 74923/10303727 keys tested (4859.56 k/s) 
      Time left: 35 minutes, 4 seconds                           0.73%
                          KEY FOUND! [ mickeymouse ]
      Master Key     : 4B 09 F8 03 77 6A 36 B0 6D 45 9E FC F0 B1 05 69 
                       03 DD BC 71 E2 2A CE 4E C4 79 FA AF CB CC C7 F2 
      Transient Key  : A3 A3 A3 A3 A3 A3 A3 A3 6A 67 C4 76 95 75 A6 09 
                       BF 0E 6E E9 BC 90 73 44 22 CE 81 80 B7 84 0E 0D 
                       7D FF B4 7E 0A 9C EE F3 B6 AA BB ED 93 EF 79 25 
                       2B A9 21 97 45 C2 27 5D 5E E9 1F 1F D5 07 FB 8E 
      EAPOL HMAC     : C5 46 D2 AF 2E 21 BC 3E 0D 3E F4 6E 10 AB BA DA 
```
Tada, we have the password. To see the data in Wireshark with password, click Edit > Preferences > Protocols > IEEE 802.11

Open `edit` button next to "Decryption key".

Choose `wpa-pwd` and type the ssid and password in the right format <password>:<ssid>. Exp: `mickeymouse:Gone surfing`

However, this challenge stops at the point we have found the password. So the flag would be `academy{mickeymouse}`
