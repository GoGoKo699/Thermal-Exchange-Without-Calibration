# The Gaussian change of regime

[Overview](../README.md) · [Science guide](README.md) · [Finite test](../verification/README.md)

Suppose $`p_n,q_n\to r`$ in (0,1). Write $`\sigma_n=\sqrt{nr(1-r)}`$. Take


```math
\frac{n(p_n-q_n)}{\sqrt2\,\sigma_n}\to b,\qquad
\frac{d_n}{\sigma_n}\to x,
```


with finite nonnegative b and x. Let Φ be the standard normal distribution function. Put


```math
u=2\Phi(-x/\sqrt2),\qquad
a=\min(1/2,u).
```


The [optimal collision](ranks.md) succeeds in the limit with probability


```math
\Phi\!\left(b+\Phi^{-1}(a)\right).
```


An informed receiver replaces a by u, with the continuous extension at one. The change occurs at $`x=\sqrt2\,\Phi^{-1}(3/4)`$. Below it the uninformed collision succeeds with the sign-classification probability $`\Phi(b)`$. Above it, knowledge of the hot side has vanishing asymptotic value.

## Why the shell width is smaller than the bank width

The random total obeys $`h/(2n)\to r`$ in probability. Along every deterministic sequence with that limit the uniform microstate count k is hypergeometric, drawing n positions among 2n with h excited. Hence


```math
Z=\frac{k-h/2}{\sigma_n/\sqrt2}
```


converges to a standard normal. Explicitly the variance of k is $`n(h/2n)(1-h/2n)n/(2n-1)`$. Stirling expansion of the two binomials on bounded Z gives the normal density times the lattice spacing, and the variance bounds the tails. By symmetry and unimodality the largest window is centered up to one lattice step. Thus $`1-W/D\to u`$, including x zero.

The left-hot conditional law tilts Z by $`\theta_n\sigma_n/\sqrt2\to b`$. The hypergeometric bounded-sampling concentration bound gives a uniform Gaussian tail for Z. One can expose the first n draws sequentially and apply Azuma's inequality to the conditional expectation of k, whose increments have absolute value at most one. Exponential weights at bounded tilts are therefore uniformly integrable. The tilted law tends to the unit-variance normal of mean b. The threshold for the largest fraction a of the *uniform* ranks is $`-\Phi^{-1}(a)`$ in Z units. Its boundary carries vanishing mass in both laws. This proves the formula, with the entire mass included for the informed limit at x zero. Since the argument applies to every convergent typical sequence and scores are bounded, averaging over h gives the same limit.

## A comparison with direct swap

Swapping the two banks succeeds if their initial count difference in the hot direction reaches d. The independent-binomial central limit theorem gives $`\Phi(b-x/\sqrt2)`$. For any fixed positive x below the change point this is strictly worse. Maximizing a tail can require moving the central ranks much farther than a direct swap would.

[Sources and comparisons](../references/README.md)
