# Heat exchange without knowing the hotter side

**How likely is one collision to transfer a requested amount of heat in the right direction?** For two equal banks of thermal spins, the optimal rule needs neither temperature nor a label for the hot bank. It exchanges carefully chosen ranks inside each energy shell. A fair orientation coin handles odd shells.

The optimal probability has two regimes. Small requests cost only the uncertainty in identifying the hotter side. Large requests encounter a second limit, the number of output states far enough away in energy. For instance, if each bank's equilibrium count has standard deviation σ and the two means nearly coincide, the change occurs around 0.954σ transferred quanta.

The banks have the same unit energy gap. We allow a joint energy-conserving unitary chosen before the collision, with classical randomization. No external work store or feedback from the energy measurements is available.

## Where to start

1. [The finite collision and its optimal permutation](science/ranks.md)
2. [The Gaussian change of regime](science/window.md)

[Scientific account](science/README.md) · [30 milestones and source bridge](learning/README.md) · [Related work and bibliography](references/README.md)

Run `python3 verification/check.py` at the repository root. The [verification guide](verification/README.md) describes the finite calculation and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
