# The Aharoni–Berger rainbow matching conjecture for seven matchings

[Lide Su](https://orcid.org/0009-0009-5473-4222) · Xinjiang University · Preprint v1.0 · 20 December 2026

[Read the paper](AB7.pdf) · [LaTeX](AB7.tex) · [Download the verification supplement](AB7-Verification.zip) · [Version DOI](https://doi.org/10.5281/zenodo.25450205)

Any seven matchings of size at least eight in a bipartite multigraph have a full rainbow matching. The bound is sharp. The proof uses a mixed six-colour result to constrain the possible neighbourhoods of a counterexample. Two six-colour checks then reduce the seven-colour calculation to an 11 × 8 board. The result leaves the conjecture for arbitrary family sizes unresolved.

## Check the evidence

Unpack `AB7-Verification.zip` in an empty directory. Run the following commands there with Python 3.10 or later, using the standard library and leaving assertions enabled.

```
python -B audit.py
python -B replay_e12.py --negative
```

The first check reconstructs the 20,780 mark patterns and 308 orbits, verifies the proof manifests, and tests three sharpness examples. The second decodes a complete raw certificate and also tests the rejection of five corrupt inputs. See Section 6 of the paper and the supplement README for the byte format, the single-root Lean build, and the full rebuild procedure.

* [Root inventory](roots.csv) links each selected stream to a Lean source and a log.
* [Portable build checks](portable.csv) record the 38 streams regenerated using scalar filtering.
* [Formal statements](PaperResults.lean) and [axiom dependencies](PaperResults.log) give the precise scope of the results.
* [Python verifier](replay_e12.py) and [Lean example](ExampleE12.lean) give two ways to check E12 using the files in the supplement.

The 308 selected certificates account for 779,493,201 nodes. The full Lean result relies on staged builds and native evaluation via `Lean.ofReduceBool`. This release includes a new source build of the E12 exclusion and a mixed-size obstruction. A clean rebuild of the entire 308-root proof remains outstanding.

## Attribution and reuse

Lide Su selected the problem, contributed to the mathematical arguments and the analysis of results, identified relevant literature and tools, and provided the computing environment. OpenAI Codex assisted with proof ideas and derivations, search optimization, Lean formalization, evidence checks, literature comparison and manuscript preparation.

© 2026 Lide Su. The paper, LaTeX and original explanatory text are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original software and machine-readable verification materials are distributed under [MIT](LICENSE) to the extent copyright applies. Third-party terms remain in force.

Please cite the [versioned preprint](https://doi.org/10.5281/zenodo.25450205). See [CITATION.cff](CITATION.cff) and the [file checksums](SHA256SUMS.txt).
