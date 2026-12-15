O=open;from os import*
*_,n=listdir(d:=getenv('MAKEFUN_INPUT_DIR'));t=O(d+'/'+n).read().split();u=t.pop;o='';u(0)
while t:
 r=int(u(0));c=int(u(0))+1;m='#'.join(t[:r]);t[:r]=[];s=sum(1<<i for i,v in enumerate(m)if v>'#');f=1<<m.index('S');e=1<<m.index('E');d=0
 while f and e>f&e:s&=~f;f=(f<<1|f>>1|f<<c|f>>c)&s;d+=1
 o+=f'{d*(e<=f&e)or-1}\n'
O(f'{getenv('MAKEFUN_OUTPUT_DIR')}/{n[:-2]}out','w').write(o)