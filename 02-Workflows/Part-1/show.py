import csv,sys
def reviews(f):
 seen=set()
 for i,r in enumerate(csv.DictReader(open(f,encoding='utf-8-sig')),1):
  k=tuple(r.values())
  if k not in seen: yield i,r
  seen.add(k)
if __name__=='__main__':
 for i,r in reviews(sys.argv[1]): print(i,r['title'][:50],r['text'][:160])
