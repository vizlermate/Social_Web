"""Exploratory within-upload themes on a reproducible sample of unique texts."""
import random
import regex
import numpy as np
from scipy.optimize import linear_sum_assignment
from sklearn.decomposition import NMF
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from threadpoolctl import threadpool_limits

from analysis import normalise

# Common function words and corpus-wide title words. Applied to all uploads.
STOP = set(ENGLISH_STOP_WORDS) | set("""
minecraft movie película film trailer teaser tráiler
que para por una uno unos del los las como con pero esto esta este está es en el se la lo mi
más muy ya me les al le si sí no de un su sus hay yo son era ser
hogy egy van volt lesz ezt meg csak mint már nem és vagy az is ez de én ha nekem azt olyan aki nagyon itt
hai hain mein main aur yeh ye ka ke ki ko bhi toh se nahi nhi kya ek tha ko isko bhai
और में का के की है को ये यह एक भी पर से तो नहीं
""".split())
WORDS = regex.compile(r"\p{L}[\p{L}\p{M}]*")


def tokens(text):
    return [word for word in WORDS.findall(text) if len(word) >= 2 and word not in STOP]


def discover(snapshot):
    rows = []
    for video in snapshot["videos"]:
        texts = sorted({normalise(c["text"]) for c in video["comments"]} - {""})
        sample = random.Random(24).sample(texts, min(len(texts), 3000))
        vectorizer = TfidfVectorizer(tokenizer=tokens, token_pattern=None, lowercase=False,
                                     ngram_range=(1, 2), min_df=3, max_df=0.85,
                                     max_features=4000, sublinear_tf=True)
        matrix = vectorizer.fit_transform(sample)
        matrix = matrix[matrix.getnnz(axis=1) > 0]
        vocab = vectorizer.get_feature_names_out()
        with threadpool_limits(limits=1):
            def fit(seed):
                model = NMF(n_components=4, init="random", random_state=seed, max_iter=1000)
                weights = model.fit_transform(matrix)
                return model.components_, weights

            basis, weights = fit(24)
            alternate, _ = fit(42)
        sims = cosine_similarity(basis, alternate)
        ix, iy = linear_sum_assignment(-sims)
        alignment = dict(zip(ix, iy))
        nonzero = weights.max(axis=1) > 0
        dominant = weights[nonzero].argmax(axis=1)
        for i, component in enumerate(basis):
            top = vocab[np.argsort(-component, kind="stable")[:6]]
            rows.append(dict(upload=video["language"], component=i + 1,
                             sampled=len(sample), vectorized=matrix.shape[0],
                             assigned=int(nonzero.sum()), dominant_texts=int((dominant == i).sum()),
                             seed_cosine=round(float(sims[i, alignment[i]]), 3),
                             top_terms=" / ".join(top)))
    return rows
