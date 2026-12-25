"""Схемы C4 стенда: python3 docs/c4/render.py docs/c4 пишет SVG."""
import sys, os
from html import escape as e
out=sys.argv[1]
PERSON,SYS,CONT,EXT=("#08427B","#052E56"),("#1168BD","#0B4884"),("#438DD5","#2E6295"),("#8C8496","#6B6477")
# Вики, которых на стенде ещё нет: светлая заливка и тёмный текст.
MORE,MOREX=("#E3EEFA","#2E6295","#1B3A5C"),("#ECEAEE","#6B6477","#3E3947")
W=320;H=160
class D:
    def __init__(s,w,h): s.w,s.h,s.a=w,h,[]
    def t(s,x,y,txt,size=15,color="#fff",bold=False,anchor="middle"):
        s.a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{700 if bold else 400}">{e(txt)}</text>')
    def body(s,x,y,name,typ,desc,w=W,color="#fff"):
        s.t(x+w/2,y+36,name,20,color,True); s.t(x+w/2,y+57,typ,13,color)
        for i,l in enumerate(desc): s.t(x+w/2,y+86+i*20,l,color=color)
    def box(s,x,y,c,name,typ,desc,h=H):
        s.a.append(f'<rect x="{x}" y="{y}" width="{W}" height="{h}" rx="3" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/>'); s.body(x,y,name,typ,desc,color=(*c,"#fff")[2])
    def db(s,x,y,c,name,typ,desc,h=H):
        r=14
        s.a.append(f'<path d="M{x} {y+r} A{W/2} {r} 0 0 1 {x+W} {y+r} V{y+h-r} A{W/2} {r} 0 0 1 {x} {y+h-r} Z" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/><path d="M{x} {y+r} A{W/2} {r} 0 0 0 {x+W} {y+r}" fill="none" stroke="{c[1]}" stroke-width="2"/>'); s.body(x,y+16,name,typ,desc,color=(*c,"#fff")[2])
    def person(s,x,y,name,typ,desc):
        c=PERSON
        s.a.append(f'<circle cx="{x+W/2}" cy="{y+38}" r="38" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/><rect x="{x}" y="{y+66}" width="{W}" height="134" rx="34" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/>'); s.body(x,y+62,name,typ,desc)
    def rel(s,x1,y1,x2,y2,lines,tech,lx=None,ly=None):
        s.a.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#555" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#m)"/>')
        s.label((x1+x2)/2 if lx is None else lx,(y1+y2)/2 if ly is None else ly,lines,tech)
    def elbow(s,x1,y1,x2,y2,lines,tech,ly):
        s.a.append(f'<path d="M{x1} {y1} H{x2} V{y2}" fill="none" stroke="#555" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#m)"/>'); s.label(x2,ly,lines,tech)
    def label(s,lx,ly,lines,tech):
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
            elif c==MORE: s.a.append(f'<rect x="{x}" y="{yy}" width="30" height="18" fill="{c[0]}" stroke="{c[1]}"/>')
            elif c=="d": s.a.append(f'<path d="M{x} {yy+3} a15 3 0 0 1 30 0 v12 a15 3 0 0 1 -30 0 Z" fill="{CONT[0]}" stroke="{CONT[1]}"/>')
            else: s.a.append(f'<rect x="{x}" y="{yy}" width="30" height="18" fill="{c[0]}" stroke="{c[1]}"/>')
            s.t(x+42,yy+14,l,13.5,"#333",False,"start")
    def save(s,n,about):
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{e(about)}" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" font-family="Helvetica Neue,Arial,sans-serif"><defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#555"/></marker></defs><rect width="100%" height="100%" fill="#fff"/>{"".join(s.a)}</svg>'
        open(os.path.join(out,n+".svg"),"w").write(svg)
U=("Пользователь","[Person]",["Спрашивает о содержимом вики","и смотрит, на что опирается ответ"])
DSH=("DeepSeek Harness","[Software System]",["Агент сотрудника: ведёт диалог,","сам решает, когда вызвать","инструменты вики"])
ZAI=("z.ai","[Software System]",["Облачный API моделей GLM:","glm-5.3 и glm-5.3-flash"])
GH=("Git-сервер","[Software System]",["Хранит репозитории вики,","у каждой вики свой.","На стенде это GitHub"])
d=D(1300,1130); d.title("[System Context] llm-wiki-demo-team","Кто пользуется стендом и от каких систем он зависит")
d.person(490,100,*U); d.rel(650,300,650,400,["Задаёт вопросы"],["[CLI или веб-интерфейс]"])
d.box(490,400,EXT,*DSH); d.rel(650,560,650,680,["Запрашивает ответы модели","и вызывает инструменты вики"],["[JSON/HTTP и MCP]"])
d.a.append('<path d="M490 220 H300 V760 H490" fill="none" stroke="#555" stroke-width="2" stroke-dasharray="7 5" marker-end="url(#m)"/>')
d.label(300,480,["Открывает картинки","и скачивает документы"],["[HTTPS, подписанная ссылка]"])
d.box(490,680,SYS,"llm-wiki-demo-team","[Software System]",["Даёт сотруднику по его ключу","доступ к модели и к тем вики,","которые ему разрешены"])
d.rel(560,840,330,940,["Передаёт запросы к модели"],["[JSON/HTTPS]"],lx=400,ly=884)
d.rel(740,840,970,940,["Забирает каждую вики"],["[Git/HTTPS]"],lx=890,ly=884)
d.box(120,940,EXT,*ZAI); d.box(860,940,EXT,*GH)
d.legend(960,130,[(PERSON,"Person"),(SYS,"Software System: стенд"),(EXT,"Software System: внешняя"),("r","Связь [технология]")])
d.save("c4-1-context","Контекст стенда: сотрудник, агент, стенд, z.ai и Git-сервер с репозиториями вики")

d=D(1560,2280); d.title("[Containers] llm-wiki-demo-team: N вики на одной виртуальной машине","LiteLLM и прокси общие. Каждая вики — свой Compose-проект из одинаковых контейнеров, новая не меняет остальные")
A,B,C=140,620,1100
M=W/2
d.person(B,100,*U); d.rel(B+M,300,B+M,390,["Задаёт вопросы"],["[CLI или веб-интерфейс]"])
d.box(B,390,EXT,*DSH); d.box(A,390,EXT,*ZAI)
d.boundary(50,630,1460,1385,"Одна виртуальная машина с Docker","[llm-wiki-demo-team, Software System]",top=True)
d.rel(B+60,550,B+60,700,["Запрашивает","ответы модели"],["[JSON/HTTP]"],lx=B+50,ly=596); d.rel(B+260,550,B+260,700,["Вызывает","инструменты вики"],["[MCP/HTTP]"],lx=B+275,ly=596)
d.rel(B,735,A+M,550,["Передаёт запросы","к модели"],["[JSON/HTTPS]"],lx=A+M+95,ly=596)
d.box(B,700,CONT,"LiteLLM Proxy","[Container: Python, LiteLLM 1.114.2]",["Проверяет виртуальный ключ,","пускает к моделям и к тем вики,","которые этому ключу разрешены"])
d.db(A,700,CONT,"База LiteLLM","[Container: PostgreSQL]",["Виртуальные ключи, их права","и учёт расхода"])
d.rel(B,810,A+W,810,["Читает","и пишет"],["[SQL/TCP]"])
# Общий прокси: два контейнера с одним Caddyfile.
d.boundary(75,980,1410,230,"Общий прокси","[один на все вики машины]",top=True)
for k,l in enumerate(["Нужную вики находит по имени","в адресе, список вики не хранит:","/<имя>/mcp — инструменты","/<имя>/files/… — файлы"]): d.t(93,1090+k*22,l,15,"#333",anchor="start")
d.box(B,1015,CONT,"Caddy: инструменты","[Container: Go, Caddy 2.11.9]",["Проверяет токен LiteLLM.","Порт закрыт снаружи:","виден только LiteLLM"])
d.box(C,1015,CONT,"Caddy: файлы","[Container: Go, Caddy 2.11.9]",["Отдаёт браузеру картинки","и документы с TLS. Доступ даёт","подпись, её проверяет вика"])
d.rel(B+M,860,B+M,1015,["Вызывает инструменты","каждой вики"],["[MCP/HTTP с токеном]"],ly=930)
d.elbow(B+W,215,C+M,1015,["Открывает картинки","и скачивает документы"],["[HTTPS, порт 8444]"],480)
# Проекты вики.
for x,c,x2,slug,typ,repo in [(A,CONT,EXT,"hexlet","[Compose-проект wikis/hexlet]",["Демо-вики hexlet-smm-bible-","llm-wiki-example на GitHub"]),
                    (B,MORE,MOREX,"hr","[пример: копия каталога, wikis/hr]",["Свой репозиторий,","можно закрытый"]),
                    (C,MORE,MOREX,"<имя>","[N-я вики: wikis/<имя>]",["Свой репозиторий,","можно закрытый"])]:
    m=x+M
    d.boundary(x-65,1300,450,695,"Вики "+slug,typ)
    d.rel(m,1210,m,1335,["/"+slug+"/mcp","/"+slug+"/files/…"],["[HTTP]"],ly=1256)
    d.box(x,1335,c,"llm-wiki-mcp","[Container: Go, образ 0.4.0]",["Поиск и чтение этой вики,","ссылки на её картинки","и документы, свой секрет"])
    d.db(x,1570,c,"Файлы вики","[Container: том Docker]",["Текущая ревизия:","Markdown и первоисточники"],h=145)
    d.rel(m,1495,m,1570,["Читает"],["[файлы]"],ly=1525)
    d.box(x,1790,c,"git-sync","[Container: Go, git-sync 4.8.1]",["Раз в 60 секунд забирает","новую ревизию"],h=125)
    d.rel(m,1790,m,1715,["Записывает"],["[файлы]"],ly=1760)
    d.rel(m,1915,m,2110,["Забирает вики"],["[Git/HTTPS]" if c==CONT else "[Git/HTTPS или SSH]"],ly=2057)
    d.box(x,2110,x2,"Репозиторий "+slug,"[Software System]",repo,h=130)
d.legend(60,115,[(PERSON,"Person"),(CONT,"Container: работает на стенде сейчас"),(MORE,"Container: вики, которую можно добавить"),("d","Container: хранилище данных"),(EXT,"Software System: внешняя"),("b","Граница машины, проекта или группы"),("r","Связь [технология]")])
d.save("c4-2-containers","Контейнеры стенда: на одной виртуальной машине общие LiteLLM и прокси Caddy и N независимых Compose-проектов вики")
