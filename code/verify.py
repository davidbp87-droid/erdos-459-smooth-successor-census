import csv, itertools, json, math
def admissible(v,u):
    while v>1:
        g=math.gcd(v,u)
        if g==1:return False
        while v%g==0:v//=g
    return True
def prime_factors(u):
    r=[];d=2
    while d*d<=u:
        if u%d==0:
            r.append(d)
            while u%d==0:u//=d
        d+=1 if d==2 else 2
    if u>1:r.append(u)
    return r
def f_product(u):
    ps=prime_factors(u)
    if len(ps)==1:return u*ps[0]
    bound=ps[0]
    while bound<=u:bound*=ps[0]
    ranges=[range(0,int(math.log(bound,p))+2) for p in ps]
    best=bound
    for exps in itertools.product(*ranges):
        v=1
        for p,e in zip(ps,exps):v*=p**e
        if u<v<best:best=v
    return best
def main():
    rows={}
    with open("data/f_values.csv") as fh:
        for row in csv.DictReader(fh):rows[int(row["u"])]=int(row["f_u"])
    assert sorted(rows)==list(range(2,200001))
    for u,f in rows.items():
        assert f>u and admissible(f,u),(u,f)
    # upward-search minimality for u<=3000 (independent of enumeration)
    for u in range(2,3001):
        ps=prime_factors(u)
        if len(ps)==1:
            assert rows[u]==u*ps[0],u
            continue
        v=u+2
        while not admissible(v,u):v+=1
        assert v==rows[u],(u,v,rows[u])
    summary=json.load(open("data/summary.json"))
    for rec in summary["gap_records_non_prime_power"]:
        assert rows[rec["u"]]==rec["f"]==f_product(rec["u"]),rec
    for u in range(997,200001,997):
        assert rows[u]==f_product(u),u
    assert summary["max_gap_non_prime_power"]["u"]==149407
    assert rows[149407]==7890481 and rows[10]==16 and rows[101]==10201
    # negative controls must be rejected
    assert not admissible(rows[10]+1,10)
    assert f_product(10)!=17
    assert not (rows[6]-1>6 and admissible(rows[6]-1,6))
    print("verify459 OK (admissibility all rows; minimality u<=3000, records, every 997th; negative controls rejected)")
if __name__=="__main__":main()
