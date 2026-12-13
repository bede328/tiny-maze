import glob

from collections import Counter, defaultdict, deque
file, = glob.glob('/input/*')
for line in glob.re.findall(r'\D+\n', open(file).read()):
        values = line.find('\n', 1)
        start = line.find('S')
        dist = [-1] * len(line)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + values, node - values, node + 1, node -1:
             if nxt in range(len(line)) and line[nxt]> '-'and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find('E')], file=open(file.replace('in','out'),'a'))