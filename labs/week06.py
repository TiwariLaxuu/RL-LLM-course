"""Week 6: hybrid search. Merge two rankings with reciprocal rank fusion."""
import re
from collections import Counter

DOCS = {
    "c": "The warranty lasts two years.",
    "a": "Error E42 means the sensor cable is disconnected.",
    "b": "If readings stop, check that the probe is plugged in.",
}


def words(t):
    return re.findall(r"[a-z0-9]+", t.lower())


def trigrams(t):
    s = " ".join(words(t))
    return Counter(s[i:i + 3] for i in range(len(s) - 2))


def keyword_rank(q):
    return sorted(DOCS, key=lambda d: len(set(words(q)) & set(words(DOCS[d]))), reverse=True)


def fuzzy_rank(q):
    """Character overlap: a simple stand-in for semantic search."""
    return sorted(DOCS, key=lambda d: sum((trigrams(q) & trigrams(DOCS[d])).values()), reverse=True)


def fuse(rankings, k=60):
    score = Counter()
    for ranking in rankings:
        for position, doc in enumerate(ranking, start=1):
            score[doc] += 1 / (k + position)
    return [doc for doc, _ in score.most_common()]


# No word matches exactly, so keyword search fails here.
query = "disconnecting sensors"
print("keyword:", keyword_rank(query))
print("fuzzy:  ", fuzzy_rank(query))
print("hybrid: ", fuse([keyword_rank(query), fuzzy_rank(query)]))
