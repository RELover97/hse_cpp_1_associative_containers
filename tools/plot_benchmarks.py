"""Usage: python tools/plot_benchmarks.py [CSV] [output directory]. Requires matplotlib."""
import csv
import sys
from pathlib import Path
from collections import defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
source = Path(sys.argv[1]) if len(sys.argv) > 1 else root/'benchmarks/sample-linux-gcc.csv'
out = Path(sys.argv[2]) if len(sys.argv) > 2 else root/'illustrations'
out.mkdir(parents=True, exist_ok=True)
rows = defaultdict(list)
with source.open() as f:
    for row in csv.DictReader(f):
        rows[row['container']].append(row)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':14,
                     'axes.spines.top':False,'axes.spines.right':False,
                     'svg.fonttype':'none'})
for filename, field, title, ylabel in [
    ('10_bench_find','hit_ns','Успешный поиск','нс / поиск'),
    ('11_bench_insert','insert_ns','Вставка из пустого состояния','нс / вставка'),
    ('13_bench_erase','erase_ns','Удаление по ключу','нс / удаление'),
]:
    fig, axes = plt.subplots(1,2,figsize=(12,5.8),sharey=True)
    fig.suptitle(title, fontsize=23, fontweight='bold', x=.06, ha='left', color='#142c43')
    for ax, names, caption in zip(axes, [('set','unordered_set'),('map','unordered_map')],
                                  ['Множества','Словари']):
        ax.set_title(caption, fontweight='bold', color='#142c43')
        for name, color in zip(names,['#245b9e','#087f78']):
            data = sorted(rows[name],key=lambda r:int(r['n']))
            ax.plot([int(r['n']) for r in data],[float(r[field]) for r in data],
                    marker='o',linewidth=2.4,color=color,label=name)
        ax.set_xscale('log',base=2)
        ax.set_xlabel('N, число элементов')
        ax.grid(alpha=.23)
        ax.legend(frameon=False,fontsize=12)
    axes[0].set_ylabel(ylabel)
    fig.text(.06,.025,'Реальные замеры • медиана времени на операцию • без предварительного резервирования',
             fontsize=11,color='#536a7a')
    fig.tight_layout(rect=(0,.07,1,.91))
    fig.savefig(out/(filename+'.png'),dpi=100)
    fig.savefig(out/(filename+'.svg'))
    plt.close(fig)
