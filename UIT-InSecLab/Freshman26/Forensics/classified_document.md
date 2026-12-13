# Problem
> An employee is suspected of leaking confidential documents. Before the security team secured their computer and captured a RAM dump, the suspect had compressed the files into a password-protected archive and shared the password via a website. Please help us gather the evidence from the memory dump.

> Download: ![Classified_document.rar](https://drive.google.com/file/d/1mX0g_YaNQtQkTWO0Jm2UgY1S2kSssDl2/view?usp=sharing)

> Author: NG_Bao
# Write-up
Getting started.

After unrar `Classified_document.rar` and `memory.rar` inside the former, we are given with a `memory.dmp`.

At this point, i use Volatility 3 to inspect this dump.
```bash
└─$ file memory.dmp

memory.dmp: MS Windows 64bit crash dump, version 15.19041, 4 processors, DumpType (0x1), 1536000 pages
```
```bash                                                            
└─$ vol -f memory.dmp windows.info                                             

Volatility 3 Framework 2.28.2
Progress:  100.00               PDB scanning finished                                
Variable        Value

Kernel Base     0xf80572600000
DTB     0x1ad000
Symbols file:///home/kali/.local/share/pipx/venvs/volatility3/lib/python3.13/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/F57E740B088E5056E8AF0772F1CC5BEB-1.json.xz
Is64Bit True
IsPAE   False
layer_name      0 WindowsIntel32e
memory_layer    1 WindowsCrashDump64Layer
base_layer      2 FileLayer
KdDebuggerDataBlock     0xf80573200b20
NTBuildLab      19041.1.amd64fre.vb_release.1912
CSDVersion      0
KdVersionBlock  0xf8057320f400
Major/Minor     15.19041
MachineType     34404
KeNumberProcessors      4
SystemTime      2026-12-03 17:15:20+00:00
NtSystemRoot    C:\Windows
NtProductType   NtProductWinNt
NtMajorVersion  10
NtMinorVersion  0
PE MajorOperatingSystemVersion  10
PE MinorOperatingSystemVersion  0
PE Machine      34404
PE TimeDateStamp        Sat Feb  2 23:04:03 1985
```
This is a dump file of a Windows 10 machine.

Next, i will run `windows.filescan` to find the archive file mentioned in the problem.

I narrow down to `.rar` `.7z` `.zip` (common archive for a normal user) so i may quickly find which is obselete.
```bash
└─$ vol -f memory.dmp windows.filescan | grep -i '.rar\|.7z\|.zip'

0xd90299b9e980.0\Windows\System32\audioresourceregistrar.dll
0xd9029e9780e0  \Windows\Prefetch\WINRAR.EXE-BA8CDB31.pf
0xd9029efa76f0  \$Recycle.Bin\S-1-5-21-1775475508-358939478-2213603477-1001\$IHRLA7Q.rar
0xd9029f14ad00  \Program Files\WinRAR\WinRAR.exe
0xd9029f185db0  \Program Files\WinRAR\RarExt.dll
0xd9029f9d43a0  \Users\NG_Bao\Downloads\winrar-x64-730b2.exe
0xd902a0344840  \Users\NG_Bao\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\WinRAR\WinRAR.lnk
0xd902a03462d0  \Users\NG_Bao\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\WinRAR\Console RAR manual.lnk
0xd902a03465f0  \Users\NG_Bao\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\WinRAR\What is new in the latest version.lnk
0xd902a0347d60  \Users\NG_Bao\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\WinRAR\WinRAR help.lnk
0xd902a0354ec0  \Program Files\WinRAR\WinRAR.exe
0xd902a03613a0  \Users\NG_Bao\Downloads\DontOpenItPls.rar    # <----< HERE <---------<
0xd902a0a3d1a0  \Users\NG_Bao\AppData\Roaming\WinRAR\version.dat
```
We can see a `.rar` file with an interesting name: **DontOpenItPls.rar** with virtual address being `0xd902a03613a0`.

Dumping it to see what is inside.
```bash
└─$ vol -f memory.dmp -o ./extracted windows.dumpfile --virtaddr 0xd902a03613a0

Volatility 3 Framework 2.28.2
Progress:  100.00               PDB scanning finished                                
Cache   FileObject      FileName        Result
DataSectionObject       0xd902a03613a0  DontOpenItPls.rar       Error dumping file
```
Although the result *"error dumping file"* makes me confused for a bit, I still get that file in my directory :))
```bash
─$ file file.0xd902a03613a0.0xd902a03dd950.DataSectionObject.DontOpenItPls.rar.dat 

file.0xd902a03613a0.0xd902a03dd950.DataSectionObject.DontOpenItPls.rar.dat: RAR archive data, v5
                                                                       
└─$ strings file.0xd902a03613a0.0xd902a03dd950.DataSectionObject.DontOpenItPls.rar.dat 

Rar!
CMTYou need "DB Browser for SQLite" to solve this challenge.
flag.txt0
aE=Sq
```
Okay, we have finished half of the way to solve this chall.
#
Next, the problems says the user had shared poassword somewhere on the internet.

First, i need to know what browser this user used. 

Running `windows.pslist`, i determine that this user was using only Microsoft Edge as his browser.

At this point, i did some google about where this browser stores its history log. And i learned that it saves in this directory and this file:
```bash
\Users\[USER_NAME]\AppData\Local\Microsoft\Edge\User Data\Default\History
```
I continue using `windows.filescan` plugin to find the file im finding.
```bash
└─$ vol -f memory.dmp windows.filescan | grep -i 'History'       

...
0xd9029f1a7d70  \Users\NG_Bao\AppData\Local\Microsoft\Edge\User Data\Default\History 
...
```
This history log is in SQLite so we will use `DB Browser for SQLite` to inspect.
![history](history_log.png)

Now we get the password to extract the `.rar` file we have already extracted before.
`W1{1_l0v3_M3m0ry_f0r3ns1c!!}`
