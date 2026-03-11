#!/usr/bin/env python3
"""numbered - Number items in a list. Zero deps."""
import sys
def main():
    style=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in('num','alpha','roman','bullet') else 'num'
    for i,line in enumerate(sys.stdin,1):
        l=line.rstrip()
        if style=='num':print(f'{i}. {l}')
        elif style=='alpha':print(f'{chr(96+min(i,26))}. {l}')
        elif style=='bullet':print(f'• {l}')
        elif style=='roman':
            vals=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]
            r='';n=i
            for v,s in vals:
                while n>=v:r+=s;n-=v
            print(f'{r.lower()}. {l}')
if __name__=='__main__':main()
