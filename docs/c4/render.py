"""Схемы C4 стенда: python3 docs/c4/render.py docs/c4 пишет SVG."""
import sys, os
from html import escape as e
out=sys.argv[1]
PERSON,SYS,CONT,EXT=("#08427B","#052E56"),("#1168BD","#0B4884"),("#438DD5","#2E6295"),("#8C8496","#6B6477")
W=320;H=160
class D:
    def __init__(s,w,h): s.w,s.h,s.a=w,h,[]
    def t(s,x,y,txt,size=15,color="#fff",bold=False,anchor="middle"):
        s.a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{700 if bold else 400}">{e(txt)}</text>')
    def body(s,x,y,name,typ,desc,w=W):
        s.t(x+w/2,y+36,name,20,bold=True); s.t(x+w/2,y+57,typ,13)
        for i,l in enumerate(desc): s.t(x+w/2,y+86+i*20,l)
    def box(s,x,y,c,name,typ,desc,h=H):
        s.a.append(f'<rect x="{x}" y="{y}" width="{W}" height="{h}" rx="3" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/>'); s.body(x,y,name,typ,desc)
    def db(s,x,y,c,name,typ,desc,h=H):
        r=14
        s.a.append(f'<path d="M{x} {y+r} A{W/2} {r} 0 0 1 {x+W} {y+r} V{y+h-r} A{W/2} {r} 0 0 1 {x} {y+h-r} Z" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/><path d="M{x} {y+r} A{W/2} {r} 0 0 0 {x+W} {y+r}" fill="none" stroke="{c[1]}" stroke-width="2"/>'); s.body(x,y+16,name,typ,desc)
    def person(s,x,y,name,typ,desc):
        c=PERSON
        s.a.append(f'<circle cx="{x+W/2}" cy="{y+38}" r="38" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/><rect x="{x}" y="{y+66}" width="{W}" height="134" rx="34" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/>'); s.body(x,y+62,name,typ,desc)
    def rel(s,x1,y1,x2,y2,lines,tech,lx=None,ly=None):
        s.a.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#555" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#m)"/>')
        lx=(x1+x2)/2 if lx is None else lx; ly=(y1+y2)/2 if ly is None else ly
        n=len(lines)+len(tech); w=max([len(l)*8.2 for l in lines]+[len(l)*7.2 for l in tech])+10; h=n*18+6
        s.a.append(f'<rect x="{lx-w/2}" y="{ly-h/2}" width="{w}" height="{h}" fill="#fff"/>')
        for i,l in enumerate(lines+tech): s.t(lx,ly-h/2+17+i*18,l,14 if i<len(lines) else 12.5,"#333",i<len(lines))
    def boundary(s,x,y,w,h,name,typ,top=False):
        s.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#444" stroke-width="2" stroke-dasharray="10 7"/>')
        ty=y+30 if top else y+h-36
        s.t(x+18,ty,name,18,"#333",True,"start"); s.t(x+18,ty+21,typ,13,"#333",False,"start")
    def title(s,a,b): s.t(60,48,a,26,"#222",True,"start"); s.t(60,74,b,15,"#555",False,"start")
    def legend(s,x,y,items):
        s.t(x,y,"Легенда",15,"#222",True,"start")
        for i,(c,l) in enumerate(items):
            yy=y+14+i*28
            if c=="b": s.a.append(f'<rect x="{x}" y="{yy}" width="30" height="18" fill="none" stroke="#444" stroke-width="2" stroke-dasharray="5 4"/>')
            elif c=="r": s.a.append(f'<line x1="{x}" y1="{yy+9}" x2="{x+30}" y2="{yy+9}" stroke="#555" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#m)"/>')
            elif c=="d": s.a.append(f'<path d="M{x} {yy+3} a15 3 0 0 1 30 0 v12 a15 3 0 0 1 -30 0 Z" fill="{CONT[0]}" stroke="{CONT[1]}"/>')
            else: s.a.append(f'<rect x="{x}" y="{yy}" width="30" height="18" fill="{c[0]}" stroke="{c[1]}"/>')
            s.t(x+42,yy+14,l,13.5,"#333",False,"start")
    def save(s,n):
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" font-family="Helvetica Neue,Arial,sans-serif"><defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#555"/></marker></defs><rect width="100%" height="100%" fill="#fff"/>{"".join(s.a)}</svg>'
        open(os.path.join(out,n+".svg"),"w").write(svg)
U=("Пользователь","[Person]",["Спрашивает о содержимом вики","и смотрит, на что опирается ответ"])
DSH=("DeepSeek Harness","[Software System]",["Агент сотрудника: ведёт диалог,","сам решает, когда вызвать","инструменты вики"])
ZAI=("z.ai","[Software System]",["Облачный API моделей GLM:","glm-5.3 и glm-5.3-flash"])
GH=("GitHub","[Software System]",["Хранит демо-вики","hexlet-smm-bible-","llm-wiki-example"])
d=D(1300,1130); d.title("[System Context] llm-wiki-demo-team","Кто пользуется стендом и от каких систем он зависит")
d.person(490,100,*U); d.rel(650,300,650,400,["Задаёт вопросы"],["[CLI или веб-интерфейс]"])
d.box(490,400,EXT,*DSH); d.rel(650,560,650,680,["Запрашивает ответы модели","и вызывает инструменты вики"],["[JSON/HTTP и MCP]"])
d.box(490,680,SYS,"llm-wiki-demo-team","[Software System]",["Даёт сотруднику по его ключу","доступ к модели и, если","разрешено, к вики"])
d.rel(560,840,330,940,["Передаёт запросы к модели"],["[JSON/HTTPS]"],lx=400,ly=884)
d.rel(740,840,970,940,["Забирает вики"],["[Git/HTTPS]"],lx=890,ly=884)
d.box(120,940,EXT,*ZAI); d.box(860,940,EXT,*GH)
d.legend(960,130,[(PERSON,"Person"),(SYS,"Software System: стенд"),(EXT,"Software System: внешняя"),("r","Связь [технология]")]); d.save("c4-1-context")
d=D(1560,1870); d.title("[Containers] llm-wiki-demo-team","Из чего состоит стенд. Все контейнеры запускает Docker Compose")
A,B,C=90,620,1150
d.person(B,100,*U); d.rel(B+160,300,B+160,390,["Задаёт вопросы"],["[CLI или веб-интерфейс]"])
d.box(B,390,EXT,*DSH)
d.rel(B+50,550,B+50,690,["Запрашивает","ответы модели"],["[JSON/HTTP]"],lx=B+40,ly=598); d.rel(B+270,550,B+270,690,["Вызывает","инструменты вики"],["[MCP/HTTP]"],lx=B+280,ly=598)
d.boundary(50,640,1460,920,"llm-wiki-demo-team","[Software System]")
d.boundary(608,978,882,512,"Вики hexlet","[Compose-проект, свой у каждой вики]",top=True)
d.box(B,690,CONT,"LiteLLM Proxy","[Container: Python, LiteLLM 1.114.2]",["Единственная точка входа:","проверяет виртуальный ключ,","маршрутизирует модель и MCP"])
d.db(A,690,CONT,"База LiteLLM","[Container: PostgreSQL]",["Виртуальные ключи, их права","и учёт расхода"])
d.box(C,690,CONT,"Caddy","[Container: Go, Caddy 2.11.9]",["Прокси вики: проверяет токен","LiteLLM и по имени в адресе","находит нужную вики"])
d.box(C,1000,CONT,"llm-wiki-mcp","[Container: Go, образ 0.3.0]",["Инструменты wiki_overview,","wiki_search и wiki_read.","Своей аутентификации нет"])
d.rel(B,770,A+W,770,["Читает","и пишет"],["[SQL/TCP]"]); d.rel(B+W,770,C,770,["Вызывает","инструменты вики"],["[MCP/HTTP]"])
d.rel(C+160,850,C+160,1000,["Передаёт запросы","к вики"],["[MCP/HTTP]"])
d.db(C,1310,CONT,"Файлы вики","[Container: том Docker]",["Текущая ревизия вики:","Markdown и первоисточники"])
d.rel(C+160,1160,C+160,1310,["Читает страницы","и источники"],["[файлы, только чтение]"])
d.box(B,1310,CONT,"git-sync","[Container: Go, git-sync 4.8.1]",["Раз в 60 секунд проверяет","репозиторий и переключает","вики на новую ревизию"])
d.rel(B+W,1390,C,1390,["Записывает","ревизию"],["[файлы]"])
d.box(A,1660,EXT,*ZAI); d.box(B,1660,EXT,*GH)
d.rel(B+40,850,A+220,1660,["Передаёт запросы","к модели"],["[JSON/HTTPS]"]); d.rel(B+160,1470,B+160,1660,["Забирает вики"],["[Git/HTTPS]"],ly=1605)
d.legend(1200,1650,[(PERSON,"Person"),(CONT,"Container"),("d","Container: хранилище данных"),(EXT,"Software System: внешняя"),("b","Граница системы или Compose-проекта"),("r","Связь [технология]")]); d.save("c4-2-containers")
