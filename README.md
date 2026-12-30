# Noisy Readout Depth

**How much coherent control is needed to turn an entangled sensing state into useful data when the detectors are imperfect?**

Each extra layer can spread a signal over more detectors. It can also damage the signal. Suppose every site, even an idle one, is independently replaced by the maximally mixed state with probability $q$ after each two-qubit layer. The receiver gets no fault flags. **Heisenberg scaling is possible exactly when $Nq$ stays bounded**, given sufficient readout depth. The local Fisher information can approach the ideal $N^2$ in ratio exactly when $Nq\to0$.

There are $N$ qubit sensors with signal generator $H=\frac12\sum_i Z_i$. The input state is supplied. Each terminal bit flips independently with fixed probability $0\lt p\lt1/2$. Depth counts disjoint two-qubit layers. Local gates are ideal and classical settings can be recorded.

For $K=\min(N,1/q)$, taking $1/0=\infty$, the best worst-phase local Fisher information has order $NK$. The optimal worst-case circular risk for a completely unknown phase has order $1/(NK)$. The [proof with noise after every layer](science/layer-noise.md) gives both bounds and a readout using only the exposed sensors.

| Connectivity | Depth order to attain both scales as $K$ grows |
|---|---|
| Full $D$-dimensional cubic grid, nearest neighbors | $(\log(1+K))^{1/D}$ |
| All-to-all two-qubit gates | $\log(1+\log(1+K))$ |

At $q=1/N$ there is one replacement per layer on average. Over the whole readout the expected number grows without bound. To preserve precision, compress six neighboring sensors in a Greenberger–Horne–Zeilinger (GHZ) state into one leader and reuse the five cleared sites. The circuit [computes each block parity three times](science/layer-noise.md#recycle-the-sensors-to-protect-three-parity-computations), then uses a majority vote to tolerate faults that spoil one computation.

With ideal readout gates ($q=0$), the depths for Heisenberg precision reduce to order $(\log N)^{1/D}$ on a grid and $\log\log N$ with all-to-all gates. The leading all-to-all depth coefficient is open. Full grids support the matching geometric construction. Bounded density alone supplies the converse.

## What if a few detectors are perfect?

With all-to-all gates, a perfect detector can collect a share of a GHZ phase from up to twice as many sensors per readout layer. Below the depth where noisy detection can sustain Heisenberg precision, the number of perfect sites times this collection factor must cover a constant fraction of the sensors. The condition also suffices for a single estimate on the entire phase circle.

[Tradeoff and proof](science/extension.md) · [Erasure, parity and resource checks](verification/check_extension.py)

## The information bound

For ideal gates, let $C_i$ support the transformed generator $VZ_iV^\dagger/2$. With layer noise, use the entire forward causal cone so it works for every Pauli history. At every phase and for every probe,

```math
F_C\le
\min\left\{N^2,\,
\sum_{i,j}\left[(2p)^{-\lvert C_i\cap C_j\rvert}-1\right]\right\}.
```

Independent detector noise is bounded through a more informative erasure channel. An established environmental-gauge method, evaluated for these supports, makes disjoint contributions cancel. Circuit causality then gives the depth bounds.

For ideal readout gates on a full cubic grid, the optimum phase-uniform **local** information $\mathcal F(N,d)$ satisfies the sharper frontier

```math
\log\!\left(1+\frac{\mathcal F(N,d)}N\right)
=\Theta_{p,D}\!\left(
\min\{(d+1)^D,\log(1+N)\}\right).
```

The constants are uniform in size and depth for fixed $p,D$. The exact leading coefficient of the logarithmic enhancement remains open.

With layer noise, [the grid law](science/layer-noise.md#intermediate-depths-and-necessity) holds with $\log(1+K)$ replacing the saturation term $\log(1+N)$. The same order holds for the logarithmic improvement in inverse circular risk.

## Global phase estimation

A single large GHZ probe gives repeated fringes. The [global estimator](science/global-phase-risk.md) uses single-sensor Ramsey probes to identify the coarse phase and protected GHZ groups of several sizes to refine it. All probes share one exposure and one terminal detector round. The coarse probes count toward the same sensor budget, and the readout uses no additional qubits.

For bounded $Nq$, the depth orders in the table are necessary and sufficient to obtain worst-case circular mean-square error of order $N^{-2}$. On a full grid the [global risk](science/global-phase-risk.md#risk-and-principal-result) has the same logarithmic enhancement over the product-probe order $N^{-1}$ as the local-information frontier. The all-to-all leading depth coefficient remains open.

## Read the science

Start with the [scientific reading route](science/README.md) and [exact model and statements](science/model.md).

| To understand or check | Read |
|---|---|
| Why the first noisy layer limits precision, and how later faults are tolerated | [Noise after every layer](science/layer-noise.md) |
| Why arbitrary entanglement cannot evade the bound | [Causal-support converse](science/converse.md) |
| How small readout blocks protect a large sensing phase | [Block construction](science/construction.md) |
| Integer packing, intermediate depth, and the threshold orders | [Finite-size frontier](science/frontier.md) |
| How one exposure identifies the phase over the full circle | [Global phase risk](science/global-phase-risk.md) |
| Asymmetric and nonbinary classical detector outputs | [General detectors](science/detectors.md) |
| Physical meaning, preparation cost, and counterexamples | [Interpretation and limits](science/interpretation.md) |
| Inherited methods and closest results | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Reproducible finite calculations | [Verification](verification/README.md) |

The ideal-gate construction uses GHZ sensing groups, compression within readout blocks, a leader rotation, and re-expansion before classical decoding. It needs no added qubits and at most $2N$ readout CNOT gates. Logarithmic blocks and a recorded uniform phase setting can recover $(1-o(1))N^2$ local information. The same depth orders hold for fixed informative classical detectors with nonzero output overlap.

The global decoder primitive and the general purification machinery are established prior work. A recent ideal-detector result has the same threshold exponents under different quantifiers. The [attribution account](references/RELATED_WORK.md) makes those distinctions explicit.

## Learn the argument

The [learning route](learning/README.md) uses **Tóth and Apellaniz (2014), _Quantum metrology from a quantum information science perspective_**, as its single educational anchor. The [source guide](learning/ANCHOR.md) identifies the relevant sections and translates the notation. The [bridge](learning/BRIDGE.md) explains the missing steps from GHZ sensitivity to detector reliability, causal supports, and the depth frontier.

The [30-milestone map](learning/MILESTONES.md) has two phases: **12 background milestones** assemble local estimation, circuit causality, and classical decoding; **18 narrative milestones** combine the converse and construction into the full result. Each milestone gives a central question, an understanding target, dependencies, conceptual connections, and links to the authoritative science. The map describes the project for any reader.

## Reproduce the checks

With the pinned numerical dependencies installed, run from the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The checks compare explicit small quantum circuits, detector distributions, circuit schedules, grouping calculations and a phase integral with analytical predictions and recorded outputs. They also test the first noisy layer and inject individual faults throughout a nearest-neighbor circuit, including at idle sites. General bounds and asymptotic claims rest on the written proofs. See [verification](verification/README.md) for commands, coverage and numerical tolerances.

## Scope

The optimized resource is terminal readout depth. The probe is supplied. Preparation, sensing decoherence and correlated gate faults lie outside these results. There is one terminal measurement round, independent detector noise, and bounded gate fan-in. The local result measures Fisher information. The global result measures circular loss and resolves the aliases by using multiple frequencies with independent symmetric bit flips. These assumptions are illustrated by explicit [counterexamples and resource comparisons](science/interpretation.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
