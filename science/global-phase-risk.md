# Global phase risk from one noisy readout

A single GHZ fringe repeats around the phase circle. This page gives one experiment that identifies the fringe and estimates the phase within it. The circuit, sensing state, and measurement settings are fixed before the exposure. Every sensor used to resolve a fringe counts in the same budget as the sensors used for fine resolution.

## Risk and principal result

Use the [same model](model.md) with $N$ supplied qubit sensors, one exposure to $H=\sum_i Z_i/2$, readout depth at most $d$, and one round of independent bit flips with fixed probability $p\in(0,1/2)$. An estimator returns an angle on the circle from the terminal record. Define

```math
R^\star(N,d)=\inf_{\mathcal P,\widehat\theta}\sup_{\theta\in[0,2\pi)}
\mathbb E_\theta\big[2-2\cos(\widehat\theta-\theta)\big].
```

The infimum uses the same admissible experiments as the local frontier. For the wrapped angular error $e\in[-\pi,\pi]$, the loss lies between $4e^2/\pi^2$ and $e^2$. The two losses therefore give the same risk orders.

Let $U(N,d)$ be either applicable explicit upper bound on pointwise classical Fisher information in the [local frontier](frontier.md). For every $N\ge2$ and depth $d$,

```math
R^\star(N,d)\ge\frac{1}{4(1+U(N,d))}.
```

For the constructive bound, write $c_p=-\log(2\sqrt{p(1-p)})>0$ and choose a fixed $B>\max(2,2^D/c_p)$ on a grid or $B>\max(2,1/c_p)$ with all-to-all gates. Here and below $\log$ is natural unless a base is given. Use the block size $b$ from the corresponding row.

| Architecture | Block size under readout depth $d$ |
|---|---|
| Full $D$-dimensional cubic grid | Set $\ell=\min\big(1+\lfloor d/(2D)\rfloor,\lfloor(B\log(1+N))^{1/D}\rfloor\big)$ and $b=\ell^D$. |
| All-to-all two-qubit gates | Set $b=\min\big(2^{\lfloor d/2\rfloor},\lfloor B\log(1+N)\rfloor\big)$. |

With constants depending only on the fixed detector and architecture, this gives

```math
R^\star(N,d)\le\frac{C}{N\min\{N,b\exp(c_p b)\}}.
```

In particular, the full-grid frontier is

```math
\log\left(1+\frac{1}{NR^\star(N,d)}\right)
=\Theta_{p,D}\left(\min\{(d+1)^D,\log(1+N)\}\right).
```

The minimum readout depth for global Heisenberg risk $R^\star=\Theta(N^{-2})$ has order $(\log N)^{1/D}$ on the full grid and $\log\log N$ with all-to-all two-qubit gates. The all-to-all leading depth coefficient remains open, as in the local frontier.

## A periodic information converse

Consider the joint distribution of the uniform phase and the full detector record $X$. A randomized estimate can use independent classical coins included in $X$. Write $s_\theta(X)=\partial_\theta\log P_\theta(X)$ for the score and $R$ for the risk averaged over the uniform phase. For each labeled setting the conditional detector record has strictly positive likelihood because $p>0$. Its periodicity follows from the integer spectrum differences of $H$. Integration by parts in $\theta$ gives

```math
\mathbb E\big[\sin(\widehat\theta(X)-\theta)s_\theta(X)\big]
=\mathbb E\big[\cos(\widehat\theta(X)-\theta)\big]=1-R/2.
```

There is no boundary term as both functions are periodic and the estimator is fixed for a given record. The same calculation conditioned on a classical setting can be averaged over its parameter-independent distribution. Cauchy–Schwarz and $\sin^2 e\le2-2\cos e$ now imply $(1-R/2)^2\le U(N,d)R$. If $R\le1$, the left side is at least $1/4$. If $R>1$, the claimed lower bound already holds. The worst-case risk is at least this average. The argument applies to biased estimators and all the probes covered by the [support-intersection converse](converse.md).

## How one experiment resolves the fringes

### Quadratures with bounded visibility

Each group uses the [protected parity circuit](construction.md) on $k$ disjoint blocks of size $b$. Its phase frequency is $f=bk$. Choose relative phase $0$ for the cosine setting or $-\pi/2$ for the sine setting. The sign means are $v\cos(f\theta)$ and $v\sin(f\theta)$ with the same visibility $v=(1-2\epsilon_b)^k$, where $\epsilon_b$ is the block majority error. Separate groups supply independent draws because the supplied probe is a product across groups and detector flips are independent. The two quadratures run on distinct groups in the same exposure.

For $m$ uses of each quadrature form $Z=\overline Y_x+i\overline Y_y$ and take its angle, with any fixed convention when $Z=0$. Its mean is $v e^{if\theta}$. If the angular error is at least $\gamma\in(0,\pi/2)$, the complex error has magnitude at least $v\sin\gamma$. Hoeffding's inequality applied to the two sample means yields

```math
\Pr_\theta\big(d_{\mathbb T}(\arg Z,f\theta)\ge\gamma\big)
\le 4\exp[-m v^2\sin^2(\gamma)/4],
```

where $d_{\mathbb T}$ denotes wrapped angular distance. For the mean square, use $d_{\mathbb T}(\arg Z,f\theta)\le2\pi|Z-ve^{if\theta}|/v$. This follows by the sine bound if the complex error is at most $v/2$ and from the bound $\pi$ otherwise. Since the mean square of the complex error is at most $2/m$, the angular mean square is at most $8\pi^2/(mv^2)$, uniformly over the phase.

### Pack the coarse anchors and harmonics

Use $m_c=\lceil256 b^2\log(1+N)/(1-2p)^2\rceil$ single-sensor Ramsey probes in each quadrature to form a coarse angle $\widehat\theta_{-1}$. Its wrapped error exceeds $\pi/(8b)$ with probability at most $4/(1+N)^4$, by the same quadrature bound with $v=1-2p$ and $\sin(\pi/(8b))\ge1/(4b)$. Since $b\le B\log(1+N)$, the anchors occupy at most half the sensors for all sufficiently large $N$ at fixed $p,D,B$.

On a grid, reserve the slab of width $\lfloor L/2\rfloor$ in one coordinate for the anchors and tile the other slab by complete cubes of side $\ell$. For sufficiently large $N=L^D$, the first slab contains the anchors and $\ell\le L/4$. The number of complete blocks is

```math
K=\left\lfloor\frac{\lceil L/2\rceil}{\ell}\right\rfloor
\left\lfloor\frac{L}{\ell}\right\rfloor^{D-1}
\ge\frac{N}{2^{D+1} b}.
```

With all-to-all gates, reserve half the sensors for anchors and use complete blocks of size $b$ in the other half. Then $K$ is at least a constant times $N/b$. Only occupied cubes or blocks are used. Unused sensors can be put in $Z$ eigenstates and ignored.

Use the grouping cap $k_b=\max(1,\lfloor1/(8\epsilon_b)\rfloor)$ from the [finite grouping lemma](frontier.md#a-finite-grouping-lemma). The lemma gives $k_b\ge\exp(c_pb)/16$ and a fixed visibility lower bound $v_\star=\min(3/4,1-2p)$ for every $1\le k\le k_b$. Put $c=v_\star^2\sin^2(\pi/8)/4$. Fix an integer $A$ with $cA>\log4$. For large enough $N$, take the largest power of two $r=2^J$ satisfying

```math
r\le\min\{K/[16(A+1)],k_b\},\qquad m=\lfloor K/(8r)\rfloor.
```

At level $j=0,\ldots,J$, use $m_j=m+A(J-j)$ groups for each quadrature, with $2^j$ blocks per group. The block count is bounded by $2\sum_j m_j2^j \lt 4mr+4Ar\le K$. Each block executes its own compression, leader rotation and fanout. The readout uses at most $2N$ CNOT gates, has the stated depth, and needs no other qubits. The groups at different levels and the anchors are all exposed and measured in parallel. Only classical arithmetic occurs after the terminal detector round.

### Unwrap and bound the worst-case error

Write $f_j=b2^j$. Let $\varphi_j$ be the angle from the two quadratures at level $j$. For each $j$ choose the lift of $\varphi_j/f_j$ nearest the previous estimate on the circle. Equivalently, add the principal angle of $\varphi_j-f_j\widehat\theta_{j-1}$, divided by $f_j$, to $\widehat\theta_{j-1}$. The estimate is $\widehat\theta_J$.

If the coarse angle is accurate to $\pi/(8b)$ and all level angles are accurate to $\pi/8$, each update selects the correct lift. At $j\ge1$, the previous error times $f_j$ is at most $\pi/4$. Adding the present angular error gives at most $3\pi/8$, which is strictly below the lift decision boundary $\pi$. The same reasoning at $j=0$ uses the coarse guarantee. In this case the final wrapped error is the angular error at level $J$ divided by $f_J$.

If the first bad level is $j$, the previous wrapped error is at most $\pi/(4 f_j)$ and the sum of all remaining update magnitudes is at most $2\pi/f_j$. The final squared wrapped error is at most a constant times $f_j^{-2}$, and the probability of this event is at most $4\exp[-cm-cA(J-j)]$. A coarse-anchor failure pays at most 4 in circular loss. Combining these cases and using the unconditional top-level angular mean-square bound gives

```math
\sup_\theta\mathbb E_\theta[2-2\cos(\widehat\theta_J-\theta)]
\le \frac{C_1}{m f_J^2}
+\frac{C_2 e^{-cm}}{f_J^2}\sum_{l=0}^J (4e^{-cA})^l
+\frac{16}{(1+N)^4}
\le \frac{C_3}{m b^2 r^2}.
```

The geometric sum is bounded, $e^{-cm}\le C/m$, and $m b^2 r^2\le N^2$ from the occupied block budget. Rounding gives $m\ge K/(16r)$ and $r$ at least a constant times $\min(K,\exp(c_p b))$. With $K$ at least a constant times $N/b$, this proves the constructive bound. The finitely many smaller $N$ at which the packing conditions fail are covered by increasing $C$, since the loss is at most 4 and $N\min(N,b e^{c_p b})\le N^2$ for every depth.

## Depth consequences and comparison

On a full grid, $U(N,d)$ and the chosen $b$ give the matching logarithmic order in the principal result. The chosen $b$ grows as $(d+1)^D$ until order $\log N$. At depth $O((\log N)^{1/D})$, the block size can be large enough that $b e^{c_p b}\ge N$. With all-to-all gates, the block size can reach this condition at $2\log_2\log N+O_p(1)$ depth. The converse gives the same depth necessities as the pointwise Fisher bound, including the all-to-all lower bound $\log_2\log N-O_{p,C}(1)$ for risk at most $C N^{-2}$ with fixed $C$.

The dyadic frequency schedule and weighted treatment of large phase errors follow the phase-estimation method of [Higgins et al.](../references/RELATED_WORK.md#higgins2009), with robust-unwrapping precedent in [Kimmel, Low and Yoder](../references/RELATED_WORK.md#kimmel2015). Those protocols apply serial powers to a probe. Here the frequency costs are physical sensors exposed once in parallel. Raw GHZ parity loses visibility exponentially in the group size with independent terminal bit flips. Protecting each harmonic's parity inside depth-limited blocks, charging the fine and coarse sensors together, and comparing with the all-probe converse establishes the global readout-depth constraint. This derivation assumes ideal readout gates. The [layer-noise proof](layer-noise.md#counting-the-coarse-measurements) modifies the frequency, group cap and anchor visibility when all sites incur replacement errors.
