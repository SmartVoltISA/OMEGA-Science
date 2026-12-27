import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics import brier_score_loss

SEEDS, NTR, NTE = 30, 300, 700
Q, PF = 0.88, 0.30
PAIRS = [(0,1),(1,2),(2,3),(3,0)]
REPORT_MAP = [(o,f) for o,pair in enumerate(PAIRS) for f in pair]
STATES = np.array([[(i>>3)&1,(i>>2)&1,(i>>1)&1,i&1] for i in range(16)], int)
MODES = [None,0,1,2,3]

def generate(seed, n, mask):
    rng=np.random.default_rng(seed)
    latent=rng.integers(0,2,(n,4))
    y=np.bitwise_xor.reduce(latent[:,mask.astype(bool)],axis=1)
    reports=np.zeros((n,4,2),int)
    for o,pair in enumerate(PAIRS):
        for j,f in enumerate(pair):
            reports[:,o,j]=np.where(rng.random(n)<Q,latent[:,f],1-latent[:,f])
    fault=rng.random(n)<PF
    who=rng.integers(0,4,n)
    for o in range(4):
        m=fault&(who==o)
        reports[m,o,:]=1-reports[m,o,:]
    return y,reports.reshape(n,8),fault

def evidence_packet(raw):
    n=len(raw)
    priors=np.array([1-PF]+[PF/4]*4)
    logp=np.zeros((n,5,16))
    for mi,mode in enumerate(MODES):
        z=np.full((n,16),np.log(priors[mi])-np.log(16))
        for j,(o,f) in enumerate(REPORT_MAP):
            expected=STATES[:,f][None,:]
            if mode==o:
                expected=1-expected
            z+=np.log(np.where(raw[:,j][:,None]==expected,Q,1-Q))
        logp[:,mi,:]=z
    mx=logp.max(axis=1,keepdims=True)
    ls=mx[:,0,:]+np.log(np.exp(logp-mx).sum(axis=1))
    ls-=ls.max(axis=1,keepdims=True)
    p=np.exp(ls)
    return p/p.sum(axis=1,keepdims=True)

def memory_scores(train_x,train_y,test_x,k=15):
    # Leave-one-out on training rows prevents self-label leakage.
    nn=NearestNeighbors(n_neighbors=k+1).fit(train_x)
    d,i=nn.kneighbors(train_x)
    d,i=d[:,1:],i[:,1:]
    w=1/(d+1e-6)
    train_score=(w*train_y[i]).sum(axis=1)/w.sum(axis=1)
    nn_test=NearestNeighbors(n_neighbors=k).fit(train_x)
    dt,it=nn_test.kneighbors(test_x)
    wt=1/(dt+1e-6)
    test_score=(wt*train_y[it]).sum(axis=1)/wt.sum(axis=1)
    return train_score,test_score

def main():
    rows=[]
    for seed in range(SEEDS):
        rng=np.random.default_rng(51000+seed)
        mask=np.zeros(4,int)
        mask[rng.choice(4,size=int(rng.integers(2,5)),replace=False)]=1
        yt,rt,_=generate(100000+seed,NTR,mask)
        yv,rv,fv=generate(200000+seed,NTE,mask)
        pt,pv=evidence_packet(rt),evidence_packet(rv)

        a=RandomForestClassifier(n_estimators=45,min_samples_leaf=2,max_features=None,random_state=seed,n_jobs=1)
        a.fit(rt,yt); pa=a.predict_proba(rv)[:,1]

        b=RandomForestClassifier(n_estimators=45,min_samples_leaf=2,max_features=None,random_state=seed,n_jobs=1)
        b.fit(np.c_[rt,pt],yt); pb=b.predict_proba(np.c_[rv,pv])[:,1]

        mt,mv=memory_scores(pt,yt,pv)
        c=RandomForestClassifier(n_estimators=45,min_samples_leaf=2,max_features=None,random_state=seed,n_jobs=1)
        c.fit(np.c_[rt,pt,mt],yt); pc=c.predict_proba(np.c_[rv,pv,mv])[:,1]

        verifier=ExtraTreesClassifier(n_estimators=35,min_samples_leaf=2,max_features=None,random_state=seed+100,n_jobs=1)
        verifier.fit(rt,yt); pver=verifier.predict_proba(rv)[:,1]
        predc=(pc>=0.5).astype(int)
        predv=(pver>=0.5).astype(int)
        accept=(predc==predv)&(np.maximum(pc,1-pc)>=0.65)&(np.maximum(pver,1-pver)>=0.65)

        rows.append({
            "seed":seed,
            "A_raw_accuracy":np.mean((pa>=0.5)==yv),
            "B_organs_accuracy":np.mean((pb>=0.5)==yv),
            "C_memory_accuracy":np.mean(predc==yv),
            "D_coverage":accept.mean(),
            "D_selective_accuracy":np.mean(predc[accept]==yv[accept]) if accept.any() else np.nan,
            "A_fault_accuracy":np.mean((pa[fv]>=0.5)==yv[fv]),
            "B_fault_accuracy":np.mean((pb[fv]>=0.5)==yv[fv]),
            "C_fault_accuracy":np.mean(predc[fv]==yv[fv]),
            "A_brier":brier_score_loss(yv,pa),
            "B_brier":brier_score_loss(yv,pb),
            "C_brier":brier_score_loss(yv,pc)
        })
    df=pd.DataFrame(rows)
    df.to_csv("omega_c_v20_local_paired_trials.csv",index=False)
    comparisons=[]
    for x,y in [("B_organs_accuracy","A_raw_accuracy"),("C_memory_accuracy","B_organs_accuracy"),
                ("B_fault_accuracy","A_fault_accuracy"),("C_fault_accuracy","B_fault_accuracy")]:
        d=df[x]-df[y]; se=d.std(ddof=1)/np.sqrt(SEEDS)
        comparisons.append({"comparison":x+" minus "+y,"mean":d.mean(),
                            "ci95_low":d.mean()-1.96*se,"ci95_high":d.mean()+1.96*se})
    pd.DataFrame(comparisons).to_csv("omega_c_v20_paired_comparisons.csv",index=False)
    means=df.drop(columns="seed").mean()
    with open("omega_c_v20_summary.json","w") as f:
        json.dump({"means":means.to_dict(),"paired_comparisons":comparisons},f,indent=2)
    labels=["A raw","B organs","C memory","D verifier"]
    vals=[means.A_raw_accuracy*100,means.B_organs_accuracy*100,
          means.C_memory_accuracy*100,means.D_selective_accuracy*100]
    fig,ax=plt.subplots(figsize=(9,5))
    ax.bar(labels,vals); ax.set_ylim(45,85); ax.set_ylabel("Accuracy (%)")
    ax.set_title("Omega-C v2.0 local architecture prototype")
    ax.grid(axis="y",alpha=0.25)
    for i,v in enumerate(vals): ax.text(i,v+0.5,f"{v:.1f}%",ha="center")
    ax.text(3,47,f"Verifier coverage: {means.D_coverage*100:.1f}%",ha="center")
    plt.tight_layout(); plt.savefig("omega_c_v20_local_comparison.png",dpi=180)

if __name__=="__main__":
    main()
