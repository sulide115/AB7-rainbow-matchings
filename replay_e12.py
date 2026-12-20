"""Independent replay of the actual E12 certificate using only Python sets.
Run with Python 3.10+ in any directory. No assertions or compiler required.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROOT = tuple(enumerate(zip((0,1,3,4,6,7),(1,2,4,5,6,7))))
BOARD = {(i,j) for i in range(8) for j in range(8)}
EXPECTED = 'c0a8a159103435af69bd548f29a1573e4f21390544bbbfcd3c42079ef0aa8094'

def require(condition, message):
    if not condition:
        raise ValueError(message)

def replay(data, trace=False):
    """A positive triple is (colour,(row,column)). Root order is not reversed."""
    pos = 0
    counts = Counter()
    require(len(data)%6 == 0, 'partial word')
    def word():
        nonlocal pos
        code = data[pos:pos+6]
        require(len(code)==6, 'unexpected end')
        pos += 6
        v = 0
        for ch in reversed(code):
            require(35<=ch<=98, 'invalid digit')
            v = v*64 + ch-35
        require(v < (1<<32), 'word out of range')
        return v
    def inference(path, target, code):
        chosen = []
        while code:
            code, j = divmod(code,64)
            require(1<=j<=len(path), 'witness out of range')
            chosen.append(path[j-1])
        if len(chosen)==1:
            colour,(x,y) = chosen[0]
            require(colour==target,'same-colour rule')
            return {(i,j) for i,j in BOARD if (i==x) != (j==y)}
        # E12 has no binding multiplicity cap and no external labels.
        require(len(chosen)==5 and {c for c,_ in chosen}==set(range(6))-{target}, 'wrong colours')
        rows = {x for _,(x,y) in chosen}
        cols = {y for _,(x,y) in chosen}
        require(len(rows)==len(cols)==5,'overlapping endpoints')
        holes = set(range(8)) - rows - cols
        loops = sum(x==y for _,(x,y) in chosen)
        return {(i,j) for i in range(8) if i not in rows for j in range(8) if j not in cols
                if not holes.issubset({i,j}) or loops+(i==j)>2}
    def visit(path, inherited, level):
        start = pos
        require(level<50,'depth bound')
        counts['nodes']+=1
        counts['depth']=max(level,counts['depth'])
        head, size = word(),word()
        c = head%8
        rmask,cmask = (head>>3)%8192, head>>16
        require(c<6 and rmask<256 and cmask<256,'illegal header')
        rows = {i for i in range(8) if (rmask>>i)%2}
        cols = {i for i in range(8) if (cmask>>i)%2}
        require(len(rows)+len(cols)<8,'cover too large')
        nw,nc = divmod(size,256)
        counts['witnesses']+=nw
        uncovered = {(i,j) for i,j in BOARD if i not in rows and j not in cols}
        excluded = list(inherited)
        # The other sets remain read-only. No conclusion from a child leaks into a sibling.
        excluded[c] = set(excluded[c])
        cuts = []
        for _ in range(nw):
            code = word()
            proved = inference(path,c,code)
            fresh = uncovered & (proved-excluded[c])
            if trace:cuts.append([code,sorted(x*16+y for x,y in fresh)])
            excluded[c].update(proved)
        if trace:print(json.dumps(dict(offset=start,depth=level,colour=c,rows=sorted(rows),
            cols=sorted(cols),cuts=cuts,children=nc),separators=(',',':')))
        for _ in range(nc):
            x,y = divmod(word(),16)
            require((x,y) in BOARD,'bad child cell')
            if trace:print('assume',c,x,y)
            visit(((c,(x,y)),)+path,excluded,level+1)
            excluded[c].add((x,y))
        require(uncovered <= excluded[c], 'unjustified uncovered cell at byte '+str(start))
        if trace:print('excluded',start,pos)
    visit(ROOT,[set() for _ in range(6)],0)
    require(pos==len(data),'trailing data')
    return counts

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--trace',action='store_true',help='emit every cover, cut, child and return')
    p.add_argument('--negative',action='store_true',help='test malformed inputs without using the digest')
    args=p.parse_args()
    data=Path(__file__).with_name('E12.words').read_bytes()
    require(sha256(data).hexdigest()==EXPECTED,'E12 hash mismatch')
    counts=replay(data,args.trace)
    require(counts==Counter(nodes=23890,witnesses=106307,depth=17),'unexpected counts')
    print('PASS E12',len(data),'bytes',dict(counts))
    if args.negative:
        for why,broken in [('truncation',data[:18]),('bad alphabet',b'!'+data[1:]),
                           ('bad colour',b'*'+data[1:]),('unjustified leaf',b'#'*12),
                           ('trailing word',data+b'#'*6)]:
            try:replay(broken)
            except ValueError as e:print('REJECT',why,str(e))
            else:raise RuntimeError('accepted '+why)
if __name__=='__main__':main()
