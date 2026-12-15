from __future__ import annotations
import os, json, html, math, random
from pathlib import Path
import requests
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/"assets"
ASSETS.mkdir(exist_ok=True)
USER=os.getenv("GITHUB_USER","Thrilokko228")
TOKEN=os.getenv("GITHUB_TOKEN","")
NAME="KOTAPATI VENKATA THRILOK"
TAGLINE="GENERATIVE AI DEVELOPER  |  LLMs · RAG · AI AGENTS"
LOCATION=os.getenv("PROFILE_LOCATION","India")
RED=["#3b080d","#641019","#8f1724","#c51f32","#f04452"]
DARK={"bg":"#09090b","panel":"#111114","fg":"#f4f4f5","muted":"#a1a1aa","red":"#ff334f","grid":"#27272a"}
LIGHT={"bg":"#fffafa","panel":"#fff1f2","fg":"#18181b","muted":"#71717a","red":"#c91d36","grid":"#e4e4e7"}
TECH=["Python","LLMs","RAG","AI Agents","Prompt Engineering","Embeddings","Semantic Search","FastAPI","Ollama","Hugging Face","Streamlit","Gradio","JavaScript","React","MySQL","MongoDB"]
MILESTONES=[
 "Building practical Generative AI applications with Python",
 "Exploring LLMs, prompt engineering and embeddings",
 "Developing retrieval-augmented generation workflows",
 "Creating tools for RAG evaluation and monitoring",
 "Learning multi-agent systems and local-first AI",
 "Turning AI concepts into usable projects"
]
def esc(x): return html.escape(str(x or ""),quote=True)
def rect(x,y,s,c,opacity=1): return f'<rect class="pixel" style="animation-delay:{((int(x)+int(y))%24)*.035:.2f}s" x="{x}" y="{y}" width="{s}" height="{s}" rx="1.2" fill="{c}" opacity="{opacity}"/>'
def base(w,h,t):
 return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{esc(t)}</title><defs><style>
 @keyframes assemble{{0%{{opacity:0;transform:scale(.15)}}18%{{opacity:1;transform:scale(1)}}72%{{opacity:1;transform:scale(1)}}100%{{opacity:0;transform:scale(.15)}}}}
 @keyframes sweep{{0%{{opacity:0;transform:translateX(0)}}20%{{opacity:.55}}100%{{opacity:0;transform:translateX(820px)}}}}
 @keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
 .pixel{{transform-box:fill-box;transform-origin:center;animation:assemble 9s ease-in-out infinite;}}
 .scan{{animation:sweep 5s ease-in-out infinite;}}
 .glow{{animation:sweep 3s ease-in-out infinite}}
 text{{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}}
 </style></defs>'''
def text(x,y,s,size,c,weight=400,extra=""):
 return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" {extra}>{esc(s)}</text>'
def panel(w,h,theme):
 p=theme
 return f'<rect width="{w}" height="{h}" rx="16" fill="{p["bg"]}"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="none" stroke="{p["grid"]}"/>'
def save(name,body,w,h,title):
 for mode,p in [("dark",DARK),("light",LIGHT)]:
  (ASSETS/f"{name}-{mode}.svg").write_text(base(w,h,title)+panel(w,h,p)+body(p)+"</svg>",encoding="utf-8")
def pixel_portrait(p):
 path=ASSETS/"portrait.png"
 if not path.exists():
  url=f"https://avatars.githubusercontent.com/{USER}?size=256"
  r=requests.get(url,timeout=20); r.raise_for_status(); path.write_bytes(r.content)
 im=Image.open(path).convert("RGB").resize((24,24))
 out=[]
 for y in range(24):
  for x in range(24):
   rr,gg,bb=im.getpixel((x,y)); lum=(rr+gg+bb)/3
   shade=RED[min(4,int((255-lum)/52))]
   out.append(rect(12+x*7,14+y*7,5.4,shade))
 return "".join(out)
def github_data():
 if not TOKEN: raise RuntimeError("GITHUB_TOKEN is required")
 q="""query($login:String!){user(login:$login){name login repositories(ownerAffiliations:[OWNER],first:100,privacy:PUBLIC,orderBy:{field:UPDATED_AT,direction:DESC}){totalCount nodes{name description url stargazerCount primaryLanguage{name} isPrivate}} contributionsCollection{totalCommitContributions restrictedContributionsCount totalPullRequestContributions totalIssueContributions contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}} pinnedItems(first:4,types:[REPOSITORY]){nodes{... on Repository{name description url stargazerCount primaryLanguage{name} isPrivate}}}}}"""
 r=requests.post("https://api.github.com/graphql",json={"query":q,"variables":{"login":USER}},headers={"Authorization":f"Bearer {TOKEN}","Accept":"application/vnd.github+json"},timeout=30)
 r.raise_for_status(); data=r.json()
 if data.get("errors"): raise RuntimeError(str(data["errors"]))
 u=data["data"]["user"]
 if not u: raise RuntimeError(f"GitHub user not found: {USER}")
 repos=u["repositories"]["nodes"]; cc=u["contributionsCollection"]
 langs={}
 for repo in repos:
  lang=(repo.get("primaryLanguage") or {}).get("name")
  if lang: langs[lang]=langs.get(lang,0)+1
 total=sum(langs.values()) or 1
 language=[{"name":k,"pct":round(v*100/total)} for k,v in sorted(langs.items(),key=lambda x:-x[1])[:5]]
 pinned=u["pinnedItems"]["nodes"]
 if not pinned: pinned=[r for r in repos if not r["isPrivate"]][:4]
 return {"commits":cc["totalCommitContributions"],"prs":cc["totalPullRequestContributions"],"issues":cc["totalIssueContributions"],"stars":sum(x["stargazerCount"] for x in repos),"repos":u["repositories"]["totalCount"],"calendar":cc["contributionCalendar"],"languages":language,"pinned":pinned}
def hero(p):
 cells=pixel_portrait(p); s=base(1000,220,"Generative AI developer profile")
 return f'''<g>{cells}</g>{text(210,72,NAME,31,p["fg"],800)}{text(212,108,"GENAI  /  LLMs  /  RAG  /  AGENTIC AI",17,p["red"],700)}{text(212,142,TAGLINE,13,p["muted"],500)}{text(212,174,"⌖ "+LOCATION,13,p["muted"])}{text(850,202,"THRILOK.AI",11,p["red"],700)}'''
def about(p):
 b=text(26,34,"$ git log --graph --oneline",17,p["red"],700)
 for i,line in enumerate(MILESTONES):
  y=72+i*37
  b+=f'<path d="M35 {y-15} v30" stroke="{p["red"]}" stroke-width="2"/>'+rect(29,y-8,12,p["red"])
  b+=text(58,y-1,f"{i+1:07x}",12,p["red"],700)+text(125,y-1,line,13,p["fg"],500)
 return b
def stack(p):
 b=text(26,34,"$ ls ~/stack | wc -l     16",16,p["red"],700)
 for i,name in enumerate(TECH):
  x=25+(i%8)*119; y=62+(i//8)*66
  b+=f'<rect class="pixel" style="animation-delay:{i*.08:.2f}s" x="{x}" y="{y}" width="108" height="48" rx="8" fill="{p["panel"]}" stroke="{p["grid"]}"/>'
  b+=text(x+10,y+29,name,12,p["fg"],600)
 return b
def stats(p,d):
 b=text(25,35,"$ gh api user --stats",16,p["red"],700)
 vals=[("COMMITS",d["commits"]),("PULL REQUESTS",d["prs"]),("ISSUES",d["issues"]),("STARS",d["stars"]),("REPOS",d["repos"])]
 maxv=max([v for _,v in vals]+[1])
 for i,(label,v) in enumerate(vals):
  y=67+i*48; b+=text(25,y+12,label,11,p["muted"],600)+text(180,y+12,str(v),12,p["fg"],700)
  n=round(5*v/maxv) if v else 0
  for j in range(5):
   for k in range(5):
    fill=RED[min(4,j)] if k < n else p["grid"]
    b+=rect(235+j*15,y+3+k*7,10,5,fill)
 b+=text(465,35,"LANGUAGES  /  REPOSITORY MIX",14,p["red"],700)
 lang=d["languages"] or [{"name":"No language data","pct":100}]
 colors=RED+["#777777"]
 shades=["#ff334f","#d72b45","#a52238","#7a1b2c","#4c111c"]
 cumulative=[]; running=0
 for item in lang:
  running+=item["pct"]; cumulative.append(running)
 for i in range(100):
  x=465+(i%10)*18; y=60+(i//10)*18
  idx=next((j for j,limit in enumerate(cumulative) if i < limit),len(cumulative)-1)
  b+=rect(x,y,13,13,shades[idx%len(shades)])
 for i,l in enumerate(lang):
  b+=rect(665,64+i*27,10,10,colors[i%len(colors)])+text(685,74+i*27,f'{l["name"]}  {l["pct"]}%',12,p["fg"])
 return b
def streak(p,d):
 cal=d["calendar"]; days=[day for week in cal["weeks"] for day in week["contributionDays"]][-364:]
 b=text(25,35,"$ git log --contributions --year",16,p["red"],700)
 for i,day in enumerate(days):
  x=25+(i%52)*16; y=62+(i//52)*16
  count=day["contributionCount"]; shade=RED[min(4,count)] if count else p["grid"]
  b+=f'<rect class="pixel" style="animation-delay:{(i%52)*.008:.3f}s" x="{x}" y="{y}" width="11" height="11" rx="2" fill="{shade}"/>'
 counts=[1 if x["contributionCount"]>0 else 0 for x in days]
 current=0
 for active in reversed(counts):
  if active: current+=1
  else: break
 longest=run=0
 for active in counts:
  run=run+1 if active else 0
  longest=max(longest,run)
 b+='<rect class="scan" x="22" y="58" width="14" height="112" rx="4" fill="'+p["red"]+'" opacity=".5"/>'
 b+=text(25,207,f'TOTAL  {cal["totalContributions"]}',12,p["fg"],700)
 b+=text(260,207,f'CURRENT STREAK  {current} days',12,p["muted"])
 b+=text(600,207,f'LONGEST STREAK  {longest} days',12,p["muted"])
 return b
def projects(p,d):
 b=text(25,35,"$ gh repo list --pinned",16,p["red"],700)
 for i,r in enumerate(d["pinned"][:4]):
  x=25+(i%2)*475; y=58+(i//2)*105
  b+=f'<rect x="{x}" y="{y}" width="450" height="88" rx="10" fill="{p["panel"]}" stroke="{p["grid"]}"/>'
  b+=text(x+15,y+24,r["name"][:42],14,p["red"],700)
  b+=text(x+15,y+46,(r.get("description") or "Pinned GitHub repository")[:60],11,p["fg"])
  b+=text(x+15,y+69,("PRIVATE" if r.get("isPrivate") else "PUBLIC")+"  ·  "+((r.get("primaryLanguage") or {}).get("name") or "—"),10,p["muted"])
  b+=text(x+365,y+69,"★ "+str(r.get("stargazerCount",0)),10,p["muted"])
 return b
def footer(p):
 links=[("GITHUB",f"https://github.com/{USER}"),("LINKEDIN","https://www.linkedin.com/in/kotapati-venkata-thrilok-062875264/"),("INSTAGRAM",""),("EMAIL","mailto:thrilokkotapati@gmail.com")]
 b=text(25,35,"$ connect --social",16,p["red"],700)
 for i,(label,url) in enumerate(links):
  x=25+i*240
  b+=f'<rect x="{x}" y="55" width="215" height="52" rx="9" fill="{p["panel"]}" stroke="{p["grid"]}"/>'
  b+=text(x+14,86,label,13,p["fg"],700)
  if url: b+=f'<a href="{esc(url)}"><rect x="{x}" y="55" width="215" height="52" rx="9" fill="transparent"/></a>'
 b+=text(25,145,"$ git push origin main",13,p["muted"])
 b+='<rect x="25" y="160" width="920" height="12" rx="6" fill="'+p["grid"]+'"/><rect class="glow" x="25" y="160" width="920" height="12" rx="6" fill="'+p["red"]+'"/>'
 return b
def main():
 d=github_data()
 save("hero",hero,1000,220,"hero")
 save("about",about,1000,270,"about")
 save("stack",stack,1000,190,"stack")
 save("stats",lambda p:stats(p,d),1000,310,"stats")
 save("streak",lambda p:streak(p,d),1000,230,"streak")
 save("projects",lambda p:projects(p,d),1000,270,"projects")
 save("footer",footer,1000,190,"footer")
 print("Generated 14 theme-aware SVGs from live GitHub data.")
if __name__=="__main__": main()
