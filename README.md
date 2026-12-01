# A residually finite free-product obstruction to the L2-Hall property

[![Exact diagnostic](https://github.com/DannyExperiments/residually-finite-hall-counterexample/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/residually-finite-hall-counterexample/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/residually-finite-hall-counterexample/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/residually-finite-hall-counterexample/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/residually-finite-hall-counterexample/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/residually-finite-hall-counterexample/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/residually-finite-hall-counterexample/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/residually-finite-hall-counterexample/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24722136-blue)](https://doi.org/10.5281/zenodo.24722136)

The free product of the finitely generated residually finite L²-Hall groups BS(1,2) and Z fails the L²-Hall property. A rank-three free subgroup factors through a rank-two free subgroup inside every finite-index overgroup. The same example disproves Fisher–Morales Conjecture 4.11 on graphs of free groups with cyclic edge groups.

[Paper (PDF)](paper/main.pdf) · [Full proof](proof/PROOF.md) · [Original question](https://doi.org/10.1112/S0010437X25007444) · [Literature audit](audits/LITERATURE.md)

## Explore the proof

![Illustrated proof example](figures/guide.gif)

The green edges lift the b-loop and the orange loops lift s. Choosing one green edge as a spanning tree leaves three generators. Every finite-index overgroup of this subgroup also contains the rank-two rose downstairs.

[Open the interactive guide offline](figures/guide.html).

## Prior work and verification

Fisher–Morales prove closure for subgroup-separable factors and exhibit failure outside the residually finite setting. Moldavanskii supplies the odd-order obstruction for finite quotients of the Baumslag–Solitar factor.

This private candidate has been reviewed internally. The local Lean check covers the general action lemma that fixing the square and an odd power forces the generator to fix the specified point. [Reproduction instructions](REPRODUCIBILITY.md) · [Evidence matrix](CLAIMS_EVIDENCE_MATRIX.md)
