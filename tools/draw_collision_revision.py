"""Two independent sources of bucket collisions, in the common SVG style."""
from pathlib import Path
source = Path(__file__).with_name('draw_diagrams.py')
exec(compile(source.read_text().split('\nd=Diagram(',1)[0],str(source),'exec'),globals())

def row(d,y,key,h,b,fill):
    for x,w,t in [(75,180,key),(365,220,h),(720,230,b)]:
        d.box(x,y,w,56,t,fill,size=25,mono=True)
    d.arrow(255,y+28,365,y+28); d.arrow(585,y+28,720,y+28)

d=Diagram('Два этапа — два источника коллизий','Разные ключи могут получить одну корзину, даже если их хеши различны.',650)
for x,t in [(165,'Ключ'),(475,'Hash(key)'),(835,'hash % 7')]: d.text(x,143,t,26,BLUE,True,mono=True)
d.text(75,188,'Случай A. Разные хеши, одинаковый индекс',25,INK,True,anchor='start')
row(d,205,'10','10','3',LIGHT); row(d,275,'17','17','3',LIGHT)
d.box(970,205,185,126,'Одна\nкорзина',PEACH,size=23)
d.line(45,358,1155,358)
d.text(75,398,'Случай B. Хеши совпадают (Hash(key) = key % 10)',25,INK,True,anchor='start')
row(d,420,'10','0','0',PEACH); row(d,490,'20','0','0',PEACH)
d.box(970,420,185,126,'Одна\nкорзина',PEACH,size=23)
d.text(600,600,'Коллизия хешей всегда ведёт к одной исходной корзине.',25,TEAL,True)
d.text(600,630,'Обратное неверно. Формула % B — учебный способ выбора индекса.',22,MUTED)
d.save('79_collision_layers')

d=Diagram('Что меняет rehash, а что — новая Hash?','Берём те же пары ключей. Теперь вместо 7 корзин используем 11.',575)
for x,head,old,new,foot,fill in [(45,'Разные хеши: 10 и 17','10 % 7 = 3\n17 % 7 = 3','10 % 11 = 10\n17 % 11 = 6','Эта коллизия исчезла.',MINT),(615,'Одинаковые хеши: 0 и 0','0 % 7 = 0\n0 % 7 = 0','0 % 11 = 0\n0 % 11 = 0','Rehash не разделил ключи.',PEACH)]:
    d.rect(x,140,540,385,LIGHT);d.text(x+270,181,head,26,BLUE,True)
    d.box(x+55,210,430,95,old,'#ffffff',size=26,mono=True)
    d.arrow(x+270,307,x+270,344)
    d.box(x+55,348,430,95,new,fill,size=26,mono=True)
    d.text(x+270,489,foot,24,TEAL if x==45 else RED,True)
d.text(600,553,'Rehash может изменить коллизии корзин, но не устраняет совпадение хешей.',22,MUTED)
d.save('80_collision_rehash')

d=Diagram('Зачем вообще разрешать коллизии?','Вставили 10, затем 17; оба ключа попали в корзину 3. Ищем 17.',550)
for x,head,fill in [(45,'Неправильно: перезаписать',PEACH),(615,'Правильно: сохранить оба',MINT)]:
    d.rect(x,140,540,335,LIGHT);d.text(x+270,180,head,26,RED if x==45 else TEAL,True)
    d.box(x+35,220,105,64,'10',LIGHT,size=28,mono=True);d.arrow(x+150,252,x+220,252)
    d.box(x+230,220,115,64,'17',fill,size=28,mono=True)
    if x==45:
        d.text(x+270,345,'10 потерян!',30,RED,True);d.text(x+270,405,'find(10) ошибочно не найдёт ключ.',23,INK)
    else:
        d.box(x+35,320,105,64,'3',LIGHT,size=26);d.arrow(x+140,352,x+175,352)
        d.box(x+180,320,120,64,'10',LIGHT,size=26);d.arrow(x+300,352,x+335,352)
        d.box(x+340,320,120,64,'17',MINT,size=26)
        d.text(x+270,429,'10 ≠ 17; затем 17 = 17 → найден.',21,INK,mono=True)
d.text(600,520,'Цепочки и пробирование сохраняют корректность; хорошее распределение ускоряет поиск.',22,MUTED)
d.save('81_why_collisions')
