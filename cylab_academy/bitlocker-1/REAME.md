# Problem
> Jacky is not very knowledgable about the best security passwords and used a simple password to encrypt their BitLocker drive. See if you can break through the encryption! Download the disk image [here](https://challenge-files.cylabacademy.net/library/64f3717335653d50c3af0ab2059fdb85f5783732354bb91f9951739877573fa4/bitlocker-1.dd)

> **Hint 1**:
> The strength of the whole volume is the strength of the password, and the password is an ordinary dictionary word. Do not attack the AES. Extract a crackable representation of the password protector from the image and run it against a common wordlist.

> **Hint 2**:
> A cracked password is not the flag. Turn it into a filesystem. Use dislocker, or libbde's bdemount, to decrypt the volume with the password, then loop-mount the result. The inside is a plain NTFS filesystem and the flag is a file at its root.

# Write up

Getting started.

To deal with bitlocker images, we need to install `johntheripper` and `dislocker`.

To encrypt the image, we do not simply type the password to the disk file and hope that it will encrypt for us. There are tools to collect hashes from that bitlocker image file. Those hashes are some kind of *keys* for the bitlocker encryption.

```bash
$ bitlocker2john -i bitlocker-1.dd > hashes_2.txt                                        
```
```bash
Signature found at 0x3
Version: 8 
Invalid version, looking for a signature with valid version...

Signature found at 0x2195000
Version: 2 (Windows 7 or later)

VMK entry found at 0x21950c5

VMK encrypted with Recovery Password found at 0x21950e6
Searching AES-CCM from 0x2195102
Trying offset 0x2195195....
VMK encrypted with AES-CCM!!

VMK entry found at 0x2195241

VMK encrypted with User Password found at 2195262
VMK encrypted with AES-CCM

Signature found at 0x2c1d000
Version: 2 (Windows 7 or later)

VMK entry found at 0x2c1d0c5

VMK entry found at 0x2c1d241

Signature found at 0x373a000
Version: 2 (Windows 7 or later)

VMK entry found at 0x373a0c5

VMK entry found at 0x373a241
```
Here is the content of `hashes_2.txt`
```
Encrypted device bitlocker-1.dd opened, size 100MB
Salt: 2b71884a0ef66f0b9de049a82a39d15b
RP Nonce: 00be8a46ead6da0106000000
RP MAC: a28f1a60db3e3fe4049a821c3aea5e4b
RP VMK: a1957baea68cd29488c0f3f6efcd4689e43f8ba3120a33048b2ef2c9702e298e4c260743126ec8bd29bc6d58

UP Nonce: d04d9c58eed6da010a000000
UP MAC: 68156e51e53f0a01c076a32ba2b2999a
UP VMK: fffce8530fbe5d84b4c19ac71f6c79375b87d40c2d871ed2b7b5559d71ba31b6779c6f41412fd6869442d66d


User Password hash:
$bitlocker$0$16$cb4809fe9628471a411f8380e0f668db$1048576$12$d04d9c58eed6da010a000000$60$68156e51e53f0a01c076a32ba2b2999afffce8530fbe5d84b4c19ac71f6c79375b87d40c2d871ed2b7b5559d71ba31b6779c6f41412fd6869442d66d
Hash type: User Password with MAC verification (slower solution, no false positives)
$bitlocker$1$16$cb4809fe9628471a411f8380e0f668db$1048576$12$d04d9c58eed6da010a000000$60$68156e51e53f0a01c076a32ba2b2999afffce8530fbe5d84b4c19ac71f6c79375b87d40c2d871ed2b7b5559d71ba31b6779c6f41412fd6869442d66d
Hash type: Recovery Password fast attack
$bitlocker$2$16$2b71884a0ef66f0b9de049a82a39d15b$1048576$12$00be8a46ead6da0106000000$60$a28f1a60db3e3fe4049a821c3aea5e4ba1957baea68cd29488c0f3f6efcd4689e43f8ba3120a33048b2ef2c9702e298e4c260743126ec8bd29bc6d58
Hash type: Recovery Password with MAC verification (slower solution, no false positives)
$bitlocker$3$16$2b71884a0ef66f0b9de049a82a39d15b$1048576$12$00be8a46ead6da0106000000$60$a28f1a60db3e3fe4049a821c3aea5e4ba1957baea68cd29488c0f3f6efcd4689e43f8ba3120a33048b2ef2c9702e298e4c260743126ec8bd29bc6d58
```
Actually, there is only 1 line matter, that is the line with `$bitlocker$0$` at first.

After collecting the hash, we need to find the password with dictionary attack technique *(the chall tells us to use it anyway)*.
```bash
$ john --wordlist=~/Downloads/rockyou.txt hashes_2.txt

Note: This format may emit false positives, so it will keep trying even after finding a possible candidate.
Using default input encoding: UTF-8
Loaded 2 password hashes with 2 different salts (BitLocker, BitLocker [SHA-256 AES 32/64])
Cost 1 (iteration count) is 1048576 for all loaded hashes
Will run 9 OpenMP threads
Press 'q' or Ctrl-C to abort, almost any other key for status
jacqueline       (?)     
jacqueline       (?)     
2g 0:00:01:45 0.01% (ETA: 2026-12-21 20:25) 0.01901g/s 18.65p/s 37.30c/s 37.30C/s ismael..trinidad
Session aborted
```
We use `john` to crack hash file. And it gives us the password `jacqueline`.

After having the password, we need to use a special tool to decrypt and then mount it.

```bash
$ mkdir -p /tmp/dis /tmp/mnt

$ sudo dislocker -V bitlocker-1.dd -u"jacqueline" -- /tmp/dis

$ sudo ls -la /tmp/dis

  total 0
  dr-xr-xr-x  2 root root         0 Jan  1  1970 .
  drwxrwxrwt 14 root root       360 Dec 10 20:00 ..
  -rw-rw-rw-  1 root root 104857600 Jan  1  1970 dislocker-file

$ sudo mount -o loop,ro /tmp/dis/dislocker-file /tmp/mnt

$ sudo ls -la /tmp/mnt

  total 8
  drwxrwxrwx  1 root root 4096 Jul 16  2024  .
  drwxrwxrwt 14 root root  360 Dec 10 20:00  ..
  drwxr-xr-x  1 root root    0 Jul 16  2024 '$RECYCLE.BIN'
  -rwxr-xr-x  1 root root   43 Jul 16  2024  flag.txt
  drwxr-xr-x  1 root root 4096 Jul 16  2024 'System Volume Information'

$ cat /tmp/mnt/flag.txt                                                                     

academy{us3_b3tt3r_p4ssw0rd5_pl5!_3242adb1}
```
Here we are, the flag we are finding. 
