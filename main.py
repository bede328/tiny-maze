import glob
a, = glob.glob('/input/*')
for b in glob.re.findall(r'\D+\n', open(a).read()):
    c = b.find('\n', 1);f = b.find('E');g = {b.find('S')};n = 0;d = {i for i, j in enumerate(b) if j > '-'}
    while f not in g and g:d -= g;n += 1;g = d&{i+j for i in g for j in (1, -1, c, -c)}
    print(n if f in g else -1, file=open(a.replace('in', 'out'), 'a'))