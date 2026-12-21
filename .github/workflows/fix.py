import os
for root,_,fs in os.walk('app/src/main/java'):
    for f in fs:
        if not f.endswith('.java'): continue
        p=os.path.join(root,f)
        L=open(p).read().split('\n'); o=[]
        for l in L:
            if o and o[-1].count('"')%2: o[-1]+='\\n'+l
            else: o.append(l)
        open(p,'w').write('\n'.join(o))
print('java fixed')
