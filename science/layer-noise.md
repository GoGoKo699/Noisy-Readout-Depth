# How much noise can the readout circuit tolerate?

Every extra layer gives a phase signal more room to spread. It also exposes the whole array to another round of faults. On a line, the number of such rounds must grow even if the detector quality stays fixed. Can the readout still reach the Heisenberg scale when the expected **total** number of faults diverges?

Yes. The first few layers need particular protection. After them, three independent computations of the same block parity are enough to avoid a depth penalty in the threshold on the noise rate.

## Model and result

Use the [supplied probe, one exposure and terminal detectors](model.md) with fixed independent flip probability $0\lt p\lt1/2$. After **each executed two-qubit layer**, including the last, apply the following channel independently to every site, including idle sites.

```math
\mathcal D_q(\rho)=(1-q)\rho+
q\,\mathrm{Tr}(\rho)\,I/2.
```

There are no noise flags. The known replacement probability $q\in[0,1]$ may depend on $N$. Local rotations remain ideal and free. A depth-zero experiment incurs no layer noise. Preparation and the exposure itself remain ideal. The only available qubits are the $N$ sensors. All estimates count the full array, including unused sites.

Write $\mathcal F_q(N,d)$ for the best worst-phase local information under depth budget $d$, and $R_q^\star(N,d)$ for the [minimax circular risk](global-phase-risk.md#risk-and-principal-result). The two optimizations may use different probes. Define

```math
K=\min\{N,1/q\},\qquad 1/0=\infty.
```

**Theorem.** At sufficient depth, uniformly in $q$,

```math
\mathcal F_q=\Theta(NK),\qquad
R_q^\star=\Theta(1/(NK)).
```

The upper limit on information and the lower limit on risk hold at every depth. The depth orders below are sufficient with suitable constant factors and necessary as $K$ grows. Constants may depend on $p$ and the fixed spatial dimension $D$.

| Architecture | Depth order for both optima |
|---|---|
| Full cubic grid, nearest neighbors | $(\log(1+K))^{1/D}$ |
| All-to-all disjoint pairs | $\log(1+\log(1+K))$ |

On the grid both $\log(1+\mathcal F_q/N)$ and $\log(1+1/(N R_q^\star))$ have order

```math
\min\{(d+1)^D,\log(1+K)\}.
```

Thus Heisenberg scaling requires and permits **bounded** $Nq$. Recovering *all* the ideal local information in the limit requires and permits **vanishing** $Nq$. Here and below sufficiency assumes the indicated depth budget. At $q=c/N$ for a fixed positive $c$, a circuit using $t$ layers experiences $ct$ replacements in expectation. Requiring every site to remain intact through all $t$ layers would miss the achievable scaling.

## Why a single layer limits every probe

First, condition on the entire history of Pauli errors in the random-unitary representation of the channel. Each history gives an ideal circuit of the same depth with additional local gates. The histories have phase-independent probabilities. Revealing them can only increase information, so the [causal-support bound](converse.md) still applies. This argument retains the depth constraint alone.

To see the additional cost of $q\gt0$, keep the first noisy layer and give the receiver its whole quantum output. Later processing cannot increase its quantum Fisher information. The layer partitions the input into disjoint pairs and idle singletons. Absorb any preceding local gates into the unitary $U$ of each part. Its transformed generator is

```math
h=U\left(\sum_{i\text{ in part}} Z_i/2\right)U^\dagger
=\sum_{P\ne I}c_P P.
```

Here $P$ runs over Hermitian Pauli strings. There are at most 15 terms, with real coefficients and $\sum_P c_P^2\le 1$ by normalized trace orthogonality and $\lVert h\rVert \le 1$.

### An environmental representation with single-site errors

Let $W$ be the isometry for this part's noise, with Kraus operators $\sqrt{w_a}P_a$ and orthonormal environment labels $a$. The single-site probabilities are $1-3q/4$ for the identity and $q/4$ each for $X,Y,Z$. On pairs they multiply. Operators on the environment below act as identity on the receiver.

For each $P$ choose two commuting strings whose product is $P$. For a one-site term choose identity and $P$. For $P=A\otimes B$ with both factors nontrivial choose $A\otimes I$ and $I\otimes B$. Each label has probability at least $q/16$. This split avoids placing a term of weight two entirely on a double-error event.

On the two chosen labels $a,b$, let $G_P$ have only the two symmetric off-diagonal entries $c_P/(2\sqrt{w_a w_b})$. Direct multiplication gives

```math
\begin{aligned}
W^\dagger G_P W &= c_P P,\\
\|G_P W\|^2
&=\frac{c_P^2}{4}(1/w_a+1/w_b)\\
&\le 8c_P^2/q.
\end{aligned}
```

For $G=\sum_P G_P$, the triangle and Cauchy–Schwarz inequalities give $\lVert GW\rVert ^2\le120/q$. The derivative residual $L=GW-Wh$ therefore satisfies

```math
\begin{aligned}
W^\dagger L&=0,\\
L^\dagger L&=W^\dagger G^2 W-h^2
\ \le\ (120/q) I.
\end{aligned}
```

This is a [channel-extension argument](../references/RELATED_WORK.md#noise-between-layers). The environment operation changes a purification only.

### Keeping the ideal ceiling in the bound

Write $W_{\mathrm{all}}$ for the tensor product of the part isometries and $H'$ for the sum of the transformed generators. Purify the input with an inaccessible reference. At a phase $\theta_0$, differentiate after rotating the environments by $\exp(i s(\theta-\theta_0)\sum G)$ with $0\le s\le1$. Suppressing the input vector, the derivative divided by $i$ is

```math
s\sum_j L_j^{\mathrm{ins}}
-(1-s) W_{\mathrm{all}} H'.
```

The insertion at part $j$ uses $L$ there and $W$ elsewhere. The zero overlap above kills every cross term between distinct insertions and with the last term, even for entangled inputs. Bound the pure-state information by four times the squared derivative norm. There are at most $N$ parts and $\lVert H'\rVert =N/2$. Hence

```math
F_C\le (1-s)^2N^2+s^2\,480N/q.
```

Minimizing this quadratic gives the positive-depth bound

```math
F_C\le\frac{N^2}{1+Nq/480}.
```

A setting with no two-qubit layers has $F_C\le N[(2p)^{-1}-1]$ by the support bound. Retaining a random setting averages conditional information, so the maximum of the two bounds suffices. At $q=0$ use the spectral ceiling directly. This proves the universal $O(NK)$ bound and the necessary condition for a limiting fraction of one. The [periodic score inequality](global-phase-risk.md#a-periodic-information-converse) turns any pointwise bound $U$ into a risk lower bound $1/[4(1+U)]$.

## Recycle the sensors to protect three parity computations

A cell contains six adjacent sensors, labeled 0 through 5. A block consists of $b$ cells. A group contains $k$ blocks in one GHZ state. All $6bk$ sensors contribute to the signal frequency $f=6bk$. Apply a known quadrature offset $\phi$ before the readout circuit. Start by tracking the ideal circuit.

1. **Compress within each cell.** Use CNOTs from 4 to 5, 3 to 4, 2 to 3, 1 to 2 and 0 to 1, in that order. Each GHZ branch keeps its label at site 0 and clears five sites. Apply a Hadamard to site 0. Across the group, the resulting computational labels have parity mean $\cos(f\theta+\phi)$ by the [GHZ parity calculation](construction.md#1-compress-each-block-without-losing-the-group-phase).
2. **Create three copies of each basis label.** Apply CNOTs from 0 to 1 and then 1 to 2. The first seven two-qubit layers are now complete. These copies can be entangled. Nothing has been measured.
3. **Gather and repeat the parity.** For each $j=0,1,2$, the sites at position $j$ in the block form one set of data wires. Use a fanout tree in reverse order, directing the CNOTs toward its root, to collect their XOR at that root. Keep all other data wires. Copy the root bit to position $j+3$ in its cell, then fan out along the tree on the corresponding $b$ target wires. The data and target wires together form one lane.
4. **Decode.** Majority-decode the $b$ target reports in each lane with independent fair ties. Take the majority of the three decisions. Multiply the resulting block signs over the group.

### Depth and geometry

With all-to-all gates the three lanes run simultaneously. A doubling tree gives total depth $t\le8+2\lceil\log_2 b\rceil$.

On a full grid put the six sites along the first coordinate. Arrange $b=\ell^D$ cells in a rectangle of length $6\ell$ and all other sides $\ell$. A fanout along successive coordinate directions takes $D(\ell-1)$ logical layers by the [cube schedule](construction.md#5-depth-and-gate-count). Corresponding sites in adjacent cells are at most six physical steps apart. At most five SWAPs, one CNOT and the reverse SWAPs implement a logical CNOT. Paths for disjoint matched cell pairs stay in their respective pairs. The within-cell root copy takes at most five physical layers. Scheduling the lanes successively gives

```math
t\le7+3[22D(\ell-1)+5].
```

Both schedules use $O_D(b)$ two-qubit gates per block and linear classical work. A SWAP is an allowed two-qubit gate. Idle wires incur the same per-layer noise as active ones.

### Why the majority still works

All readout gates after the known offset are Clifford gates. Conjugating a Pauli by any remaining gate therefore returns a Pauli up to phase. Each fixed Pauli history propagates to an output Pauli, so its only effect on the terminal basis distribution is a fixed bit mask independent of the ideal labels. In particular this covers faults **before** the Hadamard. Each lane ideally repeats the same block parity. Complementing that parity complements the decoded decision in distribution, including fair ties. Thus each block imposes a binary symmetric error independent of the ideal labels. Errors from distinct blocks are independent because the circuit and noise histories separate by block.

Charge every fault during the first seven layers as a possible failure. The probability is at most $42bq$. A single flip after the first copying gate can propagate to two lanes. The three computations become independent conditional on a clean start and the ideal labels only **after** copying.

From then on, follow each wire through the deterministic SWAP permutations. The physical space-time locations split into three disjoint sets, one per lane. Only wires in the same lane interact by CNOT. Each lane has at most $2bt$ opportunities for a Pauli fault, including the time spent waiting for other lanes. The independent terminal reports add a [repetition error](construction.md#2-majority-decoding-for-every-block-size) at most $e^{-c_p b}/2$ in a fault-free lane, where $c_p=-\log(2\sqrt{p(1-p)})$. Given a clean start, an incorrect block decision requires at least two lanes to fail. A union bound over the three lane pairs yields

```math
\epsilon_b\le42bq+
3(2btq+e^{-c_pb}/2)^2.
```

For any fixed $B$ and $b\le B\log(1+K)$ we have $t=O_D(b)$ and $qb^3$ uniformly bounded, since $q\le1/K$. Hence $q^2 b^4=O(qb)$ and

```math
\epsilon_b\le C_{p,D,B}(qb+e^{-2c_p b}).
```

The square in the first bound removes the factor of depth from the leading contribution of faults. The linear term retains the full cost of the vulnerable initial layers.

## Attainment at every noise scale

Here $K$ measures the effective group size. The [ideal-gate packing proof](global-phase-risk.md) uses that letter for its block count. We call the available block count $M$ below.

For growing $K$ choose $b$ between $B_0\log(1+K)$ and $2^D B_0\log(1+K)$, where $2c_p B_0\gt1$. Round the cell side up on a grid, or round the block size up with all-to-all gates. Then $\epsilon_b\le Cb/K$. The [parity likelihood](construction.md#3-exact-parity-likelihood-and-information) applies because the independent block errors only multiply the fringe contrast. By the product bound $v\ge1-2k\epsilon_b$, a group of up to $\lfloor aK/b\rfloor$ blocks has visibility $v=(1-2\epsilon_b)^k\ge3/4$ for sufficiently small fixed $a\gt0$.

A grid of side $L$ accommodates $\lfloor L/(6\ell)\rfloor\lfloor L/\ell\rfloor^{D-1}$ complete blocks. All-to-all uses $\lfloor N/(6b)\rfloor$. Both cover a fraction tending to one, and using only half the region still leaves order $N/b$ blocks. The local experiment groups the blocks up to the cap, with at most one smaller group. Each full group gives information of order $K^2$ using [two labeled settings](construction.md#two-settings). Taking $a$ small ensures order $N/K$ full groups. This attains order $NK$.

If $Nq\to0$, then $K=N$ eventually. Use all complete blocks in a single GHZ group. Their summed error is bounded by a constant times

```math
Nq+(N/b)e^{-2c_p b}=o(1).
```

Consequently $v\to1$ and $f/N\to1$. The [uniform recorded phase](construction.md#uniformly-random-phase) gives $F_C/f^2=1-\sqrt{1-v^2}$ for the parity statistic, proving full local recovery in the limit.

### Counting the coarse measurements

Use the [one-exposure unwrapping proof](global-phase-risk.md#how-one-experiment-resolves-the-fringes) with base frequency $6b$. Reserve half the array for coarse single-sensor Ramsey measurements, taking a slab along the first coordinate on the grid. Their visibility after idling through $t$ layers is exactly $(1-2p)(1-q)^t$. Since $tq=O(b/K)$, this is at least $(1-2p)/2$ for sufficiently large $K$. The quadrature concentration bound therefore gives an initial error below $\pi/(48b)$ except with probability $O(N^{-4})$ using $O_p(b^2\log(1+N))=o(N)$ sensors.

Let $M$ count available blocks in the remaining region. Choose a power of two $r=2^J$ up to the group cap and $M/[16(A+1)]$, as large as possible. Take $m=\lfloor M/(8r)\rfloor$. At level $j$ use $m+A(J-j)$ groups per quadrature, each containing $2^j$ blocks. The constant integer $A$ is chosen as in the unwrapping proof using the visibility floor $3/4$. The total number of blocks is at most $4mr+4Ar\le M$. The frequency doubles at each step, and each pair of quadratures has equal visibility. The error bound there now reads

```math
R_q^\star\le
\frac{C}{m(6br)^2}+O(N^{-4}).
```

Since $r$ has order $K/b$ and $m$ has order $M/r$, this is $O(1/(NK))$. All layers, including those on which the coarse sensors wait, are counted. For bounded $K$, depth-zero single-sensor Ramsey probes suffice for both orders by the same two-quadrature angle bound at frequency one.

### Intermediate depths and necessity

On the grid choose the largest cell side allowed by the displayed sufficient depth and cap it at the preceding rounded side. For sufficiently large $d,K$, $b$ then has order $\min((d+1)^D,\log(1+K))$. Replace the group cap in both proofs by

```math
\left\lfloor a\min\{K/b,e^{2c_p b}\}\right\rfloor.
```

The block error bound gives the same visibility floor. Both the attainable information and the attainable inverse risk are at least a constant times $N\min(K,b e^{2c_p b})$. Bounded depth or bounded $K$ uses product Ramsey probes. Taking logarithms and combining the two converse bounds proves the full grid claim, including necessity of its threshold depth.

For all-to-all gates the [support bound](converse.md#all-to-all-layers) requires $d\ge\log_2\log K-O_p(1)$ to attain either optimum for growing $K$. The construction uses $2\log_2\log K+O_p(1)$ layers. The leading coefficient remains open. So do the exact optimal constants for $Nq$ approaching a positive limit. The proof depends on independent one-site replacements and fixed informative terminal detectors. Correlated faults across lanes would require a different reliability argument.

[Physical interpretation](interpretation.md) · [Related work](../references/RELATED_WORK.md#noise-between-layers) · [Finite checks](../verification/README.md)
