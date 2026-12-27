import json, os
N=200000
def spf_sieve(N):
    spf=list(range(N+1))
    for i in range(2,int(N**.5)+1):
        if spf[i]==i:
            for j in range(i*i,N+1,i):
                if spf[j]==j:spf[j]=i
    return spf
def primes_of(u,spf):
    r=[]
    while u>1:
        p=spf[u];r.append(p)
        while u%p==0:u//=p
    return r
def f_val(u,ps):
    if len(ps)==1:return u*ps[0]
    p=ps[0];best=p
    while best<=u:best*=p
    ps=sorted(ps)
    def dfs(i,cur):
        nonlocal best
        if u<cur<best:best=cur
        if i==len(ps):return
        p=ps[i];val=cur
        while val<best:
            dfs(i+1,val)
            if val>best//p:break
            val*=p
    dfs(0,1)
    return best
def main():
    spf=spf_sieve(N);rows=[];records=[];best_gap=0;gap2=[]
    for u in range(2,N+1):
        ps=primes_of(u,spf);f=f_val(u,ps);rows.append((u,f))
        if f-u==2:gap2.append(u)
        if len(ps)>1 and f-u>best_gap:
            best_gap=f-u;records.append({"u":u,"f":f,"gap":f-u,"prime_factors":ps})
    os.makedirs("data",exist_ok=True)
    with open("data/f_values.csv","w") as fh:
        fh.write("u,f_u,gap\n")
        for u,f in rows:fh.write(f"{u},{f},{f-u}\n")
    summary={"N":N,"gap_records_non_prime_power":records,
             "gap2_count":len(gap2),"gap2_u":gap2,
             "max_gap_non_prime_power":records[-1]}
    with open("data/summary.json","w") as fh:json.dump(summary,fh,indent=2,sort_keys=True);fh.write("\n")
    print("computed f(u) for 2<=u<=",N,"gap2 count",len(gap2),"max non-pp gap",records[-1])
if __name__=="__main__":main()
