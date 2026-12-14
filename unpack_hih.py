import json,base64,os,sys
src,dst=sys.argv[1],sys.argv[2]
b=json.load(open(src,encoding='utf-8'))
for p,v in b.items():
    assert p.startswith('/') and '..' not in p
    rel=p.lstrip('/')
    if rel=='' : rel='index.html'
    elif '.' not in os.path.basename(rel): rel=rel+'/index.html'
    f=os.path.join(dst,rel); os.makedirs(os.path.dirname(f),exist_ok=True)
    data=v['d'].encode('utf-8') if v['t'] else base64.b64decode(v['d'])
    open(f,'wb').write(data)
print(len(b))
