import glob,zlib,base64,yaml,pathlib,subprocess as s
A=glob.glob
W=lambda p:''.join(open(p).read().split())
P=A('.github/workflows/[kf]?.txt')
print('BAD',[p for p in P if len(W(p)) not in(1000,368)])
B=lambda c:'.github/workflows/'+c+'?.txt'
g=lambda c:''.join(W(x) for x in sorted(A(B(c))))
h=lambda c:base64.b64decode(g(c))
p=zlib.decompress(h('k'))
f=zlib.decompress(h('f'))
C='.github/workflows/cleaner.yml.txt'
d=yaml.safe_load(open(C).read().replace('導','算'))
S=d['jobs']['build']['steps']
Q=[q for q in S if 'run' in q]
G='android.graphics.drawable.GradientDrawable'
FIX=lambda t:t.replace('EXTERNAL_URI','EXTERNAL_CONTENT_URI')
F2=lambda t:FIX(t).replace('GradientDrawable',G)
F3=lambda t:F2(t).replace('Process p=','java.lang.Process p=')
XA=lambda:A('app/src/main/java/**/*.java',recursive=True)
W3=lambda x:pathlib.Path(x).write_text(F3(pathlib.Path(x).read_text()))
XR=lambda:A('app/src/main/**/*.xml',recursive=True)
L1=lambda t:t.replace('android:label="算"','android:label="全功能计算器"')
N='全功能计算器'
L2=lambda t:L1(t).replace('>算<','>'+N+'<')

