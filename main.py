import glob
a, = glob.glob('/input/*')
for b in glob.re.split('\d.*', open(a).read())[2:]:
    c = b.find('\n', 1);f = b.find('E');g = {b.find('S')};h = 0;d = {e for e, j in enumerate(b) if j > '#'}
    while f not in g and g:h += 1;g = {e + j for e in g for j in (c, -c, 1, -1)} & d;d -= g
    print(h if f in g else -1, file=open(a.replace('in', 'out'), 'a'))