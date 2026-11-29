"""Deterministic, exact-text teaching cards. Run from any directory.
Requires CairoSVG for PNG. No external assets or generated code transcription.
"""
from pathlib import Path
import json, re
# Reuse drawing primitives without regenerating existing benchmark plots.
source=Path(__file__).with_name('draw_diagrams.py')
exec(compile(source.read_text().split("\nd=Diagram(",1)[0],str(source),'exec'),globals())
# The helper uses the directory of this script, which is also tools/.

def lines(d,x,y,seq,size=25,step=36,color=INK,mono=False):
    for i,t in enumerate(seq): d.text(x,y+i*step,t,size,color,anchor='start',mono=mono)

def panels(name,title,subtitle,items,foot='',h=490):
    d=Diagram(title,subtitle,h)
    n=len(items); w=(1110-(n-1)*20)/n
    for i,(head,body) in enumerate(items):
        x=45+i*(w+20)
        d.rect(x,132,w,h-205,LIGHT if i%2==0 else MINT)
        d.text(x+18,173,head,25,BLUE,True,anchor='start')
        lines(d,x+18,215,body,23,36)
    if foot: d.text(600,h-28,foot,23,TEAL,True)
    d.save(name)

def rows(name,title,subtitle,items,foot='',h=None):
    h=h or (152+len(items)*105+60);d=Diagram(title,subtitle,h)
    for i,(label,body) in enumerate(items):
        y=125+i*105
        d.rect(45,y,1110,92,LIGHT if i%2==0 else MINT)
        d.text(65,y+31,label,25,BLUE,True,anchor='start')
        lines(d,65,y+62,body,22,28)
    if foot:d.text(600,h-22,foot,22,TEAL,True)
    d.save(name)

def tree_steps(name,title,subtitle,steps,foot):
    # independent small trees in consecutive panels, with active nodes in green.
    d=Diagram(title,subtitle,470); n=len(steps); w=(1110-(n-1)*20)/n
    for i,(head,nodes,edges,active,notes) in enumerate(steps):
        x=45+i*(w+20);d.rect(x,130,w,280,'#f7fafd')
        d.text(x+w/2,159,head,22,BLUE,True)
        # positions are fractions of panel width and vertical row number.
        coords={k:(x+fx*w,198+fy*57) for k,(fx,fy) in nodes.items()}
        for a,b in edges:d.line(*coords[a],*coords[b])
        for k,(xx,yy) in coords.items():
            d.parts.append(f'<circle cx="{xx}" cy="{yy}" r="20" fill="{MINT if k in active else LIGHT}" stroke="{TEAL if k in active else BLUE}" stroke-width="2.5"/>')
            d.text(xx,yy+7,k,20,INK,True)
        for j,t in enumerate(notes):d.text(x+w/2,365+j*25,t,19,INK)
    d.text(600,447,foot,22,TEAL,True);d.save(name)

# Defaults: separate concepts so that the audience can read one at a time.
d=Diagram('Что компилятор подставляет сам','Полные шаблонные аргументы C++17. Выделенное — значения по умолчанию.',510)
for i,(a,b) in enumerate([
('set<K>','set<K, less<K>, allocator<K>>'),
('map<K, V>','map<K, V, less<K>, allocator<pair<const K, V>>>'),
('unordered_set<K>','unordered_set<K, hash<K>, equal_to<K>, allocator<K>>'),
('unordered_map<K, V>','unordered_map<K, V, hash<K>, equal_to<K>,\n              allocator<pair<const K, V>>>')]):
 y=128+i*89;d.rect(45,y,1110,80,LIGHT if i%2==0 else MINT);d.text(65,y+28,a,21,INK,True,anchor='start',mono=True);lines(d,375,y+28,b.splitlines(),19,28,TEAL,True)
d.text(600,501,'K — тип ключа, V — тип значения. Префикс std:: опущен для компактности.',20,MUTED);d.save('26_defaults')
rows('27_default_compare','std::less<Key> — правило порядка','Компаратор — объект-функтор, тип которого передаётся контейнеру.',[
('1. Запись без второго аргумента',['std::set<int>  ≡  std::set<int, std::less<int>>']),
('2. Для int выполняется a < b',['std::less<int>{}(10, 20) → true;  (20, 10) → false']),
('3. Контейнер строит порядок по этому правилу',['Вставка 30, 10, 20 → обход 10, 20, 30.']),
('4. Изменяем правило',['std::greater<int>: a > b → обход 30, 20, 10.'])], 'Эквивалентность: !comp(a,b) && !comp(b,a).')
rows('28_default_hash','std::hash<Key> — стандартный хешер','Хешер — функтор, результат типа std::size_t.',[
('1. Контейнер получает тип хешера',['std::unordered_set<std::string> использует std::hash<std::string>.']),
('2. Вычисляем хеш ключа',['auto h = std::hash<std::string>{}("Anna");']),
('3. Таблица выбирает корзину',['Индекс = mapping(h, B); например, h % B (учебная модель).']),
('4. Проверяем ключи найденной корзины',['Хеш не является уникальным ID; равные хеши не означают равные ключи.'])], 'Конкретные значения хеша и формула корзины зависят от реализации.')
rows('29_default_equal','std::equal_to<Key> — стандартное равенство','После выбора корзины требуется отличить ключи друг от друга.',[
('1. Предикат для обычных строк',['std::equal_to<std::string>{}("Anna", "Anna") → true']),
('2. Другая строка',['std::equal_to<std::string>{}("Anna", "anna") → false']),
('3. Повторный ключ не добавляется',['insert("Anna") при существующем Anna: inserted == false.']),
('4. Контракт двух функторов',['equal(a,b) == true  ⇒  hash(a) == hash(b). Обратное неверно.'])], 'При изменении правила равенства нужно согласовать хешер.')
rows('30_default_allocator','std::allocator — откуда берётся память','Контейнер управляет элементами; аллокатор предоставляет сырую память.',[
('1. Тип выделяемого элемента',['set<int>: allocator<int>; map<int,int>: allocator<pair<const int,int>>.']),
('2. Вставка',['Контейнер запрашивает память под внутреннее представление и создаёт элемент.']),
('3. Удаление',['Контейнер уничтожает элемент; управляет освобождением памяти.'])], 'Узлы и корзины могут требовать других типов выделений (rebind).')
panels('31_life_choice','Как выбрать контейнер?','Два вопроса: нужен ли value? Нужен ли порядок ключей?',[
('Только ключ',['set: гости','по алфавиту','unordered_set:','ID пропусков','без порядка']),('Ключ → значение',['map: имя → телефон','по алфавиту','unordered_map:','штрихкод → цена','без порядка'])], 'Если нужен диапазон ключей — выбираем упорядоченный контейнер.')
base={4:(.5,0),2:(.24,1),6:(.76,1),5:(.60,2)}; ed=[(4,2),(4,6),(6,5)]
tree_steps('32_tree_search_steps','BST: поиск ключа 5','На каждом шаге отбрасываем поддерево, в котором ключа быть не может.',[
('1. Корень',base,ed,[4],['5 > 4','идём вправо']),('2. Узел 6',base,ed,[6],['5 < 6','идём влево']),('3. Узел 5',base,ed,[5],['5 == 5','нашли ключ'])], 'Если нужного ребёнка нет — поиск завершён без результата.')
small={k:v for k,v in base.items() if k!=5};se=ed[:-1]
tree_steps('33_tree_insert_steps','BST: вставка ключа 5','Сначала ищем позицию, затем создаём новый лист.',[
('1. Сравнение',small,se,[4],['5 > 4','вправо']),('2. Свободное место',small,se,[6],['5 < 6','левый ребёнок отсутствует']),('3. Вставка',base,ed,[5],['создаём узел 5','связываем с 6'])], 'Для уникальных ключей повторная вставка существующего ключа не нужна.')
tree_steps('34_erase_leaf_steps','BST: удаляем лист 2','Найдём узел, проверим число детей, изменим связь родителя.',[
('1. Найти',base,ed,[2],['2 < 4','нашли слева']),('2. Проверить',base,ed,[2],['у 2 нет детей','лист']),('3. Удалить',{k:v for k,v in base.items() if k!=2},[(4,6),(6,5)],[4],['левый ребёнок 4 пуст','узел 2 уничтожен'])], 'Остальные поддеревья не меняются.')
tree_steps('35_erase_one_steps','BST: удаляем узел 6','Единственный ребёнок занимает место удаляемого узла.',[
('1. Найти',base,ed,[6],['6 > 4','нашли справа']),('2. Определить ребёнка',base,ed,[5,6],['у 6 один ребёнок','это 5']),('3. Переподключить',{4:(.5,0),2:(.24,1),5:(.76,1)},[(4,2),(4,5)],[5],['4 → 5 вместо 4 → 6','узел 6 уничтожен'])], 'Все ключи левого и правого поддеревьев остаются в правильном порядке.')
tree_steps('36_erase_two_steps','BST: удаляем узел 4','В логической модели заменяем его преемником — минимумом справа.',[
('1. Найти 4',base,ed,[4],['два ребёнка','нужен преемник']),('2. Найти минимум',base,ed,[6,5],['вправо к 6','затем влево к 5']),('3. Заменить',{5:(.5,0),2:(.24,1),6:(.76,1)},[(5,2),(5,6)],[5],['5 занимает место 4','старая позиция 5 пуста'])], 'Это модель BST, не буквальное присваивание const-ключа в std::map.')
chain={1:(.25,0),2:(.5,1),3:(.75,2)}
tree_steps('37_rotation_steps','Балансировка: левый поворот','Поворот вокруг 1 поднимает правого ребёнка 2.',[
('1. Перекос',chain,[(1,2),(2,3)],[1],['высота 2','выбираем ось 1']),('2. Определить новый корень',chain,[(1,2),(2,3)],[2],['2 поднимется','1 станет левым']),('3. Новые связи',{2:(.5,0),1:(.24,1),3:(.76,1)},[(2,1),(2,3)],[2],['2 → 1 и 2 → 3','высота 1'])], 'Порядок 1 < 2 < 3 сохраняется. Это один локальный поворот.')
tree_steps('38_degenerate_steps','Обычное BST может выродиться','Вставляем возрастающие ключи, не выполняя балансировку.',[
('1. Вставили 1',{1:(.25,0)},[],[1],['высота 0']),('2. Вставили 2',{1:(.25,0),2:(.5,1)},[(1,2)],[2],['высота 1']),('3. Вставили 3',chain,[(1,2),(2,3)],[3],['высота 2'])], 'После N таких вставок высота N−1, поиск последнего ключа требует N посещений.')
rows('39_chaining_steps','Separate chaining: вставка и поиск','Учебная формула: key % 7. Все три ключа попадают в корзину 3.',[
('1. insert(10)',['Корзина 3: [10] — пока пустая группа, добавляем 10.']),
('2. insert(17)',['Корзина 3: [10 → 17] — 10 != 17, добавляем новый ключ.']),
('3. insert(24)',['Корзина 3: [10 → 17 → 24] — проверили 10 и 17.']),
('4. find(17)',['Корзина 3: сравнение с 10 → нет; с 17 → да.'])], 'Коллизия не означает равенство ключей.')
d=Diagram('Open addressing: линейное пробирование','Индекс первого слота = key % 7; занятый слот проверяем и идём дальше.',575)
for i,(label,arr,focus) in enumerate([('1. insert(10)',{3:10},[3]),('2. insert(17)',{3:10,4:17},[3,4]),('3. insert(24)',{3:10,4:17,5:24},[3,4,5]),('4. find(31)',{3:10,4:17,5:24},[3,4,5,6])]):
 y=148+i*99;d.text(45,y+38,label,23,BLUE,True,anchor='start')
 for j in range(7):
  x=310+j*115;d.text(x+48,y+15,j,18,MUTED);d.box(x,y+22,96,52,str(arr.get(j,'—')),MINT if j in focus else LIGHT,size=24)
 if i==3:d.text(1115,y+91,'стоп',19,RED,True)
d.text(600,557,'Пустой слот завершает поиск (в этой модели нет удаления).',22,TEAL,True);d.save('40_probing_steps')
d=Diagram('Rehash: шаги перераспределения','Учебная формула: h(k)=k; bucket = h(k) % B. Увеличиваем B с 4 до 8.',610)
for i,(label,B,arr) in enumerate([('1. До роста',4,{1:'1, 5, 9',2:'2'}),('2. Новые корзины',8,{}),('3. Перенесли 1 и 2',8,{1:'1',2:'2'}),('4. Перенесли 5 и 9',8,{1:'1, 9',2:'2',5:'5'})]):
 y=130+i*108;d.text(45,y+20,label,23,BLUE,True,anchor='start')
 for j in range(B):
  x=45+j*139;d.text(x+64,y+47,j,18,MUTED);d.box(x,y+52,128,45,arr.get(j,'—'),MINT if j in arr else LIGHT,size=21)
d.text(600,588,'5 % 4 = 1, но 5 % 8 = 5. Ключ 9 остаётся в корзине 1.',22,TEAL,True);d.save('41_rehash_steps')
rows('42_growth_steps','Почему рост не делает каждую вставку дорогой?','Учебная модель удвоения: вставка стоит 1, перенос старого ключа тоже 1.',[
('1. Вставка №1, B=1',['Стоимость 1; суммарно 1.']),('2. Вставка №2, B=2',['Перенос 1 + вставка 1 = 2; суммарно 3.']),('3. Вставка №3, B=4',['Перенос 2 + вставка 1 = 3; суммарно 6.']),('4. Вставка №4, B=4',['Рост не нужен: 1; суммарно 7.'])], 'Для 16 вставок: 16 + 1 + 2 + 4 + 8 = 31; для любого N в модели < 3N.')
d=Diagram('Big O — верхняя граница роста','T(N) ∈ O(f(N)) ⇔ ∃ c > 0, N₀: ∀ N ≥ N₀, T(N) ≤ c·f(N).',540)
# graph axes scaled to N=20, y=80; intersection at 10.
x0,y0=95,440;sx,sy=26,3.8
for n in [0,5,10,15,20]:d.line(x0+n*sx,y0,x0+n*sx,y0+7);d.text(x0+n*sx,y0+30,n,18,MUTED)
for y in [20,40,60,80]:d.line(x0,y0-y*sy,x0+520,y0-y*sy,'#e1e9ef');d.text(x0-13,y0-y*sy+5,y,18,MUTED,anchor='end')
d.line(x0,y0,x0+535,y0);d.line(x0,y0,x0,y0-320);d.line(x0+10*sx,y0,x0+10*sx,y0-80*sy,LINE)
d.line(x0,y0-10*sy,x0+20*sx,y0-70*sy,BLUE);d.line(x0,y0,x0+20*sx,y0-80*sy,TEAL)
d.text(x0+520,y0-80*sy-8,'4N',22,TEAL,True,anchor='end');d.text(x0+520,y0-70*sy+24,'3N+10',22,BLUE,True,anchor='end')
d.rect(665,152,480,275,LIGHT);lines(d,690,193,['Пример: T(N) = 3N + 10','Выбираем f(N) = N','c = 4, N₀ = 10','При N ≥ 10: 3N+10 ≤ 4N','Значит T(N) ∈ O(N).'],25,47)
d.text(620,470,'N',20,MUTED,True);d.text(78,128,'T(N)',20,MUTED,True)
d.text(600,510,'O — не равенство и не время в секундах. Константы допускаются.',22,TEAL,True);d.save('43_big_o_definition')
rows('44_complexity_cases','Средняя и худшая сложность','Xₙ — входы размера N. C(x) — стоимость; p(x) — вероятность входа.',[
('Четыре равновероятных успешных запроса',['Массив [10,20,30,40]: 10 → 1; 20 → 2; 30 → 3; 40 → 4 сравнения.']),
('Худший случай: W(N) = max C(x), x ∈ Xₙ',['При N=4: max(1,2,3,4) = 4. В общем W(N)=N.']),
('Средний случай: A(N) = Σ p(x)·C(x), x ∈ Xₙ',['При p=1/4: (1+2+3+4)/4 = 2,5. В общем (N+1)/2.']),
('Если изменить распределение запросов',['Всегда ищем первый ключ: A(N)=1; худшая оценка по всем входам всё ещё N.'])], 'Равновероятные запросы: W(N) ∈ Θ(N), A(N) ∈ Θ(N).')
panels('45_hash_cases','Хеш-таблица: средний и худший случай','Поиск отсутствующего ключа. Считаем проверки равенства в выбранной корзине.',[
('Хорошее распределение',['7 корзин, 7 ключей','[10] [20] [30] ...','в каждой по одному','около 1 проверки','ожидаем O(1)']),('Все ключи в одной',['[10,20,30,40,',' 50,60,70]','проверяем все 7','для N ключей — N','худший O(N)'])], 'Средняя O(1) предполагает хорошее распределение и ограниченную нагрузку.')
rows('46_container_summary','Выбор контейнера и сложность','N — число ключей; B — число корзин; ключ фиксированного размера.',[
('map / set: порядок и диапазоны',['find, insert, erase(key): O(log N); обход O(N).']),
('unordered_map / unordered_set: точный поиск',['find, insert, erase(key): в среднем O(1), худший O(N).']),
('Измерения',['Счётчики операций показывают рост; наносекунды зависят также от кэша и аллокатора.'])], 'Хорошая асимптотика не означает победу на каждом размере входа.')
rows('47_variant_steps','variant: меняем активную альтернативу','Тип объекта остаётся variant<int, string>, меняется хранимое значение.',[
('1. value = 42',['Активен int. get<int>(value) возвращает 42.']),('2. value = string{"hello"}',['Активна строка. Прежний int больше не активен.']),('3. get_if<string>(&value)',['Получаем указатель на активную строку; get_if<int> вернёт nullptr.']),('4. visit(visitor, value)',['Вызывает перегрузку visitor для активной строки.'])], 'get<int> при активной строке бросает bad_variant_access.')
rows('48_path_parts','filesystem::path — части пути','Путь src/main.cpp — описание расположения, а не открытый файл.',[
('filename()',['src/ [main.cpp] → main.cpp']),('stem()',['src/ [main] .cpp → main']),('extension()',['src/main [.cpp] → .cpp']),('Особые случаи',['archive.tar.gz → .gz; .gitignore → пусто; file. → точка.'])], 'Расширение не доказывает формат файла; сравнение чувствительно к регистру.')
rows('49_fs_steps','Рекурсивный обход и фильтрация','Один возможный порядок посещения; STL не гарантирует порядок обхода.',[
('1. docs — директория',['Не печатаем её как файл; рекурсивный итератор спускается внутрь.']),('2. docs/notes.txt — обычный файл',['extension() == ".txt" → печатаем.']),('3. src/main.cpp — обычный файл',['extension() == ".cpp" → пропускаем.']),('4. notes.txt — обычный файл',['extension() == ".txt" → печатаем второй путь.'])], 'Символические ссылки и не-обычные файлы в этой программе пропускаются.')
rows('50_catalog_steps','Файловый каталог: два одинаковых имени','Упрощённый фрагмент индекса, без других записей дерева.',[
('1. Обработали docs/notes.txt, 6 B',['entries[0] = File; stats[.txt] = {1, 6}; by_name[notes.txt] = [0].']),('2. Обработали notes.txt, 11 B',['entries[1] = File; stats[.txt] = {2, 17}; by_name[notes.txt] = [0, 1].']),('3. Фиксируем повтор',['repeated_names = {notes.txt}; extensions = {.txt}.']),('4. find("notes.txt")',['Получаем [0, 1]; visit печатает обе записи с разными путями.'])], 'Индекс — позиция в vector, сохраняет смысл при добавлении в конец.')
rows('51_final_summary','От структуры данных к прикладной программе','Файловый каталог объединяет инструменты обоих занятий.',[
('filesystem',['Обходит директории, получает пути, расширения и размеры.']),('variant + vector',['Хранит записи о файлах и каталогах в едином списке.']),('map + set',['Упорядоченная статистика и уникальные расширения.']),('unordered_map + unordered_set',['Быстрый индекс по имени и множество повторяющихся имён.'])], 'Сначала требования задачи, затем структура данных и конкретный контейнер.')

# Each code excerpt is rendered as an exact, editable SVG plus PNG.
for a in json.loads(Path(__file__).with_name('code_cards.json').read_text()):
    code=a['code'].splitlines(); fs=min(26, int(1100/(max(map(len,code))*0.61)))
    step=max(28,int(fs*1.38)); h=155+len(code)*step+42
    d=Diagram(a['title'],a['subtitle'],h)
    d.rect(42,118,1116,h-145,'#f5f8fc')
    for i,line in enumerate(code):
        # Exact source, with readable comment color; don't alter whitespace.
        col=TEAL if line.lstrip().startswith('//') else INK
        indent = len(line) - len(line.lstrip(' '))
        d.text(65+indent*fs*0.602,151+i*step,line.lstrip(' '),fs,col,anchor='start',mono=True)
    d.save(a['name'])

rows('52_map_methods','map: что происходит с существующим ключом?','Начальное состояние: counts = {cat → 2}. Выполняем действия последовательно.',[
('1. insert({"cat", 99})',['cat → 2. Вставка не заменяет существующую пару.']),
('2. insert_or_assign("cat", 7)',['cat → 7. Обновляем значение существующего ключа.']),
('3. try_emplace("fox", 1), затем try_emplace("fox", 99)',['cat → 7, fox → 1. Второй вызов не заменяет значение.']),
('4. find("dog"), at("dog"), counts["dog"]',['find: end(); at: исключение; []: создаётся dog → 0.'])], 'find — проверка без вставки; [] — доступ с возможной вставкой.')
rows('53_string_hash','Хеширование строки: зачем смешивать символы?','Учебная модель: ASCII a=97, b=98; это не реализация std::hash.',[
('Плохая идея: сумма кодов',['ab: 97+98=195; ba: 98+97=195. Порядок символов потерян.']),
('Шаг 1: начальное h=0, читаем первый символ',['ab: h = 0·31+97 = 97; ba: h = 0·31+98 = 98.']),
('Шаг 2: читаем следующий символ',['ab: h=97·31+98=3105; ba: h=98·31+97=3135.']),
('Что важно для хеш-таблицы',['Стабильность для равных ключей, хорошее распределение, недорогой расчёт.'])], 'Коллизии всё равно возможны; качество зависит от входов и выбора корзин.')
rows('54_iterators_steps','Итератор: три шага обхода','set<int>{30,10,20}; обход по порядку компаратора.',[
('1. it = numbers.begin()',['[10]  20   30   end  → *it == 10']),
('2. ++it',['10  [20]  30   end  → *it == 20']),
('3. ++it',['10   20  [30]  end  → *it == 30']),
('4. ++it',['10   20   30  [end] → останавливаемся; *it недопустимо.'])], 'find(k) возвращает позицию ключа или end(), а не числовой индекс.')
rows('55_amortized_math','Амортизированная оценка','Рассматриваем последовательность из M операций, а не случайные входы.',[
('Определение для этой модели',['S(M) = c₁ + … + cₘ. Если S(M) ≤ C·M, цена на операцию O(1).']),
('Пример: M=16',['16 дешёвых вставок + 15 переносов = 31; 31/16 ≈ 1,94.']),
('Геометрическая сумма',['1+2+4+…+2ᵏ < 2M ⇒ S(M) < 3M для любого M ≥ 1.']),
('Не путать с худшим случаем',['Вставка №9 стоит 9; отдельная вставка с ростом может стоить O(N).'])], 'Амортизация не требует вероятностного распределения операций.')

# Final visual pass: same SVG primitives, exact PNG counterparts.
import draw_refined

import draw_clarified

import draw_hash_revision

import draw_collision_revision
import draw_second_revision

import draw_index_revision
