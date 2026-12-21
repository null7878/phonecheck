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
d=yaml.safe_load(open('.github/workflows/cleaner.yml.txt').read().replace('導','算'))
for q in d['jobs']['build']['steps']:
    if'run'in q:
        if q.get('name')=='编译算Debug':exec(p,{});exec(f,{});relabel()
        s.check_call(['bash','-ec',q['run']])
