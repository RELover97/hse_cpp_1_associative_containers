"""Seminar 2: visual story, same SVG/PNG generator and palette as seminar 1."""
from pathlib import Path
source=Path(__file__).with_name('draw_diagrams.py')
exec(compile(source.read_text().split('\nd=Diagram(',1)[0],str(source),'exec'),globals())

def card(d,x,y,w,h,title,fill=LIGHT):
    d.rect(x,y,w,h,fill);d.text(x+w/2,y+37,title,26,BLUE,True)

def record(d,x,y,w,name,typ,detail):
    d.rect(x,y,w,104,MINT if typ=='File' else LIGHT)
    d.text(x+18,y+31,typ,20,TEAL,True,anchor='start',mono=True)
    d.text(x+18,y+64,name,24,INK,True,anchor='start',mono=True)
    d.text(x+18,y+91,detail,20,MUTED,anchor='start')

def code(d,x,y,lines,size=24,step=36):
    for i,t in enumerate(lines):
        indent=len(t)-len(t.lstrip(' '))
        d.text(x+indent*size*.602,y+i*step,t.lstrip(' '),size,TEAL if t.strip().startswith('//') else INK,anchor='start',mono=True)

d=Diagram('Задача: список содержимого папки','Хотим сохранить один список строк отчёта и позднее вывести их в том же порядке.',570)
card(d,45,140,470,335,'Файловая система')
d.box(165,200,230,58,'project/',LIGHT,size=27,mono=True)
for x,name,det in [(72,'empty.txt','0 B'),(225,'docs/','папка'),(378,'notes.txt','42 B')]:
    d.line(280,258,x+65,312);d.box(x,312,130,60,name,'#ffffff',size=18,mono=True);d.text(x+65,405,det,22,TEAL,True)
d.arrow(515,310,605,310)
card(d,610,140,545,335,'Будущий отчёт')
for i,(name,detail) in enumerate([('empty.txt','0 B'),('docs/','—'),('notes.txt','42 B')]):
    y=204+i*76;d.box(640,y,300,58,name,'#ffffff',size=24,mono=True);d.box(953,y,173,58,detail,MINT if i!=1 else LIGHT,size=24)
d.text(600,525,'Запись — данные о найденном объекте (имя, тип, размер файла), а не открытый файл.',22,INK,True)
d.save('82_variant_problem')

d=Diagram('Общая структура с флагом: в чём недостаток?','vector<T> требует один тип элемента. Попробуем один общий тип TaggedEntry.',570)
card(d,45,140,520,355,'Общая структура')
code(d,70,222,['struct TaggedEntry {','    bool is_folder;','    string name;','    size_t bytes;','};'],25,39)
d.text(305,456,'Поле bytes есть даже у папки.',24,RED,True)
card(d,610,140,545,355,'Два возможных состояния')
d.box(635,205,495,83,'false | empty.txt | 0',MINT,size=23,mono=True)
d.text(882,318,'Пустой файл: размер 0 — нормален.',23,TEAL,True)
d.box(635,343,495,83,'true | docs | 42',PEACH,size=23,mono=True)
d.text(882,455,'У папки не должно быть bytes.',20,RED,True)
d.text(600,540,'Можно проверять флаг вручную, но тип не запрещает лишние поля.',23,MUTED)
d.save('83_variant_tagged')

d=Diagram('Решение: два типа, один vector<Entry>','Entry — общий тип оболочки. В каждом элементе активен либо File, либо Folder.',600)
card(d,45,135,540,180,'File');code(d,80,218,['string name;','size_t bytes;'],26,42)
card(d,615,135,540,180,'Folder');code(d,650,218,['string name;'],26,42)
d.box(225,345,750,62,'using Entry = std::variant<File, Folder>;',MINT,size=23,mono=True)
d.text(600,447,'std::vector<Entry>',26,BLUE,True,mono=True)
for x,name,t,detail in [(45,'empty.txt','File','bytes = 0'),(425,'docs','Folder','нет поля bytes'),(805,'notes.txt','File','bytes = 42')]: record(d,x,465,350,name,t,detail)
d.save('84_variant_solution')

d=Diagram('variant: меняется значение, а не тип переменной','Оболочка остаётся std::variant<int, std::string>. Одновременно активна одна альтернатива.',500)
for x,head,val,idx in [(45,'value = 42','int: 42','index() == 0'),(615,'value = string{"hello"}','string: hello','index() == 1')]:
    card(d,x,145,540,280,head)
    d.box(x+65,225,410,95,val,MINT,size=30,mono=True)
    d.text(x+270,382,idx,27,TEAL,True,mono=True)
d.arrow(585,275,615,275)
d.text(600,467,'Старая альтернатива перестаёт быть активной.',23,MUTED)
d.save('07_variant')

d=Diagram('get и get_if: как получить активное значение?','value хранит строку hello; index() == 1. Проверим два разных запрошенных типа.',500)
for x,title,good,bad in [(45,'std::get<T>','get<string>(value) → ссылка','get<int>(value) → исключение'),(615,'std::get_if<T>','get_if<string>(&value) → указатель','get_if<int>(&value) → nullptr')]:
    card(d,x,145,540,285,title)
    d.box(x+20,220,500,66,good,MINT,size=20,mono=True)
    d.box(x+20,310,500,66,bad,PEACH,size=20,mono=True)
d.text(600,467,'get_if удобно использовать в условии if: сначала проверка, затем доступ.',23,MUTED)
d.save('47_variant_steps')

d=Diagram('std::visit: один вызов — разные перегрузки','PrintEntry — обычный функтор с двумя operator(). Variant хранит индекс активного типа.',585)
for x,t,name,idx in [(45,'File','notes.txt · 42 B','0'),(615,'Folder','docs/','1')]:
    card(d,x,135,540,360,t)
    d.box(x+75,194,390,60,name,'#ffffff',size=27)
    d.text(x+270,286,'index() == '+idx,25,TEAL,True,mono=True)
    d.arrow(x+270,299,x+270,337)
    d.box(x+22,340,496,63,'operator()(const '+t+' &)',MINT,size=23,mono=True)
    d.text(x+270,456,'Выбрана перегрузка для '+t,23,TEAL,True)
d.text(600,548,'std::visit(PrintEntry{}, entry) → вызывает обработчик активного типа.',25,INK,True,mono=True)
d.save('85_visit_dispatch')

d=Diagram('Что делает visit? Учебная модель','Для двух возможных типов: индекс выбирает вызов get<I>.',590)
d.rect(45,140,735,380,'#f5f8fc')
code(d,72,188,['switch (entry.index()) {','    case 0:','        visitor(std::get<0>(entry));','        return;','','    case 1:','        visitor(std::get<1>(entry));','        return;','}'],24,37)
for y,idx,t in [(230,'0','const File&'),(390,'1','const Folder&')]:
    d.arrow(780,y+35,835,y+35);d.box(835,y,320,70,idx+' → '+t,MINT,size=23,mono=True)
d.text(600,556,'Модель для нормального состояния. При valueless_by_exception visit бросает исключение.',23,MUTED)
d.save('86_visit_model')

d=Diagram('Путь: строка с компонентами, а не открытый файл','fs::path p = "src/main.cpp"; методы выделяют части имени.',500)
for x,w,t,fill in [(155,205,'src/',LIGHT),(360,390,'main',MINT),(750,290,'.cpp',PEACH)]:d.box(x,150,w,86,t,fill,size=37,mono=True)
for y,method,result,x1,x2 in [(285,'filename()','main.cpp',360,1040),(355,'stem()','main',360,750),(425,'extension()','.cpp',750,1040)]:
    d.text(55,y,method,25,BLUE,True,anchor='start',mono=True);d.box(500,y-39,460,56,result,MINT,size=26,mono=True)
d.save('48_path_parts')

d=Diagram('Два способа обхода директории','Схематичный фрагмент demo_tree: подсвечиваем записи, которые посещает итератор.',585)
for x,rec in [(45,False),(615,True)]:
    card(d,x,140,540,375,'recursive_directory_iterator' if rec else 'directory_iterator')
    d.box(x+165,200,210,48,'demo_tree/',LIGHT,size=24,mono=True)
    for xx,t in [(x+25,'docs/'),(x+280,'notes.txt')]:
        d.line(x+270,248,xx+115,288);d.box(xx,288,230,55,t,MINT,size=23,mono=True)
    d.line(x+140,343,x+140,392);d.box(x+25,392,230,55,'notes.txt',MINT if rec else '#ffffff',size=23,mono=True)
    d.text(x+270,490,'Все уровни' if rec else 'Только прямые дети',24,TEAL,True)
d.text(600,557,'Корневой каталог не является результатом обхода. Порядок не гарантирован.',23,MUTED)
d.save('08_filesystem')

d=Diagram('Фильтр .txt: проверяем две вещи','Из каждого directory_entry получаем тип записи и расширение пути.',580)
for i,(name,typ,ext,out) in enumerate([('docs/','каталог','—','пропуск'),('docs/notes.txt','файл','.txt','печать'),('src/main.cpp','файл','.cpp','пропуск'),('notes.txt','файл','.txt','печать')]):
    y=180+i*83
    for x,w,t,fill in [(45,320,name,LIGHT),(385,200,typ,LIGHT),(605,200,ext,LIGHT),(825,330,out,MINT if out=='печать' else PEACH)]:d.box(x,y,w,62,t,fill,size=24,mono=x<365 or x==605)
for x,t in [(205,'Запись'),(485,'Тип'),(705,'Расширение'),(990,'Действие')]:d.text(x,151,t,25,BLUE,True)
d.text(600,548,'Печатаем только обычные файлы с .txt; символические ссылки пропускаем.',23,MUTED)
d.save('49_fs_steps')

d=Diagram('Файловая система: как обработать ошибку?','Путь может не существовать, каталог может стать недоступным во время обхода.',465)
d.box(45,160,305,76,'directory_iterator',LIGHT,size=24,mono=True);d.arrow(350,198,445,198)
d.box(450,160,300,76,'Успех / ошибка?',LIGHT,size=25)
d.arrow(750,198,835,198);d.box(840,160,315,76,'Получаем записи',MINT,size=24)
d.arrow(600,236,600,280);d.box(320,284,560,85,'filesystem_error / error_code',PEACH,size=25,mono=True)
d.text(600,424,'Проверяем результат создания итератора и каждого перехода.',23,MUTED)
d.save('87_filesystem_errors')

d=Diagram('Файловый каталог: обход → записи → индексы','Один обход дерева; дальнейшие запросы работают с готовыми контейнерами.',540)
d.box(45,150,300,88,'filesystem\nобход',LIGHT,size=27);d.arrow(345,194,440,194)
d.box(440,150,715,88,'vector<Entry>  [File | Directory | File]',MINT,size=25,mono=True)
for x,t,sub in [(45,'map','.txt → {2, 17 B}'),(330,'set','{.txt, .cpp, ...}'),(615,'unordered_map','notes.txt → [i, j]'),(900,'unordered_set','{notes.txt}')]:
    d.line(798,238,x+127,320);d.box(x,320,255,105,t+'\n'+sub,LIGHT,size=20,mono=True)
d.text(600,495,'Отчёт, уникальные расширения, поиск имени, повторные имена.',24,TEAL,True)
d.save('09_catalog')

d=Diagram('Два одинаковых имени: индексы растут','Учебный фрагмент: считаем, что в vector пока нет других записей.',570)
for x,num,files,stats,rep in [(45,'1','docs/notes.txt · 6 B','{1, 6 B}','{}'),(615,'2','docs/notes.txt · 6 B\nnotes.txt · 11 B','{2, 17 B}','{notes.txt}')]:
    card(d,x,140,540,365,'После файла '+num)
    d.box(x+20,200,500,90,files,'#ffffff',size=22,mono=True)
    d.text(x+30,327,'stats[.txt] = '+stats,22,INK,anchor='start',mono=True)
    d.text(x+30,379,'by_name[notes.txt] = '+('[0]' if num=='1' else '[0, 1]'),22,TEAL,True,anchor='start',mono=True)
    d.text(x+30,430,'repeated = '+rep,22,INK,anchor='start',mono=True)
d.text(600,548,'Поиск имени возвращает позиции, а visit печатает нужные записи.',23,MUTED)
d.save('50_catalog_steps')

d=Diagram('От задачи к инструментам','Три уровня программы файлового каталога.',475)
for i,(head,body) in enumerate([('Получаем данные','filesystem → путь, тип, размер'),('Храним данные','vector<variant<File, Directory>>'),('Строим индексы','map / set / unordered_map / unordered_set')]):
    y=130+i*105;d.box(45,y,360,78,head,LIGHT,size=27);d.arrow(405,y+39,480,y+39);d.box(480,y,675,78,body,MINT,size=24)
d.save('51_final_summary')
