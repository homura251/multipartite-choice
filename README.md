# Large parts can force larger choice numbers

[Research manuscript (PDF)](output/pdf/large-parts.pdf) · [中文说明](README.zh-CN.md) · [中文独立证明](PROOF.zh-CN.md) · [LaTeX](paper/large-parts.tex) · [Verification guide](verification/README.md)

**Research status, 30 December 2026.** This is an AI-generated mathematical manuscript by Codex, released for independent review. It contains a proposed disproof of [Noel's Conjecture 5.8](https://arxiv.org/pdf/1309.0225#page=62), also stated as [Conjecture 1.6 by Noel, West, Wu and Zhu](https://arxiv.org/pdf/1308.6739#page=3). The general proof has not been peer reviewed or formally verified.

## What fails

The choice number of a graph is the least list size that guarantees a proper colouring for **every** assignment of lists of that size. Fix the number of vertices $n$ and the chromatic number $k$. The conjecture predicts that some maximizer of the choice number is complete $k$-partite with largest part $\lceil n/k\rceil$.

Take $k\ge 10^{110}$ divisible by $25$ and $n=5k+25$. Theorem 1 gives the following comparison.

| Graphs on $n$ vertices with chromatic number $k$ | Choice number |
| --- | --- |
| Every graph with independence number at most $29$ | At most $8k/5$ |
| Complete multipartite graph with one part of size $30$ and $k-1$ parts of size $5$ | Exactly $8k/5+1$ |
| Maximum over all such graphs, without the independence restriction | $8k/5+1$ |

The conjecture predicts a maximizer with largest part **6**. The least possible independence number of a maximizer in this family is **30**. The threshold is a conservative sufficient bound. The proof also gives families with a gap growing linearly in $k$.

## A smaller example with a separate proof

Theorem 15 uses $k=2{,}700{,}000$ and $n=9{,}000{,}000$. Here $\lceil n/k\rceil=4$. Every graph under consideration with independence number at most four has choice number at most **3,666,666**. A complete multipartite graph with 100,000 parts of size twelve and all other parts of size three has choice number at least **3,666,667**.

The [nine-point certificate](verification/order3.json) describes the bad lists. Each point represents 611,111 colours and each row excludes three points. The upper bound uses [variable pool sizes in Section 8.4](paper/profile.tex) and [a price deduction in Section 9](paper/example.tex). A [standalone proof in Chinese](PROOF.zh-CN.md) includes the reduction and the full argument. This comparison alone contradicts the conjecture. It does not identify the exact maximum for this smaller example.

## Why the large part helps

Split $2k$ colours evenly into 25 groups indexed by the points of the affine plane over the field of five elements. Each line gives a list by excluding the five groups on it. Every list has size $8k/5$.

* Each small part uses the five vertical lines. It needs at least two colours because every colour is excluded somewhere.
* The large part uses all 30 lines. Any two colours are excluded together somewhere, even if they belong to the same group. That part needs at least three colours.

Different parts cannot share colours. The lists require at least $2(k-1)+3=2k+1$ colours from a palette of $2k$.

This construction proves the lower bound. **The universal upper bound is essential to the disproof.** Sections 3–6 show that a hypothetical bad assignment would force most parts to have nearly the same palette. An allocation for the exceptional parts and two exchanges then produce a colouring. For just the contradiction with Conjecture 5.8, it suffices to read the $m=5$ case with all parts of size at most six.

## The separate equal-part question

[Noel's Conjecture 5.6](https://arxiv.org/pdf/1309.0225#page=62) considers order $mk$. For $m\in\{3,4,5,6\}$, $k\ge10^{110}$ and $mk\le n<mk+m^2$, the manuscript proves

$$
\max_{|V(G)|=n,\ \chi(G)=k}\operatorname{ch}(G)
= \operatorname{ch}(K_{m*k})
= \left\lceil\frac{2(m-1)k-m+2}{m}\right\rceil .
$$

The all-$k$ equal-part formulas for $m=3,4$ are due to [Kierstead](https://doi.org/10.1016/S0012-365X(99)00157-0) and [Kierstead, Salmon and Wang](https://arxiv.org/abs/1407.3817). The results for $m=5,6$ cover sufficiently large $k$ in [Problem 1.5](https://arxiv.org/pdf/1308.6739#page=3). The manuscript does not settle all $k$ for those sizes or Conjecture 5.6 in general.

Theorem 2 and Corollary 3 also give exact values just below $mk$. For $(m-10^{-24})k\le n<mk$, substitute $r=\lfloor(n-mk)/(m-1)\rfloor$ into $B_m(k,r)$ in the paper.

## The maximum at a fixed ratio

Write $F(n,k)$ for the maximum over $k$-chromatic graphs on $n$ vertices and let $\Phi(a)=\lim_{k\to\infty}F(\lfloor ak\rfloor,k)/k$. [Section 8](paper/profile.tex) gives a finite procedure for computing $\Phi$ on any fixed unit interval with integer endpoints. The procedure can be very large. It compares two part sizes at a time with a **shared** set of colour prices. The approximation to $F(n,k)$ has a bounded error on the lower side and an $O(\sqrt{k\log k})$ error on the upper side for bounded $n/k$.

[Theorem 16](paper/first-interval.tex) gives the following formulas.

| Ratio $a$ | First line | Second line | Where they meet |
| --- | --- | --- | --- |
| $3\le a\le4$ | $4/3+2(a-3)/27$ | $(a+2)/4$ | $66/19$ |
| $4\le a\le5$ | $3/2+3(a-4)/64$ | $(a+3)/5$ | $228/49$ |

Take the larger of the two lines in each row to obtain $\Phi(a)$. For every fixed $3<a<66/19$, restricting the independence number to at most 11 costs a linear amount in $k$. For every fixed $4<a<228/49$ the same conclusion holds with a cap of 19.

For equal part sizes, [Alon, Theorem 3.2](https://arxiv.org/pdf/2009.12692#page=10) established the existence of the limit of $\operatorname{ch}(K_{s*k})/k$. [Section 7](paper/limit.tex) identifies that limit with the maximum integrality gap of weighted set cover on $s$ elements and proves that it is a computable rational number.

## Reproduce the finite checks

From the repository root, run with Python 3.10 or later. Only the standard library is used.

```sh
python -B verification/check.py
```

This checks the rational estimates, the incidence certificates and the numerical thresholds, and runs deterministic tests of the exchanges. The [verification guide](verification/README.md) explains the scope. To rebuild the PDF with Tectonic, run

```sh
tectonic --untrusted --outdir output/pdf paper/large-parts.tex
```

A [source and search note](PRIOR-WORK.md) records the distinction between the conjectures and the limits of the prior-art search. Corrections with a specific lemma, calculation or earlier reference are welcome.
