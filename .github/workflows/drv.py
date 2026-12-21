import glob,zlib,base64,yaml,subprocess as s
W=lambda p:''.join(open(p).read().split())
P=glob.glob('.github/workflows/[kf]?.txt')
print('BAD',[p for p in P if len(W(p)) not in(1000,368)])
g=lambda c:''.join(W(x) for x in sorted(glob.glob('.github/workflows/'+c+'?.txt')))
p,f=[zlib.decompress(base64.b64decode(g(c))) for c in 'kf']
def relabel():
    for x in glob.glob('app/src/main/**/*.xml',recursive=True):
        t=open(x).read()
        t=t.replace('android:label="算"','android:label="全功能计算器"')
        t=t.replace('<string name="app_name">算</string>','<string name="app_name">全功能计算器</string>')
        open(x,'w').write(t)
def fixjava():
    for x in glob.glob('app/src/main/java/com/mio/calc/*.java'):
        t=open(x).read()
        if 'GradientDrawable' in t and 'import android.graphics.drawable.GradientDrawable;' not in t:
            t=t.replace('import ','import android.graphics.drawable.GradientDrawable;\nimport ',1)
        t=t.replace('Media.EXTERNAL_URI','Media.EXTERNAL_CONTE
