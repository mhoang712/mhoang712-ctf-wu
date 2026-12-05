# Problem
> One of the employees at your company has their computer infected by malware! Turns out every time they try to switch on the computer, it shuts down right after they log in. The story given by the employee is as follows:

> 1. They installed software using an installer they downloaded online

> 2. They ran the installed software but it seemed to do nothing

> 3. Now every time they bootup and login to their computer, a black command prompt screen quickly opens and closes and their computer shuts down instantly.

> See if you can find evidence for the each of these events and retrieve the flag (split into 3 pieces) from the correct logs!

> Download the Windows Log file [here](https://challenge-files.cylabacademy.net/library/ce601bcb71ad064088b71881564ee20ccdc62d9ec1dc7519d06b758a2e1f1efa/Windows_Logs.evtx)


> **Hint 1:** 
The challenge tells you to filter the logs by Event ID, and that instruction is also ruling out the shortcut. This log format stores its string values two bytes per character, so strings and grep over the raw file return almost nothing even when the text you want is sitting in it. Get the log into a parser before you search anything.

> **Hint 2:**
An Event ID means nothing on its own. It identifies a record only in combination with the component that wrote it, and the same number is reused across components. The three steps in the story were logged by three different parts of Windows, so each ID is a reference lookup against that part's documented events rather than something you can reason your way to.

> **Hint 3: **
The challenge asks what the software could have done, when it was run, that makes the machine shut down at every later login. Software that ran once and then keeps acting after every login has written an instruction into somewhere the system consults at login. Name that place and you have named the component whose audit records hold the story's middle event.

> **Hint 4: **
Each of the three records carries its piece in an ordinary readable string field, not in a hidden attribute or a binary blob. Look at the fields meant to hold a name or a comment and find the one holding something that is not a name or a comment. The pieces are not interchangeable, so assemble them in the order the story lists the events, which is also the order the records appear in the file.

# Write up

Getting started.

This is my first time to interact with a Windows log, or solve a challenge relating to Windows. For this problem, after solving it, i had read some write ups and i realized people actually did some *tricks* to find the flag faster, or just knew about the concept of these challenges so that just give the way, give the solution without explanation, which i am finding. 

I finished this chall on Windows machine, not linux one.

Opening log file, there are more than 8600 events, too much. The description of this challenge tells us 3 things:
- INSTALLING software from an installer somewhere online;
- The software seems to do NOTHING;
- The computer SHUTS DOWN after booting up.

The log obviously logged these events, but in a structured way by giving them an `Event ID`.

| *EVENT ID* | *MEANING* | *WHY IT MATTERS* |
| :------:   | :-------  | :--------------  |
| 4624 | Successful logon |	Who got in, from where, and by which logon type|
|4625 |	Failed logon |	Brute force attempts show up as bursts|
|4657 |	A registry value was modified |	Persistence and configuration tampering|
|4688 |	A new process was created |	The closest thing to a command history|
|1033 |	Application install completed |	Carries free-text Manufacturer and Comment fields|
|1074 |	System shutdown initiated |	Records which process and user requested it, plus a reason string|
|7045 |	A service was installed |	Classic persistence, and a favorite of challenge authors|

These are some IDs we should know.

For the "installing", that event could be with ID *1033*. For the "shut down", that could be *1074*. For the second thought, not doing anything..., when solving this chall, i just view all events to find the odd. In reality, if that software causes the computer to automatically shut down after logging on, it could have registered sth in *REGISTRY*, which is a really powerful app in Windows. 

Just imaging this: *REGISTRY* controls all the software (idk if it controls the hardware too). It is like a low-level way to alternate sth on your computer without finding through Windows GUI setting. 

To defautlize shutting down computer after logging on, the malicious software needs to change registry, or do sth idk. That may relate to ID *4657*.

At this point, we have already narrowed down what we are looking for, now lets find it.

![event 1033](event_1033.png)

Actually there are many 1033 events, we just need to check each one and find this one! The **manufacturer** may have a bit odd name, right? I copied it and check Base64 decode.
```
Raw: YWNhZGVteXtFdjNudF92aTN3djNyXw==
Decoded: academy{Ev3nt_vi3wv3r_
```
Well, we found 1 of 3 pieces.

Next, looking up for events with id 4657
![event 4657](event_4657.png)

This time, there are only 5 of them so it is really easy to tell which one is odd. This changed was made by `Totally_Legit_Software.exe`, which we found earlier.
```
Raw: MXNfYV9wcjN0dHlfdXMzZnVsXw==
Decoded: 1s_a_pr3tty_us3ful_
```

Final, looking for id 1074.
![event 1074](event_1074.png)
```
Raw: dDAwbF84MWJhM2ZlOX0=
Decoded: t00l_81ba3fe9}
```

Tada, we found all 3 pieces. Merging it and we have what we are finding for!
`academy{Ev3nt_vi3wv3r_1s_a_pr3tty_us3ful_t00l_81ba3fe9}`
