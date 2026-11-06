# Problem
> People keep trying to trick my players with imitation flags. I want to make sure they get the real thing! I'm going to provide the SHA-256 hash and a decrypt script to help you know that my flags are legitimate.
> `ssh -p 34734 ctf-player@chatelaine.cylabacademy.net`
> Using the password `647e170e`. Accept the fingerprint with yes, and ls once connected to begin. Remember, in a shell, passwords are hidden!
>    Checksum: `992ab57cda630d0d5ebbaf49928590aa91f2a063851f640ab7341146641b33dd`
>    To decrypt the file once you've verified the hash, run `./decrypt.sh files/<file>`.
 
# Write up
Getiing started.

After ssh succesfully, i wanted to see what are in this server.\
```bash
ctf-player@academy-chall$ ls
checksum.txt  decrypt.sh  files
```
```bash
ctf-player@academy-chall$ cd files
ctf-player@academy-chall$ ls
0Li7JGoB  8ljqkfh3  Etrj8sGx  LdmZ82kl  UQCFFASy  d8dectdd  iyrnmbL2  s5COXlNp
0VyUvxrJ  8nyxs2xx  EuDLasw9  MhdZbXcu  UtShDX5p  dAEyLlbO  j2SmvfER  sbZWb0wo
0e5JgMAR  8zu18i74  F8e3srnP  Mlm73qxV  Uwq6bG2p  dKZpiQel  jEGsbwIq  t63fUYbm
0juQA6y4  91GuAYbB  F9uOnTBA  Mwr3nfVT  Ux5ddTEI  dX02ZEd2  jSzhtmpN  t8rJ90lJ
1N5ycX1U  94vL52Dc  FKn0qZV8  N4G3nuzH  Uz2OWCvv  dcMGJnNU  jfGv5Hca  tPOFguSZ
1YuJNk9I  9J3GY030  FSmEqTgz  N4kGY3Ng  V0x8CxRS  dmWWlQUL  kE1NCQWB  tQnzjs5x
1sTuGywz  9Wa7edtc  FpyqPIUc  NdT9UfBa  V2EBVELw  e5ofT5F3  kGgoibqx  tUxSrvkY
22fspY6k  9ktDsG7G  G5QmbpK3  NmwaaV7x  V4WTuyjC  e6lYUHKN  kRrfmhLL  tuTVplP7
2fdnOnug  9z4qOfNj  GF4GmsQU  NqyhG341  VS31e9AJ  eTYRCYhS  kehZpAAA  u9VaOnkA
3KwEOG5T  9zyYVXep  GIENVnT0  NsvpDqFY  WFuCkNKO  eWxFwB8s  l5EWrmyZ  uN4gyrgq
3Rb082nu  A9B2jI24  GXZguQgG  O1p1BNCq  WTMrepXm  egrZ2iRe  l8wTKier  ux7FxgrY
3da94fae  AYdFy3gi  GYBX8fju  O26bA4uA  WXd0RC78  erRByIpY  lKk1qxhr  v4iXUpRp
3nqtqNA5  AbaAWq3a  H4yiPQk3  OGFyNeqV  WXxLKUgP  f34qBuPx  lUaWEnHP  v9GmhJLJ
3uL3orrB  Acr1IoTa  HDefaQ2G  OOExhChn  X6oYtOj9  f6YsS03T  lk0CKTwS  vIYzX420
3zzxUQrF  B3UkN33e  HEfGmTYg  OTdXLrw1  XBzFsdSo  faKBizaZ  n2EPQnkZ  vPYTLfiX
4M5izCSZ  BJATufJe  HJOn5lqq  PBRKjGi8  XKLCchD8  fjp7tBnb  nAdiuXch  vaBawEnW
4RqLLnsD  BwnRG0s3  HMJTc66t  PTyQ3Bes  Xa8Q7AZ2  fsAKf0nD  nBHbMhP4  vuuhibJj
4SscLkgb  BykfP1Yw  HWyfNYd4  Poh0wzMo  Xp0gCGV3  fsPPAAZf  nMaNzHhW  vwV4mhCO
4ttmsAXt  BzVTu3Nj  Hzrlg5E2  PokmPmQL  YJmuRMf0  fuw4zCkB  nULRgJfd  wOZZcEn6
51wlnoez  C3u3ktZc  I2miLAYh  Q2Qkq5ju  ZRYNf5Ys  fyOZ0vww  nYH5vW34  wWTwD3BB
58tiyI9S  C4ZuWNHi  I7mVphNO  QLJoSBQz  ZSNGRjB8  fykfun9A  oHiL61Fy  wrhCbS59
5C3qUwQL  CDYxapCv  IKlYaDGv  RA5xv3VG  ZZPPggIQ  g4U65vOy  oJtYqD5r  xJDOci8D
5C7QKJfP  CUok2vJn  IQLYefuf  RAttwGq6  ZeZEdAJw  gLPyyo3q  oNx5wX0m  xMBZeo9s
5aiQwbX1  CcSMJVez  Idpu45GK  ROFRBI2i  Zx0b4lfp  gMAAs0zR  olVIUMdO  xQbWEild
5mZEzFN5  CwlD9Mpo  IlLGYPvZ  Rpf5uxhA  a131IBI4  gQin3jof  opsY6b9u  xjt5Vx9Y
5nTiaT7I  CxArjBCR  Iw0jGjR5  S8taSoTu  a31iiOlo  gS1c5Upe  p5p95mbH  xmXcMFzF
5yp0QM4C  D5vYs1L9  IymjPd8m  SD9IErNM  abjQRBkj  gfTXrqBY  pDbPujbo  xrYWotF3
65yKItqp  D89PtzDi  JXgKDnPS  SJUvImIM  ak03KcmB  gkvuRlch  pGaSmZJl  xxclWP4A
6VYPFUa7  DAXZtJYm  Jse5yUwa  SPU2VI3D  azrWhWed  h413PBex  pOBDpEkr  yKS3kURW
6gFjaqSl  DSMEFevD  JtSMSP0y  SUf2d9Fd  b74I4Mjf  h44BBvjn  pdVrbSVw  ydW46pif
6j2RTqS8  Dw8IvDLS  JzVYwutH  Saf6rqfN  bDzkho7B  h5xwQHa8  pq1KnA4k  ym1HBpH2
6pvlrEfw  DyD44fev  K9V81VjW  T3m2TcMy  bQS8LCbJ  hIcnwS4f  q87iwDav  zIeLqePC
7613bqPl  E6U6s0S3  KJnTqkxm  TDdvjhnp  blSQ2iWN  hYsiEZDX  qjGDDifV  zYHfPm83
7FUC7kaJ  E8XSXkAv  KMxKa7FV  TJpfs3ea  bpjXy93h  hauHZdoi  qjWLxPc8  zx4OoRb6
7o03MB5p  EUIK6BYl  KU61vTLw  TWiykUAk  cAudMTvz  i4IjkU8p  qnMamLBX  zxY9aPSF
81WUeuyg  EXpZXxF0  Kj2IERxM  Tx9jUPC0  cmN2Olh7  iWiJPZh2  r6XY9Emo
8Wvjy10e  EaX9jvbH  L5Mf2Yjp  U7w7blqy  czhuY7Ad  iefee8S1  rhfxOsjh
8cz5rLdI  EeYq7mui  LdGzbJ8Z  UA6m2K2f  d8SGmkBG  iiMx0MNO  s33K1lFs
```

Crazy :)) too many files to check manually

Okay, the chall gives us a sha256 of the legit file, our work is to find the correct one.

I use `sha256sum` to check the sha256 of each file; however, according to Hint, i should check all files in once. I use it with `grep` to see the correct file only.

```bash
ctf-player@academy-chall$ sha256sum * | grep "992ab57cda630d0d5ebbaf49928590aa91f2a063851f640ab7341146641b33dd"
992ab57cda630d0d5ebbaf49928590aa91f2a063851f640ab7341146641b33dd  3da94fae
```
Here we are, file `3da94fae`.

Back to the parent folder and run the .sh file.
```bash
ctf-player@academy-chall$ ./decrypt.sh files/3da94fae
academy{trust_but_verify_3da94fae}
```
