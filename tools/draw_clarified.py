"""Final seminar cards: exact SVG and PNG, sparse text and explicit examples."""
from pathlib import Path
source = Path(__file__).with_name('draw_diagrams.py')
exec(compile(source.read_text().split('\nd=Diagram(', 1)[0], str(source), 'exec'), globals())

def txt(d,x,y,s,size=26,color=INK,bold=False):
    d.text(x,y,s,size,color,bold)

def note(d,s,y):
    txt(d,600,y,s,25,TEAL,True)

def row(d,x,y,values,active=(),w=75):
    for i,v in enumerate(values):
        d.box(x+i*(w+12),y,w,62,str(v),MINT if i in active else LIGHT,size=26,mono=True)

def tree(d,cx,top,highlight=()):
    nodes={4:(cx,top),2:(cx-115,top+90),6:(cx+115,top+90),1:(cx-170,top+180),3:(cx-60,top+180),5:(cx+60,top+180),7:(cx+170,top+180)}
    for a,b in [(4,2),(4,6),(2,1),(2,3),(6,5),(6,7)]:d.line(*nodes[a],*nodes[b])
    for k,(x,y) in nodes.items():d.node(x,y,k,MINT if k in highlight else LIGHT)

# Three traversal cards, showing numbered visit order directly on nodes.
for name,title,rule,order,example in [
 ('20_tree_traversal','Инфиксный обход (in-order)','Левое поддерево → узел → правое поддерево',[1,2,3,4,5,6,7],'В BST получаем ключи по возрастанию.'),
 ('62_preorder','Префиксный обход (pre-order)','Узел → левое поддерево → правое поддерево',[4,2,1,3,6,5,7],'Например: записываем родителя раньше потомков.'),
 ('63_postorder','Постфиксный обход (post-order)','Левое поддерево → правое поддерево → узел',[1,3,2,5,7,6,4],'Например: удаляем потомков раньше родителя.')]:
    d=Diagram(title,rule,555);tree(d,310,175)
    coords={4:(310,175),2:(195,265),6:(425,265),1:(140,355),3:(250,355),5:(370,355),7:(480,355)}
    for n,k in enumerate(order,1):
        x,y=coords[k];d.parts.append(f'<circle cx="{x+34}" cy="{y-31}" r="17" fill="{TEAL}"/>');txt(d,x+34,y-24,n,19,'#fff',True)
    txt(d,870,160,'Номер посещения узла',25,TEAL,True)
    for i,k in enumerate(order):
        x=650+(i%4)*120;y=195+(i//4)*100
        d.box(x,y,92,60,str(k),MINT,size=30);txt(d,x+46,y+85,f'шаг {i+1}',20,MUTED)
    txt(d,600,475,'Результат: '+' → '.join(map(str,order)),30,INK,True);note(d,example,526);d.save(name)

# Why the fourth comparator property matters. Exact counterexample: a+1 < b.
d=Diagram('Почему эквивалентность должна быть транзитивной?','Плохое правило: comp(a, b) = (a + 1 < b), для чисел 1, 2, 3.',650)
for i,(a,b,res) in enumerate([(1,2,'эквивалентны'),(2,3,'эквивалентны'),(1,3,'1 раньше 3')]):
    x=45+i*380;d.box(x,145,350,88,f'{a} и {b}',LIGHT,size=32)
    txt(d,x+175,270,res,28,RED if i==2 else TEAL,True)
    txt(d,x+175,310,f'comp({a},{b}) = '+('true' if i==2 else 'false'),23,INK)
    txt(d,x+175,345,f'comp({b},{a}) = false',23,INK)
d.line(60,380,1140,380)
for x,s in [(230,'1'),(600,'2'),(970,'3')]: d.node(x,445,s,MINT)
d.line(263,445,567,445,TEAL);d.line(633,445,937,445,TEAL)
txt(d,415,430,'~',30,TEAL,True);txt(d,785,430,'~',30,TEAL,True)
d.line(230,493,970,493,RED);txt(d,600,528,'Но 1 и 3 — разные ключи!',29,RED,True)
note(d,'Нельзя разбить ключи на непротиворечивые группы.',590)
txt(d,600,627,'Первые три свойства выполняются; четвёртое — нет.',24,MUTED);d.save('64_equivalence_transitivity')

d=Diagram('set: что значит «одинаковый ключ»?','Задача: хранить участников рейтинга. Anna и Boris — разные люди.',610)
for x,head,rule,verdict in [(45,'Сравниваем только баллы','comp(Anna,Boris) = false','Boris не вставится'),(615,'Баллы, затем имя','comp(Anna,Boris) = true','Оба участника вставятся')]:
    d.box(x,140,540,65,head,LIGHT,size=27)
    d.box(x+35,230,210,67,'Anna: 95',MINT,size=26);d.box(x+295,230,210,67,'Boris: 95',MINT,size=26)
    txt(d,x+270,340,rule,23,INK,True)
    txt(d,x+270,375,'comp(Boris,Anna) = false',23,INK)
    d.arrow(x+270,394,x+270,435)
    d.box(x+35,440,470,75,verdict,PEACH if x==45 else MINT,size=27)
note(d,'set определяет дубликаты через Compare, не через operator==.',570);d.save('59_equivalent_keys')

# Container API vs implementation model.
d=Diagram('Дерево поиска и интерфейс C++','Типичная реализация map/set — сбалансированное BST.',610)
tree(d,270,190)
for i,(api,action) in enumerate([('s.find(5)','Спуск 4 → 6 → 5'),('s.insert(8)','Поиск места +\nбалансировка'),('s.erase(2)','Удаление узла +\nбалансировка'),('for (auto k : s)','Инфиксный\nпорядок ключей')]):
    y=135+i*106;d.box(560,y,275,78,api,LIGHT,size=22,mono=True);d.arrow(835,y+39,870,y+39);d.box(875,y,280,78,action,MINT,size=19)
txt(d,270,435,'set: ключи',27,BLUE,True);txt(d,270,475,'map: пары ключ → значение',25,BLUE,True)
note(d,'STL скрывает узлы, повороты и связи. Вы вызываете методы.',575);d.save('65_tree_stl')

d=Diagram('Что означает auto [it, inserted]?','C++17: structured binding — структурированное связывание.',570)
d.box(65,133,1070,70,'auto [it, inserted] = names.insert("Anna");',LIGHT,size=29,mono=True)
d.arrow(600,208,600,250)
d.box(170,255,860,67,'std::pair<std::set<std::string>::iterator, bool>',LIGHT,size=24,mono=True)
d.arrow(400,325,295,380);d.arrow(800,325,905,380)
d.box(75,385,440,90,'it  ←  first\nитератор на Anna',MINT,size=26,mono=True)
d.box(685,385,440,90,'inserted  ←  second\nfalse: Anna уже есть',MINT,size=26,mono=True)
note(d,'auto выводит тип пары; [ ] дают имена двум её компонентам.',535);d.save('66_structured_binding')

# Hash sequence: definition, why buckets, then concrete lookup and properties.
d=Diagram('Хеш-функция: ключ → целое число','Задача: найти нужную группу ключей без перебора всего контейнера.',515)
for i,(k,h) in enumerate([('A',14),('B',37),('C',22),('D',37)]):
    y=145+i*78;d.box(100,y,170,57,k,LIGHT,size=30);d.arrow(275,y+28,425,y+28);d.box(435,y,310,57,'Hash('+k+')',LIGHT,size=26,mono=True);d.arrow(750,y+28,910,y+28);d.box(920,y,175,57,str(h),MINT,size=29,mono=True)
note(d,'Hash: Key → std::size_t. Разные ключи могут иметь один хеш.',480);d.save('67_hash_definition')

d=Diagram('Зачем нужны корзины (buckets)?','Хеш может быть огромным, а число корзин ограничено: здесь B = 5.',570)
for i,(k,h,b) in enumerate([('A',14,4),('B',37,2),('C',22,2),('D',37,2)]):
    y=137+i*75;d.box(60,y,135,52,k,LIGHT,size=27);d.box(235,y,140,52,str(h),LIGHT,size=25);d.arrow(195,y+26,231,y+26);d.box(420,y,235,52,f'{h} % 5 = {b}',MINT,size=24,mono=True);d.arrow(375,y+26,416,y+26)
for i in range(5):
    y=142+i*66;d.box(755,y,70,53,str(i),LIGHT,size=24);d.box(835,y,300,53,{2:'B   C   D',4:'A'}.get(i,'пусто'),MINT if i in [2,4] else LIGHT,size=25)
for y,b in [(163,4),(238,2),(313,2),(388,2)]:d.arrow(658,y,750,168+b*66)
txt(d,600,490,'Корзина — группа элементов с одним индексом.',29,INK,True)
note(d,'Хранятся сами ключи (в map — ещё и значения).',540);d.save('68_bucket_definition')

d=Diagram('Поиск ключа 17 в хеш-таблице','Учебная таблица: 7 корзин, Hash(k) = k, индекс = Hash(k) % 7.',665)
for x,head,val in [(45,'1. Искомый ключ','17'),(335,'2. Хеш-функция','Hash(17) = 17'),(625,'3. Индекс корзины','17 % 7 = 3')]:
    txt(d,x+130,156,head,23,BLUE,True);d.box(x,175,260,70,val,LIGHT,size=26,mono=True)
for x in [305,595]:d.arrow(x,210,x+28,210)
d.parts.append(f'<path d="M755 245 L755 258 L1155 258 L1155 315 L592 315" fill="none" stroke="{MUTED}" stroke-width="3" marker-end="url(#a)"/>')
txt(d,600,290,'Корзины (каждый прямоугольник — группа ключей)',24,INK,True)
for i in range(7):
    x=45+i*159;txt(d,x+70,330,i,23,MUTED);d.box(x,345,140,73,{3:'10,17,24',5:'5'}.get(i,'—'),MINT if i==3 else LIGHT,size=23,mono=True)
d.arrow(592,420,592,460)
txt(d,600,485,'4. KeyEqual — сравниваем ключи только в выбранной группе',25,BLUE,True)
d.box(150,515,400,70,'17 == 10 → false',LIGHT,size=26,mono=True);d.box(650,515,400,70,'17 == 17 → true',MINT,size=26,mono=True);d.arrow(550,550,645,550)
note(d,'Ключ найден. Остальные корзины не просматриваем.',635);d.save('04_hash_lookup')

d=Diagram('Какой хеш подходит для таблицы?','Три требования: корректность, распределение и цена вычисления.',555)
for x,title,line1,line2 in [(45,'1. Согласованность','KeyEqual(a,b) = true','⇒ Hash(a) == Hash(b)'),(425,'2. Распределение','Мало длинных цепочек','на типичных ключах'),(805,'3. Скорость','Недорогой расчёт','при каждом поиске')]:
    d.box(x,140,350,75,title,LIGHT,size=25);txt(d,x+175,260,line1,23,INK,True);txt(d,x+175,295,line2,23,INK)
for i in range(4):d.box(460+i*78,340,65,60,str(i+1),MINT,size=25)
d.box(100,340,240,60,'Hash(A) = Hash(A)',MINT,size=22);d.box(845,340,270,60,'Hash(key) → число',MINT,size=22)
note(d,'Коллизии допустимы. Равные ключи с разными хешами — нет.',505);d.save('69_hash_properties')

d=Diagram('Хеш-таблица и интерфейс C++','Например, unordered_set<int> с узловым хранением.',560)
for i in range(5):
    y=145+i*65;d.box(65,y,75,52,str(i),LIGHT,size=24);d.box(155,y,290,52,{1:'1, 6, 11',3:'3',4:'9'}.get(i,'—'),MINT if i==1 else LIGHT,size=25)
for i,(api,action) in enumerate([('s.find(6)','Хеш → корзина → равенство'),('s.insert(16)','Проверка ключа → вставка'),('s.erase(6)','Поиск → удаление ключа'),('s.reserve(100)','Подготовка корзин')]):
    y=135+i*95;d.box(490,y,285,67,api,LIGHT,size=23,mono=True);d.arrow(777,y+33,805,y+33);d.box(810,y,345,67,action,MINT,size=21)
note(d,'unordered_map работает аналогично, но хранит пары ключ–значение.',525);d.save('70_hash_stl')

# Amortization: show capacity, cost, why, formula.
d=Diagram('Рост таблицы: как меняется B','B — число корзин; N — число ключей. Модель: при N = B удваиваем B.',625)
for i,(n,b,vals) in enumerate([(1,1,[1]),(2,2,[1,2]),(3,4,[1,2,3,'—']),(4,4,[1,2,3,4]),(5,8,[1,2,3,4,5,'—','—','—'])]):
    y=135+i*87;txt(d,135,y+35,f'N = {n}',24,INK,True);txt(d,290,y+35,f'B = {b}',25,TEAL,True)
    for j,k in enumerate(vals):d.box(400+j*86,y,73,55,str(k),MINT if k==n else LIGHT,size=25)
    if n in [2,3,5]:txt(d,1115,y+35,'×2',27,RED,True)
note(d,'Схема показывает ёмкость, не точное распределение ключей.',600);d.save('42_growth_steps')

d=Diagram('Амортизация: стоимость каждой вставки','Один шаг за вставку + один за каждый старый ключ при росте.',665)
base=460;scale=31;cost=[1,2,3,1,5,1,1,1,9,1,1,1,1,1,1,1]
for k in [0,3,6,9]:
    y=base-k*scale;d.line(95,y,1155,y);txt(d,70,y+7,k,20,MUTED)
txt(d,250,140,'Вертикаль: условные шаги',23,BLUE,True)
for i,c in enumerate(cost):
    x=115+i*64;d.rect(x,base-scale,44,scale,MINT,TEAL,2)
    if c>1:d.rect(x,base-c*scale,44,(c-1)*scale,PEACH,RED,2)
    txt(d,x+22,base+30,i+1,20,MUTED);txt(d,x+22,base-c*scale-8,c,20,INK,True)
txt(d,600,530,'Горизонталь: номер вставки (от 1 до 16)',25,BLUE,True)
d.rect(120,554,25,25,MINT,TEAL,3);txt(d,288,575,'Новый ключ: 1 шаг',22,INK);d.rect(640,554,25,25,PEACH,RED,3);txt(d,880,575,'Перераспределение старых ключей',22,INK);note(d,'16 вставок + 15 переносов = 31 условный шаг.',630);d.save('06_amortized')

d=Diagram('Зачем нужна амортизированная оценка?','Хотим оценить работу за длинную серию, а не самый дорогой шаг.',530)
d.box(50,145,530,82,'Одна вставка с ростом',PEACH,size=28);d.box(620,145,530,82,'Серия из 16 вставок',MINT,size=28)
txt(d,315,290,'9 шагов (вставка №9)',31,RED,True);txt(d,885,290,'31 шаг на все 16',31,TEAL,True)
txt(d,315,340,'Может расти с N',27,INK);txt(d,885,340,'31 / 16 ≈ 1,94 шага',27,INK)
d.arrow(315,365,315,405);d.arrow(885,365,885,405)
d.box(50,410,530,75,'Худшая отдельная вставка: O(N)',LIGHT,size=24);d.box(620,410,530,75,'В пересчёте на серию: O(1)',MINT,size=25);d.save('71_why_amortized')

d=Diagram('Амортизированная оценка O(1)','Доказываем верхнюю границу суммарной работы для любой длины серии.',650)
for x,s,n in [(45,'M','число вставок'),(425,'cᵢ','цена вставки № i'),(805,'S(M)','суммарная цена')]:
    d.box(x,135,350,88,s,LIGHT,size=36);txt(d,x+175,260,n,23,INK)
txt(d,600,325,'S(M) = c₁ + c₂ + … + cₘ',34,INK,True)
d.box(100,365,1000,78,'S(M) ≤ C · M    ⇒    S(M) / M ≤ C',MINT,size=32)
txt(d,600,478,'C — постоянная, не зависящая от M.',26,INK)
txt(d,600,525,'Для удвоения: переносов < 2M, вставок M ⇒ S(M) < 3M.',26,TEAL,True)
note(d,'Можно взять C = 3. Поэтому амортизированная цена O(1).',610);d.save('55_amortized_math')

# Big O split: readable definition and numerical/graph example.
d=Diagram('Big O — верхняя граница роста','T(N) — число шагов; f(N) — функция, с которой сравниваем рост.',545)
d.box(85,145,1030,100,'T(N) ∈ O(f(N))',LIGHT,size=46)
txt(d,600,295,'Если существуют c > 0 и N₀ такие, что',32,INK)
d.box(100,330,1000,90,'T(N) ≤ c · f(N)   для всех N ≥ N₀',MINT,size=36)
note(d,'Граница должна работать для всех достаточно больших N.',505);d.save('43_big_o_definition')

d=Diagram('Пример: почему 3N + 10 ∈ O(N)?','Выбираем f(N) = N, c = 4, N₀ = 10.',620)
# chart with axes and points, exact linear scale
x0,y0=100,490;sx=27;sy=3.6
for k in [0,20,40,60,80]:
    y=y0-k*sy;d.line(x0,y,680,y);txt(d,70,y+7,k,19,MUTED)
for k in [0,5,10,15,20]:txt(d,x0+k*sx,y0+30,k,19,MUTED)
d.line(x0,185,x0,y0);d.line(x0,y0,680,y0)
d.parts.append(f'<rect x="{x0+10*sx}" y="185" width="270" height="305" fill="{MINT}" opacity=".55"/>')
d.line(x0,y0-10*sy,x0+20*sx,y0-70*sy,BLUE);d.line(x0,y0,x0+20*sx,y0-80*sy,TEAL)
txt(d,500,177,'4N',24,TEAL,True);txt(d,625,260,'3N+10',24,BLUE,True)
txt(d,120,170,'Шаги',22,INK);txt(d,700,520,'N',22,INK)
d.line(x0+10*sx,185,x0+10*sx,y0,RED);txt(d,370,555,'N₀ = 10',24,RED,True)
for i,(n,t,f) in enumerate([(5,25,20),(10,40,40),(20,70,80)]):
    y=190+i*90;d.box(750,y,385,65,f'N={n}:  {t} '+('>' if t>f else '≤')+f' {f}',PEACH if t>f else MINT,size=27)
txt(d,945,490,'Начиная с 10:',25,INK,True);txt(d,945,530,'3N + 10 ≤ 4N',29,TEAL,True)
note(d,'Не нужно, чтобы неравенство выполнялось при N < N₀.',590);d.save('72_big_o_example')

# Average and worst cost from 4 concrete requests.
d=Diagram('Худший случай: самый дорогой вход','Линейный поиск в массиве [10, 20, 30, 40]. Только успешные запросы.',590)
for i,k in enumerate([10,20,30,40]):
    y=138+i*80;txt(d,140,y+38,f'Ищем {k}',25,INK,True);row(d,250,y,[10,20,30,40],range(i+1),w=100);txt(d,880,y+38,f'{i+1} сравн.',29,RED if i==3 else INK,True)
txt(d,600,500,'W(N) = max стоимости среди входов размера N',27,INK,True);note(d,'W(4) = 4. Для N ключей W(N) = N.',555);d.save('44_complexity_cases')

d=Diagram('Средний случай: вероятность запросов','Тот же массив. Каждый из четырёх успешных запросов равновероятен.',590)
for i,k in enumerate([10,20,30,40]):
    x=45+i*285;d.box(x,145,255,65,f'Ищем {k}',LIGHT,size=26);txt(d,x+127,258,f'{i+1} сравн.',30,INK,True);txt(d,x+127,300,'p = 1/4',26,MUTED)
d.box(90,350,1020,82,'A(4) = (1 + 2 + 3 + 4) / 4 = 2,5',MINT,size=34)
txt(d,600,485,'A(N) = сумма (вероятность входа × его стоимость)',26,INK,True);note(d,'Если чаще ищем первый ключ, средняя цена изменится.',555);d.save('73_average_case')

d=Diagram('Выбор контейнера: время операций','N — число ключей. Стоимость хеша и сравнения считаем постоянной.',455)
for x,head,rows in [(45,'map / set',['Поиск: O(log N)','Вставка: O(log N)','Удаление по ключу: O(log N)']),(615,'unordered_map / unordered_set',['Поиск, вставка, удаление:','в среднем O(1)','в худшем случае O(N)'])]:
    d.box(x,130,540,70,head,LIGHT,size=26)
    for i,s in enumerate(rows):txt(d,x+270,250+i*48,s,26,INK)
note(d,'Полный обход всех N элементов: O(N).',420);d.save('46_container_summary')
