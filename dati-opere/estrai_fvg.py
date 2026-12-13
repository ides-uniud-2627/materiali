import sys,csv
csv.field_size_limit(10**9)
r=csv.reader(sys.stdin,delimiter=';')
h=next(r); ix={k:i for i,k in enumerate(h)}
w=csv.writer(open('fvg_lp.csv','w',newline=''),delimiter=';'); w.writerow(h); n=0
for row in r:
    if len(row)!=len(h): continue
    if row[ix['REGIONE']].startswith('FRIULI') and row[ix['COD_NATURA_DIPE']]=='LP':
        w.writerow(row); n+=1
print(n)
