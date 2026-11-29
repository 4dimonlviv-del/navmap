#!/usr/bin/env python3
"""Вежі України з OpenCelliD (MCC 255; CC BY-SA 4.0, © OpenCelliD / Unwired Labs) -> компактний towers.csv.gz для
NavLogger: radio,mcc,net,area,cell,lat,lon,range,samples. Колонки вхідного файлу OpenCelliD:
radio,mcc,net,area,cell,unit,lon,lat,range,samples,changeable,created,updated,averageSignal.
Відкидаємо записи з 1 вимірюванням і з range > 20 км (неточні центроїди)."""
import csv, gzip, sys, io, datetime
src, dst = sys.argv[1], sys.argv[2]
n = k = 0
out = io.StringIO()
w = csv.writer(out, lineterminator='\n')
with gzip.open(src, 'rt', encoding='utf-8', errors='replace') as f:
    for r in csv.reader(f):
        if not r or r[0] == 'radio': continue
        n += 1
        try:
            radio, mcc, net, area, cell = r[0], int(r[1]), int(r[2]), int(r[3]), int(r[4])
            lon, lat, rng, smp = float(r[6]), float(r[7]), int(float(r[8] or 0)), int(r[9] or 0)
        except Exception:
            continue
        if mcc != 255 or smp < 2 or rng > 20000 or not (44 < lat < 53 and 22 < lon < 41): continue
        w.writerow([radio, mcc, net, area, cell, '%.5f' % lat, '%.5f' % lon, rng, smp]); k += 1
hdr = '# вежі України з OpenCelliD (CC BY-SA 4.0, (c) OpenCelliD / Unwired Labs); %s; %d шт.\nradio,mcc,net,area,cell,lat,lon,range,samples\n' % (datetime.date.today().isoformat(), k)
with gzip.open(dst, 'wt', encoding='utf-8') as g:
    g.write(hdr + out.getvalue())
print('усього %d, взято %d' % (n, k))
