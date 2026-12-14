"""AI Mood Journal Analyzer - lexicon sentiment scoring and trend detection."""
import re
from collections import Counter
from statistics import mean

POSITIVE={"happy":2,"great":2,"amazing":3,"good":1,"grateful":2,"calm":2,"proud":2,"excited":2,"love":2,"win":2,"success":2,"peaceful":2,"energetic":2,"confident":2,"fun":1}
NEGATIVE={"sad":-2,"tired":-1,"angry":-2,"stressed":-2,"anxious":-2,"bad":-1,"fail":-2,"failed":-2,"worried":-2,"lonely":-2,"pain":-2,"boring":-1,"upset":-2,"fear":-2,"sick":-2}
INTENSIFIERS={"very":1.5,"really":1.5,"extremely":2.0,"slightly":0.5,"somewhat":0.7}

def score_entry(text):
    words=re.findall(r"[a-z']+",text.lower()); score=0.0; hits=[]
    for i,w in enumerate(words):
        base=POSITIVE.get(w,NEGATIVE.get(w,0))
        if base:
            mult=INTENSIFIERS.get(words[i-1],1.0) if i>0 else 1.0
            if i>0 and words[i-1] in ("not","never","no"): base=-base*0.8
            score+=base*mult; hits.append(w)
    label="positive" if score>1 else "negative" if score<-1 else "neutral"
    return round(score,2),label,hits

def analyze(entries):
    """entries: list of (date, text). Returns per-entry scores and trend summary."""
    scored=[(d,)+score_entry(t) for d,t in entries]
    scores=[s for _,s,_,_ in scored]
    half=max(1,len(scores)//2)
    trend=mean(scores[half:])-mean(scores[:half]) if len(scores)>1 else 0
    keywords=Counter(w for _,_,_,hits in scored for w in hits)
    return {"entries":scored,"average":round(mean(scores),2),
            "best_day":max(scored,key=lambda x:x[1])[0],"toughest_day":min(scored,key=lambda x:x[1])[0],
            "trend":"improving" if trend>0.5 else "declining" if trend<-0.5 else "stable",
            "top_keywords":keywords.most_common(5)}

def main():
    entries=[("2026-12-08","Felt tired and stressed about exams, worried all day."),
             ("2026-12-09","Good study session, calm and confident after revision."),
             ("2026-12-10","Very happy today! Great feedback, feeling proud and grateful."),
             ("2026-12-11","A bit anxious but energetic; fun practice with friends."),
             ("2026-12-12","Amazing day, excited and peaceful. I love this progress!")]
    print("=== AI Mood Journal Analyzer (demo) ===")
    result=analyze(entries)
    for date,score,label,hits in result["entries"]:
        bar="#"*int(abs(score)*2)
        print(f"{date}  score {score:+.1f}  {label:8s} {bar}  ({', '.join(hits)})")
    print(f"\nAverage: {result['average']} | Trend: {result['trend']}")
    print(f"Best day: {result['best_day']} | Toughest day: {result['toughest_day']}")
    print("Top mood words:",", ".join(f"{w} x{c}" for w,c in result["top_keywords"]))
    print("Tip: journal daily; small consistent entries reveal patterns early.")

if __name__=="__main__":
    main()
