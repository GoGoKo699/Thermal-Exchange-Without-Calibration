# Learning path for heat exchange without knowing the hotter side

M. Campisi, P. Hänggi and P. Talkner, [Colloquium on quantum fluctuation relations](https://arxiv.org/pdf/1012.2268), Section V, especially Figure 5 and the exchange measurement setup.

The first ten steps specify the experiment. The remaining twenty move from an exact finite matching to the physical meaning of its normal limit.

Each step builds on the preceding one unless it names a different starting point. The linked page gives the scientific argument behind each goal.

## Background

**M01 · What is an excitation?** Translate unit energy into a binary label. [Source](../references/README.md#educational-source)

**M02 · Where does temperature enter?** Relate the Gibbs probability to the excited population. [Source](../references/README.md#educational-source)

**M03 · What is a microstate?** Count basis strings at a fixed excitation number. [Source](../references/README.md#educational-source)

**M04 · What is measured twice?** Identify the initial and final local energies. [Source](../references/README.md#educational-source)

**M05 · What is conserved?** Fix the total count during the collision. [Source](../references/README.md#educational-source)

**M06 · How does heat acquire a sign?** Relate the decreases and increases of the two banks. [Source](../references/README.md#educational-source)

**M07 · What would feedback add?** Distinguish a scoring record from a control input. [Source](../references/README.md#educational-source)

**M08 · What does the hot label change?** Reverse the local probabilities without changing the total distribution. [Source](../references/README.md#educational-source)

**M09 · How is success defined?** Separate an event probability from mean heat. [Source](../references/README.md#educational-source)

**M10 · Why consider the worse orientation?** Specify the single physical operation used in both experiments. [Source](../references/README.md#educational-source)

## The argument

**M11 · What is a shell?** Count the states available at total excitation h. [Derivation](../science/ranks.md)

**M12 · Why are weights ordered?** Compute the ratio on moving one excitation left. [Derivation](../science/ranks.md)

**M13 · Which classical matrix describes a unitary?** Verify both sets of unit sums. [Derivation](../science/ranks.md)

**M14 · Why optimize over permutations?** Apply convex decomposition to a linear average. [Derivation](../science/ranks.md)

**M15 · Which inputs compete for scarce outputs?** Find the largest narrow count window. [Derivation](../science/ranks.md)

**M16 · What bounds one direction?** Match ranks below a window to possible destinations. [Derivation](../science/ranks.md)

**M17 · Why does knowing the sign help?** Compare input order with output assignment. [Derivation](../science/ranks.md)

**M18 · What is the second bound?** Read a sign guess from a transition. [Derivation](../science/ranks.md)

**M19 · Why use half the ranks?** Resolve a likelihood tie at the median. [Derivation](../science/ranks.md)

**M20 · How does the gap follow?** Count distinct ranks in a forbidden short interval. [Derivation](../science/ranks.md)

**M21 · Which two lists should be exchanged?** Verify their lengths and rank spacing. [Derivation](../science/ranks.md)

**M22 · What if one rank is left over?** Follow the middle label around a three-cycle. [Derivation](../science/ranks.md)

**M23 · How is fairness enforced?** Average the two cycle orientations. [Derivation](../science/ranks.md)

**M24 · What does the exact solution cost?** Distinguish lack of calibration from efficient gate synthesis. [Derivation](../science/ranks.md)

**M25 · Which random law counts the ranks?** Derive the hypergeometric variance. [Derivation](../science/window.md)

**M26 · Why center the widest window?** Use the strict increase of multiplicities toward the middle. [Derivation](../science/window.md)

**M27 · What changes the Gaussian mean?** Apply the thermal likelihood tilt to the normalized count. [Derivation](../science/window.md)

**M28 · Where is the change point?** Equate the available tail fraction to one half. [Derivation](../science/window.md)

**M29 · Why does direct swap lose?** Compare the count difference with the assigned gap. [Derivation](../science/window.md)

**M30 · What survives in the limit?** Explain when temperature labels cease to improve the optimal probability. [Derivation](../science/window.md)

## From the source to the result

The exchange protocol in the review records each body's energy change. In these units a decrease of one corresponds to moving one excitation. Try the shell with two spins per side and two total excitations. Its ordered counts are 0, 1, 1, 1, 1, 2. For a one-quantum request the four equal middle labels force the two-rank limit in either direction. Pairing opposite extremes alone uses only one rank per direction.

[Overview](../README.md) · [Scientific account](../science/README.md) · [Finite calculation](../verification/README.md)
