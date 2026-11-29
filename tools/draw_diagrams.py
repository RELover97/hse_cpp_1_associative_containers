"""Regenerate deterministic teaching diagrams (Python stdlib; CairoSVG optional for PNG)."""
from pathlib import Path
from html import escape
OUT = Path(__file__).resolve().parents[1] / 'illustrations'
OUT.mkdir(exist_ok=True)
BLUE='#245b9e'; TEAL='#087f78'; INK='#142c43'; MUTED='#536a7a'; LIGHT='#eaf2fb'; MINT='#e3f5f0'; RED='#b85237'; PEACH='#fceee8'; LINE='#adbfcd'
class Diagram:
    def __init__(self,title,subtitle,h=480):
        self.h=h; self.parts=[]
        self.parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}"><defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L9 3 L0 6 Z" fill="{MUTED}"/></marker></defs>')
        self.rect(0,0,1200,h,'#ffffff', '#ffffff',0)
        self.rect(0,0,1200,9,BLUE,BLUE,0)
        self.text(42,58,title,36,INK,True,anchor='start')
        self.text(42,94,subtitle,23,MUTED,anchor='start')
    def rect(self,x,y,w,h,fill=LIGHT,stroke=LINE,r=14): self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    def text(self,x,y,t,size=26,color=INK,bold=False,anchor='middle',mono=False):
        self.parts.append(f'<text x="{x}" y="{y}" font-family="{ "DejaVu Sans Mono" if mono else "DejaVu Sans" }" font-size="{size}" font-weight="{ "bold" if bold else "normal" }" text-anchor="{anchor}" fill="{color}">{escape(str(t))}</text>')
    def box(self,x,y,w,h,t,fill=LIGHT,stroke=LINE,size=26,mono=False):
        self.rect(x,y,w,h,fill,stroke)
        lines=t.split('\n'); base=y+h/2-(len(lines)-1)*size*.65+size*.33
        for i,line in enumerate(lines): self.text(x+w/2,base+i*size*1.3,line,size,INK,i==0,mono=mono)
    def arrow(self,x1,y1,x2,y2,color=MUTED): self.parts.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="3" fill="none" marker-end="url(#a)"/>')
    def line(self,x1,y1,x2,y2,color=LINE): self.parts.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="3" fill="none"/>')
    def node(self,x,y,key,fill=LIGHT):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="31" fill="{fill}" stroke="{BLUE if fill==LIGHT else TEAL}" stroke-width="3"/>'); self.text(x,y+9,key,25,INK,True)
    def save(self,name):
        p=OUT/(name+'.svg'); p.write_text(''.join(self.parts)+'</svg>',encoding='utf-8')
        try:
            import cairosvg
            cairosvg.svg2png(url=str(p),write_to=str(p.with_suffix('.png')))
        except ImportError: pass

d=Diagram('Две независимые оси выбора','Что храним? Нужен ли порядок ключей?',420)
d.text(480,155,'Только ключ (множество)',27,BLUE,True); d.text(920,155,'Ключ → значение (словарь)',27,BLUE,True)
for y,label,sub,a,b,fill in [(182,'С порядком','по ключу','std::set\nAnna, Boris','std::map\nAnna → 82',LIGHT),(290,'Без порядка','точный поиск','std::unordered_set\nAnna, Boris','std::unordered_map\nAnna → 82',MINT)]:
    d.text(42,y+35,label,26,INK,True,anchor='start'); d.text(42,y+67,sub,22,MUTED,anchor='start')
    d.box(272,y,412,86,a,fill,size=25,mono=True); d.box(712,y,440,86,b,fill,size=25,mono=True)
d.save('01_container_choice')
d=Diagram('Поиск в дереве','Слева меньшие ключи, справа большие. Ищем ключ 5.',490)
for a,b in [((300,155),(190,250)),((300,155),(410,250)),((190,250),(125,345)),((190,250),(250,345)),((410,250),(350,345)),((410,250),(475,345))]: d.line(*a,*b)
for x,y,k in [(300,155,4),(190,250,2),(410,250,6),(125,345,1),(250,345,3),(350,345,5),(475,345,7)]: d.node(x,y,k,MINT if k in [4,6,5] else LIGHT)
d.text(300,412,'4 → 6 → 5: три посещения узлов',25,TEAL,True)
d.line(600,120,600,430)
d.text(900,145,'Если дерево выродилось',26,RED,True)
for i in range(5):
    x=730+i*86;y=190+i*46
    if i:d.line(x-86,y-46,x,y)
    d.node(x,y,i+1)
d.text(900,444,'Путь может иметь длину N',25,RED,True)
d.save('02_tree_search')
d=Diagram('Зачем нужна балансировка','Один из способов исправить перекос — поворот. Упорядоченность сохраняется.',430)
for x,y in [(210,142),(290,224)]: d.line(x,y,x+80,y+82)
for x,y,k in [(210,142,1),(290,224,2),(370,306,3)]:d.node(x,y,k)
d.arrow(480,232,680,232);d.text(580,198,'поворот влево',24,TEAL,True)
d.line(890,160,800,280);d.line(890,160,980,280)
for x,y,k in [(890,160,2),(800,280,1),(980,280,3)]:d.node(x,y,k,MINT)
d.text(600,388,'Цель: высота O(log N), а не O(N). Цвета и правила красно-чёрного дерева — далее.',22,MUTED)
d.save('03_balance')
d=Diagram('Хеш-таблица: поиск по ключу','Учебная формула: bucket = h(key) % 7; h(key) = key.',420)
d.box(45,160,180,92,'key = 10',LIGHT,size=25,mono=True);d.arrow(225,206,300,206);d.box(303,160,245,92,'h(10) = 10',LIGHT,size=25,mono=True);d.arrow(548,206,625,206);d.box(628,160,235,92,'10 % 7 = 3',MINT,size=25,mono=True);d.arrow(863,206,960,206);d.box(963,160,192,92,'bucket 3',MINT,size=25,mono=True)
for i in range(7):d.box(85+i*148,300,125,65,str(i),MINT if i==3 else LIGHT,size=26,mono=True)
d.text(600,400,'Хеш подсказывает место поиска; равенство ключей подтверждает результат.',22,MUTED)
d.save('04_hash_lookup')
d=Diagram('Коллизия: два способа хранения','Ключи 10, 17, 24 имеют один исходный индекс: key % 7 = 3.',490)
d.text(45,147,'Separate chaining — цепочки',28,BLUE,True,anchor='start')
for i in range(7):d.box(45+i*95,170,78,64,str(i),MINT if i==3 else LIGHT,size=24,mono=True)
d.line(45+3*95+39,234,45+3*95+39,271);d.box(291,271,88,58,'10',MINT,size=24);d.arrow(379,300,435,300);d.box(438,271,88,58,'17',MINT,size=24);d.arrow(526,300,582,300);d.box(585,271,88,58,'24',MINT,size=24)
d.text(720,209,'Одна корзина',25,TEAL,True,anchor='start');d.text(720,245,'несколько ключей',23,MUTED,anchor='start')
d.text(45,370,'Open addressing — линейное пробирование',27,BLUE,True,anchor='start')
for i in range(7):
    x=45+i*155;d.text(x+65,405,str(i),19,MUTED);d.box(x,414,130,56,{3:'10',4:'17',5:'24'}.get(i,'—'),MINT if i in [3,4,5] else LIGHT,size=24)
d.save('05_collisions')
d=Diagram('Амортизация: редкие дорогие вставки','Модель удвоения массива корзин: стоимость = 1 + число переносов.',465)
# initial capacity 1, insert n at cost 1 + old count when full
cost=[1,2,3,1,5,1,1,1,9,1,1,1,1,1,1,1]
for i,c in enumerate(cost):
    x=78+i*67; height=c*27;d.rect(x,365-height,46,height,PEACH if c>1 else MINT,RED if c>1 else TEAL,3);d.text(x+23,390,i+1,19,MUTED);d.text(x+23,357-height,c,19,RED if c>1 else TEAL,True)
d.line(60,365,1160,365);d.text(600,433,'Всего 16 обычных вставок + 15 переносов = 31 шаг. В среднем < 2 шагов.',24,INK,True)
d.save('06_amortized')
d=Diagram('std::variant — одна активная альтернатива','У объекта известен набор допустимых типов, но выбранный тип меняется во время работы.',430)
d.box(42,132,490,70,'std::variant<int, std::string>',LIGHT,size=26,mono=True)
d.rect(80,233,440,109,LIGHT,BLUE);d.text(300,263,'Хранилище',24,BLUE,True);d.box(105,279,390,44,'int: 42',MINT,size=25,mono=True)
d.box(580,132,570,70,'value = std::string{"hello"}',LIGHT,size=23,mono=True)
d.arrow(520,286,650,286);d.rect(650,233,470,109,LIGHT,BLUE);d.text(885,263,'Хранилище',24,BLUE,True);d.box(680,279,410,44,'string: "hello"',MINT,size=25,mono=True)
d.text(300,380,'index() = 0',24,TEAL,True,mono=True);d.text(885,380,'index() = 1',24,TEAL,True,mono=True)
d.save('07_variant')
d=Diagram('Обход директории','directory_iterator — один уровень; recursive_directory_iterator — все уровни.',500)
d.box(430,120,340,62,'demo_tree/',LIGHT,size=28,mono=True)
for x in [180,600,1020]:d.line(600,182,x,230)
for x,label in [(65,'src/'),(485,'docs/'),(905,'notes.txt')]:d.box(x,230,230,63,label,MINT,size=25,mono=True)
for x in [135,400]:d.line(180,293,x,350)
for x in [690,1010]:d.line(600,293,x,350)
for x,label in [(10,'main.cpp'),(275,'UTIL.HPP'),(565,'README.md'),(885,'notes.txt')]:d.box(x,350,250,62,label,LIGHT,size=24,mono=True)
d.text(600,467,'Фильтр .txt выбирает два файла; одинаковые имена — разные пути.',24,TEAL,True)
d.save('08_filesystem')
d=Diagram('Каталог файлов: как связаны структуры','Один обход файловой системы, затем несколько способов получить ответ.',520)
d.box(40,145,290,86,'filesystem\nобход',LIGHT,size=25);d.arrow(330,188,415,188);d.box(418,145,365,86,'vector<variant>\nзаписи + индексы',MINT,size=25,mono=True)
for x,y in [(185,320),(470,320),(755,320),(1040,320)]:d.line(600,231,x,y)
for x,label,sub in [(45,'map','статистика'),(330,'set','расширения'),(615,'unordered_map','имя → индексы'),(900,'unordered_set','повторные имена')]:
    d.box(x,320,250,95,label+'\n'+sub,LIGHT,size=22)
d.text(600,476,'Отчёт в порядке ключей + быстрый точный поиск + хранение разных записей.',23,TEAL,True)
d.save('09_catalog')

# Дополнительные схемы: один рисунок — один механизм.
def tree(d, nodes, edges, marked=()):
    for a,b in edges:
        d.line(*nodes[a], *nodes[b])
    for k,(x,y) in nodes.items():
        d.node(x,y,k,MINT if k in marked else LIGHT)

# Понятия дерева, не смешиваем двоичность с упорядоченностью.
d=Diagram('Дерево, двоичное дерево, BST','Каждое следующее понятие добавляет ограничение.',450)
for off,title,ns,es in [
 (0,'Дерево',{'A':(190,190),'B':(75,290),'C':(190,290),'D':(305,290)},[('A','B'),('A','C'),('A','D')]),
 (400,'Двоичное дерево',{4:(590,190),8:(485,290),2:(695,290)},[(4,8),(4,2)]),
 (800,'Двоичное дерево поиска',{4:(990,190),2:(885,290),8:(1095,290)},[(4,2),(4,8)])]:
    d.text(off+195,145,title,26,BLUE,True);tree(d,ns,es)
d.text(190,370,'Любое число детей',23);d.text(590,370,'Не более двух детей',23);d.text(990,370,'Слева < узла < справа',23)
d.text(600,421,'Корень — верхний узел; лист — узел без детей. Высота — самый длинный путь.',22,MUTED)
d.save('15_tree_types')

d=Diagram('Вставка в BST: ключ 5','Идём по тем же правилам, что при поиске; добавляем лист на пустое место.',470)
for off in (0,600):
    ns={4:(300+off,155),2:(180+off,260),6:(420+off,260)};es=[(4,2),(4,6)]
    if off: ns[5]=(350+off,365);es.append((6,5))
    tree(d,ns,es,(4,6,5))
d.arrow(490,310,700,310);d.text(600,283,'вставка',24,TEAL,True)
d.text(300,435,'5 > 4 → вправо; 5 < 6 → влево',23);d.text(900,435,'Новый лист 5',24,TEAL,True)
d.save('16_tree_insert')

# Three independent deletion cases, tiny before/after trees.
for filename,title,sub,left,le,right,re,foot in [
 ('17_tree_erase_leaf','Удаление листа: ключ 2','У листа нет детей: достаточно убрать связь с родителем.',{4:(260,170),2:(150,280),6:(370,280)},[(4,2),(4,6)],{4:(860,170),6:(970,280)},[(4,6)],'Узел 2 исчез; остальные связи не изменились.'),
 ('18_tree_erase_one','Удаление узла с одним ребёнком: ключ 2','Вместо удаляемого узла подключаем его ребёнка.',{4:(260,150),2:(150,245),6:(370,245),3:(220,335)},[(4,2),(4,6),(2,3)],{4:(860,150),3:(750,245),6:(970,245)},[(4,3),(4,6)],'Узел 3 занял место узла 2; порядок сохранился.'),
 ('19_tree_erase_two','Удаление узла с двумя детьми: ключ 4','Выбираем минимальный ключ правого поддерева — 5.',{4:(260,150),2:(150,245),6:(370,245),5:(310,335),7:(435,335)},[(4,2),(4,6),(6,5),(6,7)],{5:(860,150),2:(750,245),6:(970,245),7:(1035,335)},[(5,2),(5,6),(6,7)],'Учебная модель: 5 занимает место 4, прежний узел 5 удалён.')]:
    d=Diagram(title,sub,445);tree(d,left,le);tree(d,right,re,(5,3));d.arrow(500,240,690,240);d.text(600,210,'после',23,TEAL,True);d.text(600,418,foot,24);d.save(filename)

d=Diagram('Обход BST по порядку','Левое поддерево → узел → правое поддерево (in-order).',420)
tree(d,{4:(260,155),2:(150,250),6:(370,250),1:(90,345),3:(210,345),5:(310,345),7:(430,345)},[(4,2),(4,6),(2,1),(2,3),(6,5),(6,7)])
for i in range(7): d.box(570+i*85,230,70,64,str(i+1),MINT,size=27)
d.arrow(465,262,550,262);d.text(870,340,'От меньшего ключа к большему',24,TEAL,True);d.save('20_tree_traversal')

d=Diagram('Итератор — текущая позиция','Не индекс и не обязательно указатель. end() — граница, не элемент.',410)
for i,k in enumerate([10,20,30]):d.box(105+i*250,190,195,80,str(k),MINT if i==1 else LIGHT,size=34)
d.box(855,190,195,80,'end()', '#ffffff',size=28,mono=True)
d.text(202,155,'begin()',26,BLUE,True,mono=True);d.arrow(202,162,202,188)
d.text(452,155,'it',26,TEAL,True,mono=True);d.arrow(452,162,452,188)
d.arrow(550,230,600,230);d.text(575,300,'++it',23,TEAL,True,mono=True)
d.text(452,350,'*it = 20',26,TEAL,True,mono=True);d.text(952,350,'*end() нельзя',24,RED,True,mono=True);d.save('21_iterator')

d=Diagram('Одинаковые ключи, разные хеш-функции','Ключи 10, 20, 30, 40, 50, 60, 70; B = 7, индекс = h(k) % 7.',470)
for y,label,values in [(165,'h(k) = k',[1]*7),(300,'h(k) = k % 10',[7,0,0,0,0,0,0])]:
    d.text(42,y+38,label,25,BLUE,True,anchor='start',mono=True)
    for i,v in enumerate(values):d.box(365+i*115,y,100,70,f'{i}: {v}',MINT if v==1 else PEACH if v>1 else LIGHT,size=24,mono=True)
d.text(600,430,'В первой строке по одному ключу на корзину, во второй все семь в корзине 0.',23,MUTED);d.save('22_hash_quality')

d=Diagram('Rehash: меняется число корзин','Учебная формула h(k)=k, bucket=h(k)%B. Ключи не меняются.',510)
for y,B,vals in [(155,4,{1:'1, 5, 9',2:'2'}),(330,8,{1:'1, 9',2:'2',5:'5'})]:
    d.text(50,y+42,f'B = {B}',25,BLUE,True,anchor='start',mono=True)
    for i in range(B):
        w=110 if B==8 else 220;x=225+i*(w+6)
        d.box(x,y,w,80,f'{i}\n{vals.get(i,"—")}',MINT if i in vals else LIGHT,size=22,mono=True)
d.arrow(600,245,600,315);d.text(790,282,'rehash: 5 % 8 = 5',24,TEAL,True,mono=True)
d.text(600,480,'N = 4; нагрузка 4/4 = 1 → 4/8 = 0,5. Корзины пересчитаны.',24);d.save('23_rehash_buckets')

d=Diagram('Как растёт стоимость','N увеличивается, считаем операции, а не секунды.',450)
for i,(name,nums) in enumerate([('O(1)',[1,1,1]),('O(log N)',[3,6,9]),('O(N)',[8,64,512]),('O(N²)',[64,4096,262144])]):
    y=155+i*63;d.text(50,y+25,name,26,BLUE,True,anchor='start',mono=True)
    for j,v in enumerate(nums):d.box(285+j*290,y,240,48,str(v),LIGHT,size=23,mono=True)
for j,n in enumerate([8,64,512]):d.text(405+j*290,138,f'N = {n}',22,TEAL,True,mono=True)
d.text(600,430,'Это иллюстративные функции роста, а не измерения и не точные цены алгоритмов.',22,MUTED);d.save('24_big_o')

d=Diagram('Левый поворот: перенос поддерева','Ключ 3 находится между 2 и 4, поэтому после поворота остаётся между ними.',470)
tree(d,{2:(260,155),1:(150,245),4:(370,245),3:(305,345),5:(435,345)},[(2,1),(2,4),(4,3),(4,5)],(3,))
tree(d,{4:(860,155),2:(750,245),5:(970,245),1:(685,345),3:(815,345)},[(4,2),(4,5),(2,1),(2,3)],(3,))
d.arrow(490,238,680,238);d.text(585,208,'поворот',24,TEAL,True)
d.text(600,435,'Поддерево с корнем 3: было левым у 4, стало правым у 2.',24,TEAL,True);d.save('25_rotation_subtree')
