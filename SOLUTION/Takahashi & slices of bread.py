import sys

loaf,hunger=map(int,sys.stdin.read().split())
if 2*loaf<=hunger:
    print(-1)
else:
    tummy=0
    bites=0
    crumb=loaf
    while tummy<hunger:
        tummy+=crumb
        crumb/=2
        bites+=1
    print(bites)
