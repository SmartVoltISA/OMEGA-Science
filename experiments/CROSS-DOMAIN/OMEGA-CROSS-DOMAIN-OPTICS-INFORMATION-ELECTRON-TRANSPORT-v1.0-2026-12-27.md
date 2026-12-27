# Ω Cross-Domain Test v1.0 — Optics, Information, and Electron Transport

Date: 2026-12-27  
Status: exploratory computational benchmark; not experimental laboratory validation.

## Research question

Do the structural mechanisms explored in Ω-RD (multiple paths, phase/sign-dependent reinforcement and cancellation, redundancy, perturbation response, and robustness under failure) also appear in established physical and information models?

We tested three domains with mathematically related but physically distinct models:

1. Optical dispersion and coherent coupled-waveguide propagation.
2. Noisy information transmission over parallel channels.
3. Single-electron propagation in a tight-binding network.

The purpose is to test transferability of the mathematical description, not to claim that light, information, and electrons are the same physical object.

## 1. Prism: spectral components and geometry

An illustrative Cauchy dispersion approximation was used:

n(λ) = 1.5046 + 0.00420 / λ_um²

for a 60-degree prism, at minimum deviation:

δ(λ) = 2 asin[n(λ) sin(30°)] − 60°.

Across 400–700 nm, the calculated minimum-deviation angle changes from approximately 39.89° to 38.33° (about 1.56°). This is a wavelength-to-direction mapping. The prism does not create a new wave for every angle: the incoming field already contains spectral components; wavelength-dependent refraction separates their propagation directions.

This supports a useful Ω-Light representation in which each spectral component has frequency/wavelength, amplitude or intensity, phase, polarization, direction, and temporal envelope. The spectrum is continuous in general, not limited to seven named colours.

## 2. Optical network: coupled modes and path interference

A six-channel coupled-mode graph was simulated. Its two routes from source to target were:

- 0 → 1 → 2 → 5
- 0 → 3 → 4 → 5

The propagation equation was the Hermitian coupled-mode form:

i da/dz = H a

where H contains channel propagation offsets and complex coupling coefficients. Propagation used exact eigendecomposition of H, preserving total norm in the lossless model.

Across 450, 550, and 650 nm and 100 noise/disorder trials per wavelength, the mean time-averaged target power fraction was approximately:

- two routes intact: 0.297
- one route removed: 0.159
- both routes removed: 0

A relative phase was also placed around the two-route loop. In the ideal symmetric, lossless six-node model, maximum target probability was approximately 0.750 at phase 0, 0.380 at π/2, and 0 at π. This is a deliberately symmetric model showing constructive/destructive interference; exact cancellation is not expected generically in real devices.

Important: this coupled-waveguide network is not a full electromagnetic Maxwell solver and is not a model of a prism itself. The prism calculation and coupled-mode network are separate tests.

## 3. Information: parallel noisy channels

A binary symmetric channel model was used. Each of five independent parallel channels transmitted a copy of the same bit with independent bit-error probability p = 0.10. The receiver used majority decoding; ties were broken randomly. We tested channel erasures.

With all five channels alive, measured decoded BER was approximately 0.0085. With one or two erased channels (four or three channels remaining), BER was approximately 0.028. With only two or one channel remaining, BER returned to approximately 0.10.

The simulation used 300,000 bits per condition. This demonstrates the value and cost of redundancy under independent channel errors and erasures. It is a repetition-code toy model, not an optimized communication code; it uses additional channel resources.

## 4. Electron: tight-binding network

A single-particle tight-binding Hamiltonian was used:

H_ij = ε_i δ_ij − t_ij

with Hermitian hopping terms along the same two-route six-site graph. A wavepacket initially localized at the source evolved under:

i d|ψ>/dt = H|ψ>

The measured quantity was the time-averaged probability at the target, averaged over 100 disorder realizations for each on-site disorder strength.

| On-site disorder | Two routes intact | One route removed | Both routes removed |
|---:|---:|---:|---:|
| 0.0 | 0.263 | 0.153 | 0 |
| 0.3 | 0.214 | 0.160 | 0 |
| 0.8 | 0.156 | 0.131 | 0 |
| 1.5 | 0.099 | 0.090 | 0 |

This is a simple single-electron tight-binding model. It does not include electron-electron interactions, spin, realistic material band structures, phonons, or a full device geometry. Hopping amplitudes are quantum-mechanical matrix elements, not literal wires. In coherent quantum transport, classical adaptive rerouting is not assumed; phase and interference are essential.

## 5. Cross-domain interpretation

| Ω-RD concept | Optics | Information | Electron model |
|---|---|---|---|
| Multiple paths | Coupled optical modes | Parallel channels | Multiple hopping paths |
| Phase/sign | Optical phase interference | Signal phase / decision combining | Complex hopping phase |
| Redundancy | Alternate waveguide route | Repetition and erasure tolerance | Alternate lattice path |
| Noise/disorder | Propagation/coupling disorder | Bit errors | On-site energy disorder |
| Failure | Remove a waveguide/coupler | Erase a channel | Remove a site/hopping path |
| State propagation | Coupled-mode evolution | Transmitted symbols | Schrödinger evolution |

The shared abstraction is a state vector, a coupling/transfer operator, perturbations, and observables. The physical meaning of each operator and observable differs by domain.

## 6. What is supported, and what is not

Supported within these models:
- Multiple paths can preserve transfer when one route is removed.
- Relative phase can reinforce or suppress coherent transfer.
- Redundancy improves reliability under independent channel errors, at extra resource cost.
- Disorder reduces transfer in the tested tight-binding graph.
- A common mathematical language based on states, couplings, and dynamics can describe all three model families.

Not established:
- A universal law that all physical systems optimize the same network structure.
- That a prism's angles are themselves separate waves.
- That electron bonds are classical edges or that the electron is a little particle moving along a fixed wire.
- That the Ω-RD algorithm predicts real materials, optical devices, or real communication networks.
- That these simulations are laboratory measurements.

## 7. Next validation gates

1. Replace the illustrative Cauchy fit with verified Sellmeier coefficients for a named glass and compare predicted angles with published prism measurements.
2. Compare coupled-mode predictions with measured waveguide-array transfer data, including loss and fabrication tolerances.
3. Replace repetition coding with a documented channel code and compare BER, throughput, latency, and energy per bit under correlated failures.
4. Compare tight-binding predictions with a known benchmark (e.g. a 1D chain, ladder, or published molecular/material band structure); add disorder ensembles and compute inverse participation ratio and transmission.
5. Keep negative controls and preregister thresholds. Separate model calibration from held-out validation.
6. Only after these checks consider applying the same optimization policy to physical systems.

## References

- OpenStax, “Dispersion: The Rainbow and Prisms”: https://openstax.org/books/college-physics/pages/25-5-dispersion-the-rainbow-and-prisms
- University of Cambridge, Information Theory notes, “Spectral properties of continuous-time channels”: https://www.cst.cam.ac.uk/teaching/2021/InfoTheory/InfoTheoryNotes2020.pdf
- University of Milan, “The Tight-binding model for electronic band structure”: https://materia.fisica.unimi.it/manini/dida/tight.binding.notes.html
- University of Cambridge, David Tong, “Band Structure” (tight-binding introduction): https://www.damtp.cam.ac.uk/user/tong/aqm/aqm.pdf

## Conclusion

This is a promising cross-domain consistency test of the Ω-RD structural vocabulary. The strongest common result is not that light, information, and electrons are identical, but that multi-path propagation, coupling, interference, disorder, and loss can be studied with related mathematical tools while retaining domain-specific physics.