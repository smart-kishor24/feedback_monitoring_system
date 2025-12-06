# modules/analyzer.py
import re
from collections import Counter
from datetime import datetime

# Predefined keywords (simple rule-based)
POSITIVE_WORDS = {
    "good", "great", "excellent", "awesome", "happy", "satisfied", "love", "thanks", "thank you", "fantastic", "appreciate"
}
NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "hate", "angry", "disappointed", "not working", "poor", "delay", "late", "billing", "refund", "issue", "problem"
}
NEUTRAL_WORDS = {
    "okay", "fine", "average"
}

def normalize_text(text):
    return text.lower()

def score_by_rules(message):
    """
    Very simple rule-based scorer:
    +1 if contains positive keyword and no negative
    -1 if contains negative keyword and no positive
     0 otherwise or mixed signals
    """
    t = normalize_text(message)
    # word matching using simple word boundaries
    pos_hits = sum(1 for w in POSITIVE_WORDS if re.search(r"\b" + re.escape(w) + r"\b", t))
    neg_hits = sum(1 for w in NEGATIVE_WORDS if re.search(r"\b" + re.escape(w) + r"\b", t))
    neu_hits = sum(1 for w in NEUTRAL_WORDS if re.search(r"\b" + re.escape(w) + r"\b", t))

    if pos_hits > 0 and neg_hits == 0:
        return {"score": 1, "type": "Positive", "pos_hits": pos_hits, "neg_hits": neg_hits}
    if neg_hits > 0 and pos_hits == 0:
        return {"score": -1, "type": "Negative", "pos_hits": pos_hits, "neg_hits": neg_hits}
    if neg_hits > pos_hits:
        return {"score": -1, "type": "Negative", "pos_hits": pos_hits, "neg_hits": neg_hits}
    if pos_hits > neg_hits:
        return {"score": 1, "type": "Positive", "pos_hits": pos_hits, "neg_hits": neg_hits}
    if neu_hits > 0:
        return {"score": 0, "type": "Neutral", "pos_hits": pos_hits, "neg_hits": neg_hits}
    return {"score": 0, "type": "Neutral", "pos_hits": pos_hits, "neg_hits": neg_hits}

def analyze_records(records):
    """
    Add sentiment analysis to each record in-place and return records.
    """
    for r in records:
        res = score_by_rules(r["message"])
        r.update({
            "sentiment_score": res["score"],
            "sentiment_type": res["type"],
            "pos_hits": res.get("pos_hits", 0),
            "neg_hits": res.get("neg_hits", 0)
        })
    return records
