"""Visual cards: sparse diagrams, consistent colors, exact SVG/PNG pairs.
Invoked by draw_visual_lesson.py; can also be run independently.
"""
from pathlib import Path
source = Path(__file__).with_name('draw_diagrams.py')
exec(compile(source.read_text().split('\nd=Diagram(',1)[0],str(source),'exec'),globals())


def label(d,x,y,t,size=24,color=INK):
    d.text(x,y,t,size,color,True)

def token(d,x,y,t,fill=MINT,w=74):
    d.box(x-w/2,y-25,w,50,str(t),fill,size=25,mono=True)

def shape(d,x,y,kind,txt=''):
    if kind=='circle':
        d.parts.append(f'<circle cx="{x}" cy="{y}" r="25" fill="{LIGHT}" stroke="{BLUE}" stroke-width="3"/>')
    elif kind=='square':
        d.rect(x-25,y-25,50,50,MINT,TEAL,5)
    else:
        d.parts.append(f'<path d="M{x} {y-28} L{x+29} {y+25} L{x-29} {y+25} Z" fill="{PEACH}" stroke="{RED}" stroke-width="3"/>')
    if txt: label(d,x,y+9,txt,22)

def slots(d,x,y,b,values,active=(),w=106):
    for j in range(b):
        xx=x+j*(w+12)
        d.text(xx+w/2,y-9,j,20,MUTED,mono=True)
        d.box(xx,y,w,58,str(values.get(j,'—')),MINT if j in active else LIGHT,size=24,mono=True)

def card(d,x,y,w,h,title,fill=LIGHT):
    d.rect(x,y,w,h,fill)
    label(d,x+w/2,y+36,title,25,BLUE)

# Container choice matrix
for name in ['01_container_choice','31_life_choice']:
    d=Diagram('Четыре бытовые задачи: ключ, значение и порядок','Выбор по двум независимым признакам.',640)
    for x,t in [(555,'Храним ключ'),(950,'Храним ключ и значение')]:
        d.box(x-190,128,380,66,t,LIGHT,size=26)
    for y,row in [(208,'Элементы\nупорядочены'),(414,'Элементы\nне упорядочены')]:
        d.box(42,y,300,190,row,LIGHT,size=25)
    for x,y,head,example,typ in [(365,208,'Список гостей','Anna · Boris · Ivan','std::set'),(760,208,'Телефонная книга','Anna → 1111','std::map'),(365,414,'Электронные пропуска','301 · 102 · 405','std::unordered_set'),(760,414,'Касса магазина','4051 → 120 ₽','std::unordered_map')]:
        card(d,x,y,380,190,head,MINT)
        d.box(x+20,y+55,340,60,example,'#ffffff',size=24)
        d.text(x+190,y+155,typ,25,TEAL,True,mono=True)
    d.save(name)

# Comparator and its contract
D=Diagram('std::less и std::greater','Компаратор отвечает на один вопрос: a должно идти раньше b?',535)
for x,head,expr,seq in [(45,'std::less<int>','10 < 20 → true',[10,20,30]),(615,'std::greater<int>','10 > 20 → false',[30,20,10])]:
    card(D,x,135,540,335,head)
    D.text(x+270,227,expr,29,INK,True,mono=True)
    for i,v in enumerate(seq):
        xx=x+115+i*155;token(D,xx,321,v,w=104)
        if i<2:D.arrow(xx+55,321,xx+99,321)
    D.text(x+270,423,'Порядок обхода',25,TEAL,True)
D.text(600,510,'std::set<int> = std::set<int, std::less<int>>  (один и тот же тип)',23,INK,mono=True);D.save('27_default_compare')
D=Diagram('Компаратор: строгий слабый порядок','comp(a,b) означает «a раньше b». Требования должны выполняться для всех ключей.',620)
for x,y,head,formula,note in [(45,135,'1. Иррефлексивность','!comp(a,a)','5 < 5 — false'),(615,135,'2. Асимметрия','a ≺ b  ⇒  !(b ≺ a)','2 < 5, но не 5 < 2'),(45,350,'3. Транзитивность порядка','a ≺ b, b ≺ c  ⇒  a ≺ c','2 → 5 → 8, значит 2 → 8'),(615,350,'4. Транзитивность эквивалентности','a ~ b, b ~ c  ⇒  a ~ c','~ означает !comp(a,b) && !comp(b,a)')]:
    card(D,x,y,540,190,head)
    D.text(x+270,y+92,formula,25,TEAL,True)
    D.text(x+270,y+145,note,21,INK)
D.text(600,584,'Нельзя использовать <= или >=: comp(a,a) станет true.',25,RED,True);D.save('56_comparator_requirements')
D=Diagram('Эквивалентность ключей — не обязательно ==','set считает ключи одинаковыми, если ни один не предшествует другому.',465)
for x,head,seq,foot in [(45,'Только баллы',['Anna: 95','Boris: 95'],'Один ключ (95)'),(615,'Баллы, затем имя',['Anna: 95','Boris: 95'],'Два разных ключа')]:
    card(D,x,130,540,270,head)
    for i,t in enumerate(seq): D.box(x+35+i*245,195,225,65,t,'#ffffff',size=24)
    D.text(x+270,310,'≈' if x==45 else 'Anna ≺ Boris',33,TEAL,True)
    D.text(x+270,370,foot,24,INK,True)
D.text(600,443,'Если нужен каждый участник, добавьте уникальный ID как критерий.',23,MUTED);D.save('59_equivalent_keys')

# Allocator lifecycle and minimal container declaration
D=Diagram('Аллокатор: память отдельно от объекта','Контейнер управляет временем жизни; Alloc предоставляет сырую память.',570)
for i,(head,body,fill) in enumerate([('allocate(1)','Сырая память',LIGHT),('construct(...)','Объект T',MINT),('destroy(...)','Сырая память',LIGHT),('deallocate(...)','Память возвращена',PEACH)]):
    x=45+i*285;card(D,x,155,255,270,head,fill)
    if i<3:
        D.rect(x+75,232,105,85,'#ffffff',BLUE,5)
        if i==1: label(D,x+127,288,'T',43,TEAL)
        else:D.text(x+127,285,'···',40,MUTED)
    else:D.text(x+127,285,'∅',48,RED)
    D.text(x+127,375,body,21,INK)
    if i<3:D.arrow(x+255,275,x+282,275)
D.text(600,480,'set<K> → allocator<K>',25,INK,mono=True)
D.text(600,522,'map<K,V> → allocator<pair<const K,V>>',25,INK,mono=True);D.save('30_default_allocator')
D=Diagram('Как задать аллокатор своему контейнеру','Второй аргумент — тип; по умолчанию используется std::allocator<T>.',525)
D.rect(45,130,1110,175,LIGHT)
for i,t in enumerate(['template<class T, class Alloc = std::allocator<T>>','class SimpleBox {','    Alloc alloc_;  // объект выбранного аллокатора','    // ... контейнер использует allocator_traits<Alloc>','};']):D.text(68,160+i*30,t,24,INK,anchor='start',mono=True)
for x,t,sub in [(45,'SimpleBox<int>','std::allocator<int>'),(615,'SimpleBox<int, LoggingAllocator<int>>','LoggingAllocator<int>')]:
    D.box(x,335,540,58,t,LIGHT,size=23,mono=True);D.arrow(x+270,395,x+270,430);D.box(x,435,540,60,sub,MINT,size=24,mono=True)
D.save('60_allocator_template')

# Iterators — conceptual positions, not contiguous memory
D=Diagram('Итератор: позиция, а не номер','Пример обхода std::set<int>{30, 10, 20}. Это схема порядка, не памяти.',475)
for i,t in enumerate([10,20,30,'end()']):
    x=175+i*280;token(D,x,240,t,MINT if i==1 else LIGHT,w=175)
    if i<3:D.arrow(x+92,240,x+185,240)
D.text(175,158,'begin()',28,BLUE,True,mono=True);D.arrow(175,168,175,210)
D.text(455,158,'it',28,TEAL,True,mono=True);D.arrow(455,168,455,210)
D.text(455,330,'*it == 20',28,TEAL,True,mono=True);D.text(595,208,'++it',22,TEAL,True,mono=True)
D.text(1015,330,'Не разыменовывать',23,RED,True)
D.text(600,423,'find(key) возвращает позицию элемента или end().',26,INK,True);D.save('21_iterator')
D=Diagram('Обход: четыре состояния итератора','Пока it != end(), читаем *it и делаем ++it.',610)
for i in range(4):
    y=165+i*112;D.text(50,y+10,'begin()' if i==0 else '++it',26,BLUE,True,anchor='start',mono=True)
    for j,t in enumerate([10,20,30,'end()']):
        x=425+j*185;token(D,x,y,t,(PEACH if j==3 else MINT) if i==j else LIGHT,w=130)
        if i==j:D.text(x,y+48,'↑ it' if j!=3 else '↑ стоп',20,RED if j==3 else TEAL,True)
D.save('54_iterators_steps')

# Hash pipeline: keys remain keys, numeric hashes are only intermediate.
D=Diagram('Хеш-таблица: от ключа к корзине','Учебная модель: Hash выдаёт число, индекс = hash % 5.',650)
for x,t in [(150,'Ключи'),(390,'Hash'),(650,'Индекс корзины'),(990,'Храним ключи')]: label(D,x,145,t,25,BLUE)
for i,(k,h,b,kind) in enumerate([('A',14,4,'circle'),('B',37,2,'square'),('C',22,2,'triangle')]):
    y=228+i*118;shape(D,150,y,kind,k);D.arrow(182,y,335,y);token(D,390,y,h,w=95);D.arrow(445,y,592,y);token(D,650,y,b,w=85)
    D.text(535,y-15,'% 5',21,MUTED,mono=True)
    D.arrow(695,y,840,196+b*76)
for b in range(5):
    y=196+b*76;D.text(860,y+7,b,23,MUTED,mono=True);D.rect(890,y-30,260,60,LIGHT)
    for j,(kind,k) in enumerate({2:[('square','B'),('triangle','C')],4:[('circle','A')]}.get(b,[])):shape(D,950+j*115,y,kind,k)
D.text(600,605,'KeyEqual отличает B от C в корзине 2. Hash не заменяет ключ!',25,TEAL,True);D.save('57_hash_pipeline')
D=Diagram('std::hash<Key>: стандартный функтор','Результат — std::size_t. Конкретные числа зависят от реализации.',475)
D.box(50,190,300,85,'"cat"',LIGHT,size=34,mono=True);D.arrow(350,232,410,232)
D.box(415,175,370,115,'std::hash<std::string>{}\n("cat")',MINT,size=24,mono=True);D.arrow(785,232,840,232);D.box(845,190,300,85,'число size_t',LIGHT,size=29)
D.text(600,355,'Хеш — не номер корзины и не уникальный ID.',28,TEAL,True)
D.text(600,414,'Алгоритм std::hash не стандартизирован; это не криптографический хеш.',22,MUTED);D.save('28_default_hash')
D=Diagram('std::equal_to<Key>: проверка ключа','Обычный предикат использует ==. Поиск по корзине не заменяет равенство.',505)
for x,a,b,result,note in [(45,'cat','cat','true','Дубликат'),(615,'ab','ba','false','Два разных ключа')]:
    card(D,x,140,540,275,note)
    D.box(x+45,205,170,65,a,'#ffffff',size=30,mono=True);D.box(x+325,205,170,65,b,'#ffffff',size=30,mono=True)
    D.text(x+270,248,'==',30,BLUE,True,mono=True);D.text(x+270,340,result,36,TEAL if result=='true' else RED,True,mono=True)
D.text(600,473,'equal(a,b) ⇒ hash(a) == hash(b). Обратное неверно.',25,INK,True,mono=True);D.save('29_default_equal')
D=Diagram('Поиск ключа в хеш-таблице','Учебный пример: h(k)=k, B=7. Ищем 17.',480)
for x,t in [(150,'17'),(440,'h(17) = 17'),(730,'17 % 7 = 3')]:D.box(x-110,145,220,72,t,LIGHT,size=25,mono=True)
D.arrow(260,181,325,181);D.arrow(550,181,615,181);D.arrow(840,181,990,181);D.box(995,145,160,72,'bucket 3',MINT,size=24,mono=True)
D.text(600,270,'Корзина 3',25,BLUE,True)
for i,k in enumerate([10,17,24]):token(D,400+i*200,325,k,MINT if k==17 else LIGHT,w=115)
D.text(400,388,'10 != 17',23,RED,mono=True);D.text(600,388,'17 == 17',23,TEAL,True,mono=True)
D.text(600,450,'Hash выбирает корзину; KeyEqual подтверждает совпадение.',23,INK,True);D.save('04_hash_lookup')
D=Diagram('Хорошее и плохое распределение','Одинаковые ключи: 10, 20, 30, 40, 50, 60, 70. B = 7.',580)
for i,(head,vals) in enumerate([('h(k) = k',[70,50,30,10,60,40,20]),('h(k) = k % 10',[None]*7)]):
    y=160+i*200;D.text(45,y,head,26,BLUE,True,anchor='start',mono=True)
    for j in range(7):
        x=45+j*160;D.text(x+71,y+37,j,20,MUTED);D.box(x,y+46,142,64,str(vals[j]) if vals[j] is not None else ('7 ключей' if j==0 else '—'),MINT if i==0 else PEACH if j==0 else LIGHT,size=24)
    D.text(600,y+153,'По одному ключу в каждой корзине' if i==0 else 'Все ключи в корзине 0 → линейный поиск',25,TEAL if i==0 else RED,True)
D.save('22_hash_quality')
D=Diagram('Хеш строки: порядок символов важен','Учебный пример: коды ASCII a=97, b=98.',555)
for i,(s,a,b,h) in enumerate([('ab',97,98,3105),('ba',98,97,3135)]):
    y=183+i*140;D.box(45,y-35,135,70,s,LIGHT,size=32,mono=True);D.arrow(185,y,245,y);token(D,310,y,a,w=105);D.arrow(365,y,455,y);D.box(460,y-35,370,70,f'{a} * 31 + {b}',LIGHT,size=26,mono=True);D.arrow(835,y,930,y);token(D,1030,y,h,w=155)
D.text(600,430,'Простая сумма: ab → 195, ba → 195 (коллизия).',26,RED,True)
D.text(600,491,'Смешивание различает эти строки, но не устраняет все коллизии.',24,TEAL,True);D.save('53_string_hash')

# Collision diagrams with matching layouts
D=Diagram('Separate chaining: три вставки и поиск','h(k)=k; 10, 17, 24 дают один индекс: k % 7 = 3.',630)
for i,(head,arr) in enumerate([('insert(10)',[10]),('insert(17)',[10,17]),('insert(24)',[10,17,24]),('find(17)',[10,17,24])]):
    y=165+i*112;D.text(45,y+8,head,25,BLUE,True,anchor='start',mono=True);D.box(320,y-29,150,58,'bucket 3',LIGHT,size=22,mono=True);D.arrow(475,y,535,y)
    for j,k in enumerate(arr):token(D,600+j*190,y,k, MINT if i==3 and k==17 or i<3 and j==len(arr)-1 else LIGHT,w=105)
    if i==3:D.text(600,y+45,'≠ 17',20,RED,True);D.text(790,y+45,'= 17, стоп',20,TEAL,True)
D.text(600,606,'В одной корзине хранятся несколько разных ключей.',24,INK,True);D.save('39_chaining_steps')
D=Diagram('Open addressing: линейное пробирование','Учебная таблица из 7 слотов. Стартовый индекс = key % 7.',650)
for i,(head,vals,active) in enumerate([('insert(10)',{3:10},[3]),('insert(17)',{3:10,4:17},[3,4]),('insert(24)',{3:10,4:17,5:24},[3,4,5]),('find(31)',{3:10,4:17,5:24},[3,4,5,6])]):
    y=165+i*116;D.text(45,y+35,head,25,BLUE,True,anchor='start',mono=True);slots(D,310,y,7,vals,active,w=106)
    if i==3:D.text(1090,y+86,'стоп',20,RED,True)
D.text(600,622,'Занято другим ключом → следующий слот. Пусто → ключа нет (без удалений).',22,INK,True);D.save('40_probing_steps')
D=Diagram('Rehash: перераспределяем ключи','Учебная формула bucket = key % B. Число корзин растёт с 4 до 8.',650)
for i,(head,b,arr) in enumerate([('1. Старые корзины',4,{1:'1,5,9',2:'2'}),('2. Выделяем новые',8,{}),('3. Переносим 1 и 2',8,{1:'1',2:'2'}),('4. Переносим 5 и 9',8,{1:'1,9',2:'2',5:'5'})]):
    y=161+i*116;D.text(45,y-32,head,23,BLUE,True,anchor='start');slots(D,45,y,b,arr,arr.keys(),w=124 if b==8 else 220)
D.text(600,622,'5 % 4 = 1 → 5 % 8 = 5; 9 % 8 = 1. N остаётся 4.',25,TEAL,True,mono=True);D.save('41_rehash_steps');D.save('23_rehash_buckets')
D=Diagram('load_factor — среднее число элементов на корзину','α = N / B, где N — число элементов, B — число корзин.',555)
for i,(head,vals,n,b) in enumerate([('До rehash',{1:'1,5,9',2:2},4,4),('После rehash',{1:'1,9',2:2,5:5},4,8)]):
    y=183+i*175;D.text(45,y-32,head,25,BLUE,True,anchor='start');slots(D,45,y,b,vals,vals.keys(),w=124 if b==8 else 124)
    D.text(850,y+35 if i==0 else y-32,f'α = {n}/{b} = {n/b:g}',27,TEAL,True,mono=True)
D.text(600,485,'До роста заняты 2 из 4 корзин, но α = 1.',24,INK,True);D.text(600,525,'Это не доля занятых корзин. В цепочках α может быть > 1.',24,INK,True);D.save('58_load_factor')
D=Diagram('max_load_factor — порог нагрузки','Если вставка превысит допустимую нагрузку, таблица должна обеспечить больше корзин.',480)
for i,(head,n,b,vals) in enumerate([('Перед вставкой',4,4,{1:'1,5,9',2:'2'}),('После роста',5,8,{1:'1,9',2:'2',5:'5',6:'6'})]):
    y=173+i*142;D.text(45,y-29,head,24,BLUE,True,anchor='start');slots(D,45,y,b,vals,vals.keys(),w=124)
    D.text(900,y-29,f'N/B = {n}/{b}',25,TEAL,True,mono=True)
D.text(600,451,'Порог 1: 5/4 > 1 → нужны новые корзины. B=8 — пример, не гарантия STL.',23,INK,True);D.save('61_max_load_factor')
D=Diagram('Хеш-таблица: средний и худший случай','Поиск отсутствующего ключа. Считаем проверки равенства.',490)
for i,(head,vals,active,note) in enumerate([('Равномерное распределение',{j:str(j+10) for j in range(7)},[3],'Одна проверка в выбранной корзине'),('Все ключи в одной корзине',{3:'7 ключей'},[3],'Семь проверок → N в худшем случае')]):
    y=175+i*155;D.text(45,y-32,head,25,BLUE,True,anchor='start');slots(D,45,y,7,vals,active,w=145);D.text(600,y+97,note,25,TEAL if i==0 else RED,True)
D.text(600,465,'Средняя O(1): хороший хеш, ограниченная нагрузка, постоянная цена ключа.',22,INK,True);D.save('45_hash_cases')
D=Diagram('Рост таблицы: обычные и дорогие вставки','Учебная модель удвоения. Синие — старые элементы; зелёный — новый.',560)
for i,(cap,n,old) in enumerate([(1,1,0),(2,2,1),(4,3,2),(4,4,0)]):
    x=45+i*285;card(D,x,140,255,330,f'Вставка №{n}');
    for j in range(cap):
        xx=x+18+j*56;D.box(xx,220,50,50,str(j+1) if j<n else '—',MINT if j==n-1 else LIGHT,size=22)
    D.text(x+127,321,f'B = {cap}',25,INK,mono=True);D.text(x+127,385,f'Цена = {old} + 1',25,TEAL,True,mono=True)
D.text(600,525,'1 + 2 + 3 + 1 = 7 операций для четырёх вставок.',26,INK,True);D.save('42_growth_steps')

# map: horizontal rows, no dense text
D=Diagram('map: вставить или заменить?','Последовательные операции. Начальное состояние: cat → 2.',570)
for i,(op,before,after,note) in enumerate([('insert({"cat", 99})','cat → 2','cat → 2','Не заменяет'),('insert_or_assign("cat", 7)','cat → 2','cat → 7','Обновляет'),('try_emplace("fox", 1)','fox: нет','fox → 1','Создаёт'),('try_emplace("fox", 99)','fox → 1','fox → 1','Не заменяет')]):
    y=140+i*102;D.text(45,y+38,op,23,INK,anchor='start',mono=True);D.box(465,y,205,65,before,LIGHT,size=24);D.arrow(675,y+32,730,y+32);D.box(735,y,205,65,after,MINT,size=24);D.text(1050,y+38,note,21,TEAL,True)
D.save('52_map_methods')
