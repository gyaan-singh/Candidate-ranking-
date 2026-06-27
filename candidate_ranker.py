
import json,csv
from heapq import nlargest
TARGET={"python","machine learning","deep learning","pytorch","tensorflow","llm","langchain","rag","sql","aws","gcp","azure","docker","kubernetes","fastapi","spark"}
def score(c):
 s=0
 skills={x.lower() if isinstance(x,str) else str(x).lower() for x in c.get("skills",[])}
 s+=len(TARGET&skills)*5
 prof=c.get("profile",{})
 txt=(prof.get("headline","")+" "+prof.get("summary","")).lower()
 for k in TARGET:
  if k in txt:s+=2
 rr=c.get("redrob_signals",{})
 if isinstance(rr,dict):
  for v in rr.values():
   if isinstance(v,(int,float)): s+=v
 return s
top=[]
with open("candidates.jsonl",encoding="utf-8") as f:
 for line in f:
  c=json.loads(line)
  sc=score(c)
  top.append((sc,c["candidate_id"]))
top=nlargest(100,top)
with open("submission.csv","w",newline="",encoding="utf-8") as o:
 w=csv.writer(o);w.writerow(["candidate_id","rank","score","reasoning"])
 for i,(sc,cid) in enumerate(top,1):
  w.writerow([cid,i,round(sc,3),"AI/ML skill and profile match"])
print("done")
