# How many exposures must remain coherent?

With at most b short exposures before each quantum reset, the optimal total slot budget for fixed confidence is of order max{1/t, 1/(b³t⁴)}.

Use the [bounded static triads](model.md) at fixed feasible positive chirality gap and fixed maximum error δ between zero and one half. During a block one may retain any finite sheltered system, interleave the slots with field-independent rotation-invariant controls and perform intermediate instruments. Start each block in an invariant state. Only classical scalar records survive its end. In particular there is no external axis or stored direction. The block capacity b is a positive integer and N is a hard total slot cap. Internal stopping is allowed. The result holds as t decreases, uniformly in b.

## Accumulation

Use k = min{b, floor(c/t)} consecutive exposures without intervening evolution. Static fields give one exact exposure of length kt. Choose c small enough for the [singlet contrast and rare-event bounds](protocol.md) on the whole allowed class. A fixed multiple of (kt)^(−4) repetitions then suffices at the chosen confidence. The slot cost is O(k^(−3)t^(−4)). The exposure time saturates at constant order once b is of order 1/t.

## Converse with instruments and stopping

Compare a fixed feasible triad and its reversal. Purify every field-independent operation, recording each classical outcome in an orthogonal register. Within a block of l available slots pad shorter branches by a bypass controlled on those registers. This is an enlargement for bounding power. Each exposure generator is now controlled and has norm at most h = 3B/2. For a common rotation g the output vector before reading the block transcript has the form

    v₀ ± t v₁(g) + r±(g),        ‖r±(g)‖ ≤ (lht)²/2.

The first derivative sums l insertions of the rotated generator between field-independent isometries. Its Haar average vanishes. The second derivative at any intermediate time has l diagonal terms and l(l−1) ordered cross terms of norm at most h² each. Taylor's integral formula proves the bound with no dimension dependence.

Each possible transcript probability is invariant under the common rotation. After projecting to a transcript, its square root is the L² norm in g. The two linearized norms coincide since the cross term integrates to zero. The reverse triangle inequality, followed by summation over outcomes, bounds the squared distance of the two square-root laws by (lht)⁴. This extends the [one-slot argument](converse.md) even when the same hidden fields persist. One can average separately at each classical history because each conditional experiment is invariant.

To handle random block endings, group complete consecutive blocks greedily into larger experiments: close a group as soon as it uses at least b slots or the run ends. Each group uses at most 2b slots and there are at most ceil(N/b) groups, padded with deterministic outputs. If b > N replace b here by N. Coherent purification inside these groups only grants extra power. Conditional transcript affinities multiply as lower bounds by summing the common prefix weights. Thus one minus total affinity is at most C N b³t⁴. The decision gap requires a positive constant. Independently, replacing slots one by one changes trace distance by at most 2ht per slot, forcing N = Ω(1/t). Together these bounds match the construction. A classical batch of reports never implements the coherent accumulation used above.

[Overview](../README.md) · [Study route](../learning/MILESTONES.md) · [Finite check](../verification/check_coherent_blocks.py)

Run `python3 -B verification/check_coherent_blocks.py` from the root.
