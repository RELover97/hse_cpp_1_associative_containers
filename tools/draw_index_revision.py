"""Seminar 2: filesystem-specific alternatives and search index."""
from pathlib import Path
source=Path(__file__).with_name('draw_diagrams.py')
exec(compile(source.read_text().split('\nd=Diagram(',1)[0],str(source),'exec'),globals())

def card(d,x,y,w,h,title,fill=LIGHT):
    d.rect(x,y,w,h,fill)
    d.text(x+w/2,y+37,title,25,BLUE,True)

def code(d,x,y,lines,size=24,step=36):
    for i,t in enumerate(lines):
        n=len(t)-len(t.lstrip(' '))
        d.text(x+n*size*.602,y+i*step,t.lstrip(' '),size,TEAL if t.strip().startswith('//') else INK,anchor='start',mono=True)

D=Diagram('Файловый менеджер: свойства и раскрытие','Сохраняем снимок, чтобы показывать данные без повторного чтения диска.',565)
card(D,45,135,540,360,'Выбран обычный файл')
D.box(85,197,460,72,'notes.txt', '#ffffff',size=30,mono=True)
D.arrow(315,269,315,318)
D.box(85,320,460,103,'Свойства файла\nРазмер: 42 байта',MINT,size=28)
D.text(315,466,'Не содержит дочерних записей',22,MUTED)
card(D,615,135,540,360,'Выбрана директория')
D.box(655,197,460,72,'docs/', '#ffffff',size=30,mono=True)
D.arrow(885,269,885,318)
D.box(655,320,460,103,'guide.pdf\nreadme.md',MINT,size=27,mono=True)
D.text(885,466,'Раскрываем список детей',22,TEAL,True)
D.text(600,538,'Один список объектов — два разных набора данных и действия.',25,INK,True)
D.save('82_variant_problem')

D=Diagram('Общая структура с флагом: где проблема?','Можно хранить всё сразу, но тогда допустимость полей проверяем вручную.',580)
card(D,45,140,540,355,'Один общий тип')
code(D,75,225,['struct TaggedEntry {','    bool is_folder;','    string name;','    size_t bytes;','    vector<string> children;','};'],23,36)
card(D,615,140,540,355,'Ошибочное состояние',PEACH)
D.box(645,205,480,75,'is_folder = false', '#ffffff',size=27,mono=True)
D.box(645,300,480,65,'name = "notes.txt"', '#ffffff',size=25,mono=True)
D.box(645,385,480,65,'children = ["guide.pdf"]',PEACH,size=24,mono=True)
D.text(600,542,'У обычного файла нет детей, но такой код компилируется.',24,RED,True)
D.save('83_variant_tagged')

D=Diagram('variant: один список, два корректных типа','Для каждого типа оставляем данные, необходимые для его обработки.',590)
card(D,45,135,540,180,'File')
code(D,80,223,['string name;','size_t bytes;'],26,43)
card(D,615,135,540,180,'Folder')
code(D,645,223,['string name;','vector<string> children;'],25,43)
D.box(190,340,820,62,'using Entry = std::variant<File, Folder>;',MINT,size=25,mono=True)
D.text(600,442,'std::vector<Entry>',26,BLUE,True,mono=True)
for x,name,detail,fill in [(45,'File: empty.txt','bytes = 0',MINT),(425,'Folder: docs','guide.pdf · readme.md',LIGHT),(805,'File: notes.txt','bytes = 42',MINT)]:
    D.box(x,465,350,90,name+'\n'+detail,fill,size=23)
D.save('84_variant_solution')

D=Diagram('std::visit: выбор действия по активному типу','PrintEntry — функтор с двумя перегрузками operator().',575)
for x,t,idx,value,output in [(45,'File','0','notes.txt · 42 B','Печатаем размер файла'),(615,'Folder','1','docs/ · 2 записи','Печатаем имена детей')]:
    card(D,x,135,540,370,t)
    D.box(x+40,200,460,68,value,'#ffffff',size=27)
    D.text(x+270,310,'index() == '+idx,24,TEAL,True,mono=True)
    D.arrow(x+270,322,x+270,355)
    D.box(x+20,358,500,62,'operator()(const '+t+' &)',MINT,size=23,mono=True)
    D.text(x+270,469,output,24,TEAL,True)
D.text(600,547,'std::visit(PrintEntry{}, entry)',27,INK,True,mono=True)
D.save('85_visit_dispatch')

paths=['docs/notes.txt','src/main.cpp','notes.txt']
D=Diagram('Без индекса: каждый раз перебираем пути','Найти все файлы с именем notes.txt; расположение файлов заранее неизвестно.',500)
D.box(405,130,390,65,'query = "notes.txt"',MINT,size=25,mono=True)
for i,path in enumerate(paths):
    x=45+i*380
    D.arrow(600,195,x+175,229)
    D.text(x+175,258,'entries['+str(i)+']',23,BLUE,True,mono=True)
    D.box(x,270,350,70,path,LIGHT,size=23,mono=True)
    D.box(x+40,365,270,55,'совпадение' if i!=1 else 'не совпадает',MINT if i!=1 else PEACH,size=23)
D.text(600,469,'3 проверки для 3 путей; N проверок для N путей.',24,INK,True)
D.save('88_index_linear')

D=Diagram('Строим поисковый индекс один раз','by_name — словарь: имя файла → все позиции с таким именем.',620)
for x,t in [(45,'Позиция в vector'),(402.5,'Имя (ключ)'),(815,'by_name после вставки')]: D.text(x+170,152,t,24,BLUE,True)
for i,(path,name,result) in enumerate(zip(paths,['notes.txt','main.cpp','notes.txt'],['notes.txt → [0]','main.cpp → [1]','notes.txt → [0, 2]'])):
    y=180+i*120
    D.box(45,y,340,78,str(i)+' | '+path,LIGHT,size=22,mono=True)
    D.arrow(385,y+39,425,y+39)
    D.box(430,y,285,78,name,LIGHT,size=24,mono=True)
    D.arrow(715,y+39,810,y+39)
    D.box(815,y,340,78,result,MINT,size=23,mono=True)
D.text(600,565,'by_name[name].push_back(position);',27,TEAL,True,mono=True)
D.text(600,599,'Храним все совпадения, а не только последнее.',23,MUTED)
D.save('89_index_build')

D=Diagram('Поиск через индекс: сразу к нужным записям','Словарь хранит номера позиций, а не копии путей или файлов.',575)
D.box(45,135,470,68,'by_name.find("notes.txt")',LIGHT,size=25,mono=True)
D.arrow(280,203,280,275)
D.box(45,278,470,85,'notes.txt → [0, 2]',MINT,size=30,mono=True)
for i,path in enumerate(paths):
    y=157+i*110
    D.box(700,y,455,78,str(i)+' | '+path,MINT if i!=1 else LIGHT,size=25,mono=True)
    if i!=1:D.arrow(515,320,700,y+39,TEAL)
    else:D.text(927,y+103,'не читаем',21,MUTED)
D.text(600,475,'1 поиск по ключу + 2 обращения по позициям',26,TEAL,True)
D.text(600,532,'Ожидаемо O(1 + K), где K — количество совпадений.',24,INK)
D.save('90_index_lookup')

D=Diagram('«Индекс»: три разных понятия','Не путать номер альтернативы, позицию вектора и структуру для поиска.',525)
for i,(head,expr,note) in enumerate([('Номер типа в variant','entry.index() == 1','Активна альтернатива Folder'),('Позиция записи в vector','entries[2]','Третья запись в списке'),('Поисковый индекс','by_name["notes.txt"] → [0, 2]','Словарь направляет к позициям')]):
    y=130+i*115
    D.box(45,y,370,85,head,LIGHT,size=23)
    D.box(435,y,720,85,expr+'\n'+note,MINT,size=24)
D.text(600,504,'В файловом каталоге by_name — поисковый индекс.',23,INK,True)
D.save('91_index_terms')

D=Diagram('Файловый каталог: как обрабатываем объект?','recursive_directory_iterator посещает записи дерева; тип определяет действия.',555)
card(D,45,135,540,355,'Обычный файл')
D.box(85,195,460,62,'file_size()', '#ffffff',size=25,mono=True)
D.arrow(315,257,315,290)
D.box(85,292,460,64,'File{path, bytes}',MINT,size=25,mono=True)
D.arrow(315,356,315,389)
D.box(85,392,460,65,'entries + by_name + stats',MINT,size=23,mono=True)
card(D,615,135,540,355,'Директория')
D.box(655,195,460,62,'directory_iterator(path)', '#ffffff',size=24,mono=True)
D.arrow(885,257,885,290)
D.box(655,292,460,64,'Directory{path, children}',MINT,size=24,mono=True)
D.arrow(885,356,885,389)
D.box(655,392,460,65,'entries',MINT,size=25,mono=True)
D.text(600,527,'Папки занимают позиции, но поиск by_name индексирует только файлы.',23,INK,True)
D.save('92_catalog_directory')

D=Diagram('Файловый каталог: снимок и структуры для запросов','Условный пример из трёх записей; не обещание порядка обхода.',735)
D.box(45,130,1110,62,'using Entry = std::variant<File, Directory>;',LIGHT,size=27,mono=True)
D.text(600,220,'Два допустимых типа: File — 0, Directory — 1.',24,BLUE,True)
D.box(45,252,225,112,'filesystem\nобход',LIGHT,size=26)
D.arrow(270,308,315,308)
D.text(735,266,'vector<Entry> entries — три объекта',25,BLUE,True,mono=True)
for x,i,path,typ,alt in [(315,0,'docs/notes.txt','File',0),(600,1,'src/','Directory',1),(885,2,'notes.txt','File',0)]:
    D.rect(x,280,270,145,MINT if alt==0 else LIGHT)
    D.text(x+135,308,'entries['+str(i)+']',22,BLUE,True,mono=True)
    D.text(x+135,342,path,24,INK,True,mono=True)
    D.text(x+135,374,typ,24,INK,True,mono=True)
    D.text(x+135,406,'index() == '+str(alt),21,TEAL,True,mono=True)
D.text(600,459,'File встречается дважды: это два разных файла, а не два типа.',25,TEAL,True)
for x,t,sub in [(45,'map','.txt → {2, 17 B}'),(330,'set','{.txt}'),(615,'unordered_map','notes.txt → [0, 2]'),(900,'unordered_set','{notes.txt}')]:
    D.line(735,474,x+127,520)
    D.box(x,520,255,102,t+'\n'+sub,LIGHT,size=20,mono=True)
D.text(600,668,'Статистика · расширения · поисковый индекс · повторные имена',24,TEAL,True)
D.text(600,707,'В by_name хранятся позиции в vector, а не номера альтернатив variant.',22,MUTED)
D.save('09_catalog')

D=Diagram('variant::index() — номер активной альтернативы','Нумерация определяется порядком типов в шаблоне, начиная с нуля.',590)
D.box(45,130,1110,65,'std::variant<int, std::string> value = 42;',LIGHT,size=26,mono=True)
for x,idx,t in [(45,0,'int'),(615,1,'std::string')]:
    D.box(x,220,540,75,str(idx)+'  →  '+t,LIGHT,size=29,mono=True)
for x,val,idx,get in [(45,'42',0,'std::get<0>(value)'),(615,'"hello"',1,'std::get<1>(value)')]:
    D.rect(x,335,540,160,MINT)
    D.text(x+270,374,'Активное значение: '+val,27,INK,True)
    D.text(x+270,425,'value.index() == '+str(idx),27,TEAL,True,mono=True)
    D.text(x+270,469,get,24,INK,False,mono=True)
D.arrow(585,415,615,415)
D.text(600,320,'value = std::string{"hello"};',23,TEAL,True,mono=True)
D.text(600,540,'Тип переменной остаётся прежним. Меняется активная альтернатива.',24,INK,True)
D.text(600,573,'index() не является ни значением объекта, ни позицией в vector.',22,MUTED)
D.save('93_variant_index')

D=Diagram('Два одноимённых файла и папка между ними','Пример возможного порядка добавления; реальные позиции зависят от обхода.',590)
for i,(path,t,idx) in enumerate([('docs/notes.txt','File · 6 B','0'),('src/','Directory · дети','1'),('notes.txt','File · 11 B','2')]):
    x=45+i*380
    D.text(x+175,150,'entries['+idx+']',23,BLUE,True,mono=True)
    D.box(x,167,350,105,path+'\n'+t,LIGHT if i==1 else MINT,size=23)
D.box(350,355,500,80,'by_name["notes.txt"] → [0, 2]',MINT,size=25,mono=True)
D.arrow(475,355,220,272,TEAL)
D.arrow(725,355,980,272,TEAL)
D.text(600,478,'stats[".txt"] = {2, 17 B}',25,INK,True,mono=True)
D.text(600,519,'repeated_names = {notes.txt}',25,INK,True,mono=True)
D.text(600,563,'Папка входит в общий список, но не в поисковый индекс файлов.',23,MUTED)
D.save('50_catalog_steps')

D=Diagram('От задачи к инструментам','Три уровня программы файлового каталога.',475)
for i,(head,body) in enumerate([('Получаем данные','filesystem → пути, размеры, дети'),('Храним данные','vector<variant<File, Directory>>'),('Отвечаем на запросы','map / set / unordered_map / unordered_set')]):
    y=130+i*105; D.box(45,y,360,78,head,LIGHT,size=27); D.arrow(405,y+39,480,y+39); D.box(480,y,675,78,body,MINT,size=24)
D.save('51_final_summary')
