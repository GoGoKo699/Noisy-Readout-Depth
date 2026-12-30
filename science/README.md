# The science of noisy readout depth

Entanglement can make a phase change accumulate across many sensors, but this does not ensure that an imperfect apparatus can read the phase out. This project asks how much coherent control is needed **after sensing and before detection** to retain that sensitivity.

The answer has two parts. An upper bound applies to every input state and every allowed readout circuit. A block construction attains the resulting depth orders without additional qubits. The useful resource is the number of outputs reached by an initially local phase generator, together with the overlap between those causal supports.

## Reading route

| Scientific question | Authoritative account |
|---|---|
| What is optimized, and what does the result say? | [Model and principal statements](model.md) |
| Why does independent detector noise limit every probe? | [Causal-support converse](converse.md) |
| How can small readout blocks protect a large sensing phase? | [Block readout construction](construction.md) |
| How much information is available at each depth? | [Finite-size precision frontier](frontier.md) |
| How can one exposure identify an arbitrary phase? | [Global phase risk](global-phase-risk.md) |
| How much noise can the readout circuit tolerate, including idles? | [Noise after every layer](layer-noise.md) |
| Does the local-information result extend beyond symmetric bit flips? | [General classical detectors](detectors.md) |
| What are the physical meaning and necessary boundaries? | [Interpretation and limits](interpretation.md) |
| Which ingredients are inherited, and which comparison is being made? | [Related work](../references/RELATED_WORK.md) |
| Which finite statements have been checked computationally? | [Verification](../verification/README.md) |

The proofs form a short dependency structure. The detector-to-erasure comparison and an environmental gauge give the support-intersection bound. Circuit causality turns it into architecture-dependent upper bounds. The block construction, its decoding error, and an explicit packing argument give the lower bounds. These meet in the logarithmic-order lattice frontier and the optimal orders of depth for Heisenberg-scale local Fisher information. The global result combines the information bound with a periodic risk argument, and the decoder with coarse Ramsey anchors and protected harmonics.

Throughout, the physical generator is a sum of single-qubit Pauli operators, detector errors are independent, and only one terminal measurement round is allowed. T1–T5 use ideal readout gates. T6 adds unflagged depolarization after each layer. It combines a first-layer information bound with three copies of the parity computation on recycled sensors. The global analysis counts all sensors used for phase identification within one exposure. Probe preparation remains a separate resource. The [model](model.md) fixes these qualifications before any asymptotic statement.

## [How many perfect detectors replace a layer of readout?](extension.md)

At all-to-all readout depths with 2^d below a sufficiently small multiple of log N, Heisenberg precision for local information and global circular risk is equivalent to s·2^d covering a constant fraction of N sensors.
