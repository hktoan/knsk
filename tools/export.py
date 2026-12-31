"""Xuất bản chỉ xem: data.json và img/ từ dữ liệu của artifact.
Dùng: python3 tools/export.py BASE.jsonl DEPARTMENTS.jsonl SETS.jsonl ITEMS.jsonl THƯ_MỤC_ẢNH NGÀY
Bốn tệp jsonl là kết quả db_list (as_file). THƯ_MỤC_ẢNH chứa <mã asset>.jpg cỡ lớn."""
import json,re,sys,os
from PIL import Image
load=lambda p:[json.loads(l) for l in open(p) if l.strip()]
base,deps,sets,items,src,day=sys.argv[1:]
base=[x['data'] for x in load(base)];over={'sets':load(sets),'items':load(items),'departments':load(deps)}
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');img=os.path.join(root,'img');os.makedirs(img,exist_ok=True)
pics=next(b for b in base if b['col']=='pics');lib={p['photo'] for p in pics['pics'].values()}
keep={'departments':('id','name','note'),'sets':('id','dept','group','name','code','note','photo','thumb','lines'),'items':('id','name','code','brand','spec','stock','note','photo','thumb')}
used=set();out=[]
def small(pid):
    used.add(pid);im=Image.open(f'{src}/{pid}.jpg').convert('RGB');im.save(f'{img}/{pid}.jpg',quality=85)
    if pid in lib:return pid
    im.thumbnail((480,480));t=pid+'-t';im.save(f'{img}/{t}.jpg',quality=85);used.add(t);return t
for col in keep:
    m={r['id']:r for b in base if b['col']==col for r in b['rows']}
    for x in over[col]:m[x['id']]={**x['data'],'id':x['id']}
    rows=[]
    for r in m.values():
        if r.get('deleted'):continue
        r={k:r[k] for k in keep[col] if r.get(k) not in(None,'')}
        r['name']=re.sub(r'\s*\(\s*bs\b[^)]*\)|\s+thầy\s+\S+','',r['name'],flags=re.I)  # không đưa tên người ra công khai
        if r.get('photo'):r['thumb']=small(r['photo'])
        # ghi chú nội bộ (tên người, dụng cụ hỏng, nơi cất) không đưa ra công khai, chỉ giữ ghi chú kích thước
        if 'lines' in r:r['lines']=[{k:v for k,v in l.items() if k in('item','qty') or k=='note' and 'kích thước' in str(v)} for l in r['lines']]
        rows.append(r)
    out.append({'col':col,'rows':rows})
have={r['id'] for r in out[2]['rows'] if not r.get('photo')}
mp={i:k for i,k in pics['map'].items() if i in have and not any(x['id']==i for x in over['items'])}
for k in set(mp.values()):small(pics['pics'][k]['photo'])
out.append({'col':'pics','pics':{k:pics['pics'][k] for k in set(mp.values())},'map':mp})
json.dump({'updated':day,'base':out},open(f'{root}/data.json','w'),ensure_ascii=False,separators=(',',':'),sort_keys=True)
for f in os.listdir(img):
    if f[:-4] not in used:os.remove(f'{img}/{f}')
print({b['col']:len(b.get('rows',b.get('map'))) for b in out},len(used),'ảnh')
