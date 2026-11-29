"""Additional lecture cards. SVG and PNG generated from the same primitives."""
from pathlib import Path
source = Path(__file__).with_name('draw_diagrams.py')
exec(compile(source.read_text().split('\nd=Diagram(',1)[0],str(source),'exec'),globals())

def code(d, x, y, lines, size=25, step=36):
    for i, line in enumerate(lines):
        indent = len(line) - len(line.lstrip())
        d.text(x + indent*size*0.60,y+i*step,line.lstrip(),size,INK,anchor='start',mono=True)

# Actual implementation idea: original function body from GCC 14, shortened.
d=Diagram('Как реализован std::hash<int> в libstdc++?','GCC 14: упрощённая специализация, без макроса и служебного базового класса.',555)
d.rect(45,130,660,235,LIGHT)
code(d,68,169,['struct IntHash {','    std::size_t operator()(int x)','        const noexcept {','        return static_cast<std::size_t>(x);','    }','};'],23,32)
d.box(750,145,405,70,'IntHash{}(42)',LIGHT,size=26,mono=True)
d.arrow(952,216,952,255);d.box(750,259,405,70,'std::size_t{42}',MINT,size=26,mono=True)
d.text(600,410,'Хеш = 42. Но это не номер корзины!',29,BLUE,True)
d.box(180,445,840,65,'Учебный индекс при B = 7: 42 % 7 = 0',MINT,size=27,mono=True)
d.text(600,541,'Стандарт C++ не требует такой реализации. Не добавляем специализацию в namespace std.',20,MUTED)
d.save('74_stl_int_hash')

d=Diagram('std::hash<std::string> в libstdc++ (GCC 14)','Строка — последовательность байтов. Хешер использует её содержимое, а не адрес объекта.',555)
d.box(45,145,300,68,'"SKU-101"',LIGHT,size=30,mono=True)
d.arrow(345,179,420,179);d.box(425,145,730,68,'s.data() + длина s.size()',LIGHT,size=28,mono=True)
for i,ch in enumerate('SKU-101'):
    x=190+i*117;d.box(x,253,94,64,ch,MINT,size=31,mono=True)
d.arrow(600,320,600,365)
d.box(270,370,660,64,'_Hash_impl::hash → _Hash_bytes',LIGHT,size=26,mono=True)
d.arrow(600,437,600,470);d.box(390,474,420,55,'число std::size_t',MINT,size=26)
d.text(600,548,'Внутренний алгоритм зависит от STL и версии; полиномиальный хеш — учебный.',20,MUTED)
d.save('75_stl_string_hash')

# Workload and functions. All values are for ASCII and exact 64-bit arithmetic.
keys=['101','102','103','201','202','203','301','302']
full=['SKU-'+k for k in keys]
def poly(s):
    h=0
    for c in s.encode('ascii'): h=(31*h+c)%(1<<64)
    return h
bad={i:[] for i in range(11)}; good={i:[] for i in range(11)}
for s,k in zip(full,keys):
    bad[ord(s[0])%11].append(k);good[poly(s)%11].append(k)
d=Diagram('Две функции — одни и те же товарные коды','В базе магазина восемь артикулов. Все начинаются с SKU-, но товары разные.',620)
for i,s in enumerate(full):
    x=65+(i%4)*275;y=132+(i//4)*65
    d.box(x,y,245,52,s,LIGHT,size=25,mono=True)
for x,head,fill,lines,note in [(45,'Плохая для этих ключей',PEACH,['return key[0];  // S','h("SKU-101") = 83','h("SKU-302") = 83'],'Различия в номере игнорируются.'),(615,'Лучше для этих ключей',MINT,['h = 0;','for (unsigned char c : key)','    h = h * 31 + c;'],'Учитываем каждый символ и его позицию.')]:
    d.rect(x,285,540,260,fill)
    d.text(x+270,325,head,27,RED if x==45 else TEAL,True)
    code(d,x+25,370,lines,23,36)
    d.text(x+270,520,note,20,INK,True)
d.text(600,590,'Функции корректны по равенству. Отличается качество распределения, не корректность поиска.',20,MUTED)
d.save('76_hash_functions')

# Same indices, one chain vs scattered keys.
d=Diagram('Почему распределение влияет на скорость поиска','11 корзин. Индекс = hash % 11. В ячейках показаны номера товаров после SKU-.',680)
d.text(55,145,'Только первый символ: 83 % 11 = 6',26,RED,True,anchor='start')
for i in range(11):
    x=55+i*99;d.text(x+46,184,i,22,MUTED,True,mono=True)
    d.box(x,200,92,60,'8' if i==6 else '—',PEACH if i==6 else LIGHT,size=28,mono=True)
d.text(55,299,'Корзина 6 содержит цепочку из 8 ключей:',24,INK,True,anchor='start')
for j,k in enumerate(keys):
    x=63+j*137;d.box(x,315,120,58,k,PEACH if j!=7 else MINT,size=26,mono=True)
    if j<7:d.arrow(x+120,344,x+135,344)
d.text(55,409,'Поиск SKU-302: 8 сравнений.',27,RED,True,anchor='start')
d.line(45,435,1155,435)
d.text(55,473,'Все символы: полиномиальный хеш',26,TEAL,True,anchor='start')
for i in range(11):
    x=55+i*99;d.text(x+46,507,i,20,MUTED,mono=True)
    d.box(x,518,92,60,good[i][0] if good[i] else '—',MINT if good[i] else LIGHT,size=24,mono=True)
d.text(55,620,'Поиск SKU-302: 1 сравнение. Максимум один ключ в корзине.',26,TEAL,True,anchor='start')
d.text(600,657,'Считаем сравнения в учебных цепочках в порядке вставки, а не время в наносекундах.',20,MUTED)
d.save('22_hash_quality')

# A common example for all three concepts (before, attempted insert, after).
d=Diagram('Когда load_factor вызывает rehash?','Учебная таблица: hash(k) = k; индекс = k % B. Порог max_load_factor = 0,75.',700)
for x,head,fill in [(45,'1. До вставки',LIGHT),(425,'2. Хотим вставить 2',PEACH),(805,'3. После rehash + insert',MINT)]:
    d.rect(x,135,350,480,fill);d.text(x+175,174,head,25,INK,True)
for x,values,b in [(45,{1:'1, 5, 9'},4),(805,{1:'1, 9',2:'2',5:'5'},8)]:
    for j in range(b):
        y=205+j*38;d.text(x+43,y+25,j,20,MUTED,mono=True)
        d.box(x+70,y,245,33,values.get(j,'—'),'#ffffff',size=21,mono=True)
    d.text(x+175,535,'N = 3, B = 4' if b==4 else 'N = 4, B = 8',25,INK,True,mono=True)
    d.text(x+175,574,'3/4 = 0,75' if b==4 else '4/8 = 0,50',30,TEAL,True,mono=True)
d.text(600,224,'Старых корзин: 4',25,INK)
d.box(449,260,302,58,'(3 + 1) / 4 = 1', '#ffffff',size=26,mono=True)
d.text(600,365,'1 > 0,75',32,RED,True,mono=True)
d.text(600,403,'Порог будет превышен',24,RED,True)
d.box(449,436,302,68,'Нужен рост B\nи перестройка',MINT,size=24)
d.text(600,560,'rehash',30,TEAL,True,mono=True)
d.arrow(395,375,425,375);d.arrow(775,375,805,375)
d.text(600,650,'Минимум ⌈4 / 0,75⌉ = 6 корзин; в модели выбираем 8. STL может выбрать другое B.',22,INK,True)
d.text(600,680,'Порог остаётся 0,75. Rehash меняет B, а не число старых элементов N.',22,MUTED)
d.save('77_load_rehash_connection')

# Standalone detail: exact mapping before and after rehash, before inserting 2.
d=Diagram('Rehash: меняем B, пересчитываем индексы','До вставки нового ключа: N = 3, старые ключи 1, 5, 9. Порог остаётся 0,75.',580)
for x,head,items,b in [(45,'B = 4',{1:'1, 5, 9'},4),(805,'B = 8',{1:'1, 9',5:'5'},8)]:
    d.rect(x,135,350,390,LIGHT if b==4 else MINT);d.text(x+175,172,head,29,INK,True,mono=True)
    for j in range(b):
        y=192+j*38;d.text(x+45,y+25,j,20,MUTED,mono=True);d.box(x+73,y,240,33,items.get(j,'—'),'#ffffff',size=21,mono=True)
for i,(a,b) in enumerate([('1 % 4 = 1','1 % 8 = 1'),('5 % 4 = 1','5 % 8 = 5'),('9 % 4 = 1','9 % 8 = 1')]):
    y=200+i*98;d.text(600,y,a,24,INK,mono=True);d.text(600,y+37,b,25,TEAL,True,mono=True)
d.text(600,551,'После rehash α = 3/8 = 0,375. Затем добавляем 2: α = 4/8 = 0,50.',24,INK,True)
d.save('41_rehash_steps');d.save('23_rehash_buckets')

# Separate definition cards, aligned with the unified model.
d=Diagram('load_factor: текущая средняя нагрузка','N — количество ключей; B — количество корзин. Не доля непустых корзин.',440)
for j in range(4):
    x=70+j*270;d.text(x+120,154,j,22,MUTED,mono=True);d.box(x,170,240,80,'1, 5, 9' if j==1 else '—',MINT if j==1 else LIGHT,size=30,mono=True)
d.box(100,300,1000,70,'load_factor = N / B = 3 / 4 = 0,75',MINT,size=32,mono=True)
d.text(600,415,'Одна непустая корзина из четырёх, но средняя нагрузка 0,75.',24,INK)
d.save('58_load_factor')
d=Diagram('max_load_factor: порог для роста','Порог — не ограничение длины каждой корзины. Сравниваем с общей нагрузкой.',470)
d.box(45,150,525,90,'Текущая: 3/4 = 0,75',LIGHT,size=29,mono=True)
d.box(630,150,525,90,'После новой вставки: 4/4 = 1',PEACH,size=26,mono=True)
d.arrow(570,195,630,195)
d.box(175,290,850,74,'max_load_factor = 0,75; 1 > 0,75',MINT,size=30,mono=True)
d.text(600,420,'Нужно увеличить B и перераспределить ключи (rehash).',27,INK,True)
d.save('61_max_load_factor')

# New Big O illustration: two visibly different functions, not just two lines.
d=Diagram('Big O: линейная функция и квадратичная граница','Сравниваем T(N) = 2N + 15 и f(N) = N². Выбираем c = 1.',640)
x0,y0=110,510;dx=82;dy=5.2
X=lambda n:x0+n*dx
Y=lambda v:y0-v*dy
d.rect(X(5),140,X(8)-X(5),y0-140,MINT,MINT,0)
for v in [0,10,20,30,40,50,60,70]:
    y=Y(v);d.line(x0,y,X(8),y,LINE);d.text(x0-20,y+7,v,19,MUTED,anchor='end')
for n in range(9):
    x=X(n);d.text(x,y0+28,n,20,MUTED,mono=True)
d.line(x0,140,x0,y0,INK);d.line(x0,y0,X(8)+15,y0,INK)
d.text(55,130,'Цена',22,INK,True);d.text(X(8)+20,y0+27,'N',22,INK,True)
for fn,col in [(lambda n:2*n+15,BLUE),(lambda n:n*n,TEAL)]:
    # N is discrete; connect points to make growth visible.
    for i in range(8):d.line(X(i),Y(fn(i)),X(i+1),Y(fn(i+1)),col)
    for i in range(9):d.parts.append(f'<circle cx="{X(i)}" cy="{Y(fn(i))}" r="4" fill="{col}"/>')
d.parts.append(f'<path d="M{X(5)} 140 V{y0}" stroke="{MUTED}" stroke-dasharray="6 5" stroke-width="2"/>')
d.text(X(5),130,'N₀ = 5',24,INK,True)
d.rect(825,155,330,365,LIGHT)
d.text(990,193,'Две функции',26,INK,True)
d.text(990,237,'T(N) = 2N + 15',25,BLUE,True,mono=True)
d.text(990,279,'f(N) = N²',25,TEAL,True,mono=True)
d.text(990,328,'N = 4: 23 > 16',25,RED,True,mono=True)
d.text(990,375,'N = 5: 25 = 25',25,INK,True,mono=True)
d.text(990,422,'N ≥ 5: T(N) ≤ f(N)',24,TEAL,True,mono=True)
d.text(990,480,'c = 1, N₀ = 5',24,INK,True,mono=True)
d.text(600,590,'T(N) ∈ O(N²) — верная, но не точная по порядку верхняя граница.',25,INK,True)
d.text(600,622,'T(N) также принадлежит O(N): Big O не обязано быть самой тесной оценкой.',22,MUTED)
d.save('72_big_o_example')

# Actual output from the verified GCC 14/libstdc++ run, not the model.
d=Diagram('Автоматический rehash: настоящий unordered_set','Один запуск 09e_automatic_rehash на GCC 14 / libstdc++. Порог = 0,75.',540)
for x,title,vals,fill in [(45,'До вставки',['N = 3; B = 5','load = 3/5 = 0,6'],LIGHT),(425,'Прогноз без роста',['N = 4; B = 5','load = 4/5 = 0,8'],PEACH),(805,'После вставки',['N = 4; B = 11','load ≈ 0,364'],MINT)]:
    d.rect(x,150,350,200,fill);d.text(x+175,190,title,25,INK,True)
    for i,t in enumerate(vals):d.text(x+175,247+i*53,t,25,INK,True,mono=True)
d.arrow(395,250,425,250);d.arrow(775,250,805,250)
d.text(600,395,'0,8 > 0,75 → автоматически увеличилось B: 5 → 11.',27,TEAL,True)
d.text(600,443,'0,364 < 0,75; max_load_factor по-прежнему 0,75.',25,INK)
d.text(600,505,'Конкретное число корзин выбирает STL. На другой библиотеке значения могут отличаться.',22,MUTED)
d.save('78_real_rehash')
