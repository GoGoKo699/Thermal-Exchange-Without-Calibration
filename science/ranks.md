# The finite collision and its optimal permutation

[Overview](../README.md) · [Science guide](README.md) · [Next](window.md)

Each bank has n independent spins. The higher excitation probability is p and the lower one q, with $`0\lt q\lt p\lt 1`$. A hidden sign chooses whether the left or right bank is hotter. Measure both excitation counts immediately before and after a single joint unitary commuting with total number. The first measurement is for scoring alone. Success means a decrease of at least the positive integer d in the hot count. Maximize the smaller success probability over the two signs. Random mixtures of allowed unitaries are permitted.

## A rank formula

Within the shell of total excitation h, order the D basis states by increasing left count k, repeated with multiplicity


```math
g_k=\binom nk\binom n{h-k},\qquad D=\binom{2n}h.
```


For left hot, a microstate at k has conditional weight proportional to $`e^{\theta k}`$, with $`\theta=\ln[p(1-q)/(q(1-p))]>0`$. The right-hot list is its reversal. Write $`T_h(r)`$ for the mass of the largest r ranks under left hot, linearly interpolated at fractional r. Define


```math
W=\max_a\sum_{k=a}^{a+d-1}g_k,\qquad
R=\min(D/2,D-W).
```


**The optimum is the average of $`T_h(R)`$ over the unconditioned total h.** This distribution is the same for either sign. If the hotter side were supplied, the optimum would instead average $`T_h(D-W)`$.

## Two independent ceilings

The transition matrix of a unitary in each shell is doubly stochastic. The two-time measurement probabilities agree with the resulting classical transitions, since the initial state is diagonal and uniform inside each pair of count subspaces. Birkhoff's theorem lets us optimize any linear score over permutations, each physically realizable here.

For a fixed direction choose a maximizing d-window. Successful downward transitions starting below or inside it must land strictly below it, using at most that many targets. Those starting above it occupy at most the remaining upper ranks. Thus at most $`D-W`$ input ranks can win. Taking the heaviest ones gives the first bound.

For an unknown side the worse score cannot beat the equally weighted mean. Each transition can win in at most one direction, so the average score is at most the success probability of a sign guess from the input microstate. Opposite monotone likelihoods give exactly $`T_h(D/2)`$ for this bound, including half the central tie mass. Both bounds hold in every shell for the average.

## Packing the winning ranks

Let the sorted counts be $`k_1,\ldots,k_D`$. For $`i\le D-W`$ we have $`k_{i+W}-k_i\ge d`$, otherwise W would be too small by at least one. For the informed left-hot problem map the last $`D-W`$ ranks to the first $`D-W`$ in order. A bijection on the remaining ranks completes the permutation even if the two lists overlap.

For the uninformed problem with integer R, exchange the first R and last R ranks in order, keeping all others fixed. Each exchanged pair differs by at least d since $`D-R\ge W`$. This attains the stated value for both orientations.

For half-integer R write $`D=2m+1`$, so $`W\le m`$. The shell has integer center $`h/2`$ by reflection symmetry. The extreme low rank, middle rank and extreme high rank have consecutive gaps at least d. Indeed each spans m rank steps and $`m\ge W`$. Cycle the three with either orientation chosen fairly. In the remaining list the largest d-window has size at most $`m-1`$. To check the only delicate case $`W=m`$, observe that every maximizing window contains the center. The positive multiplicities are symmetric and strictly increase toward the center by the binomial ratio, so shifting a window missing it inward strictly improves the sum. Removing the central rank reduces every maximum. Pair the remaining two halves as before. The extremes always win in their favored direction, and the middle rank wins half the time for each sign.

One common coin can choose the orientation in every odd shell. This realizes a fixed distribution over energy-conserving permutations for all p and q. The result concerns physical attainability, with unrestricted complexity inside each shell.

[Sources and comparisons](../references/README.md)
