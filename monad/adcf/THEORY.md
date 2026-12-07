# Architecture, hypotheses and interpretive origin

## Core observation
A dream may be the subjective readout of a transformation already underway: the nervous system may be reorganizing experience before an adaptive response becomes available during wakefulness. Compilation is a computational metaphor for updating a representation or policy, not a literal compiler or evidence that dreaming causes learning.

### Architecture
```mermaid
flowchart TD
 B["Bulk / Monad: non-individuated substrate (speculative)"] <-.-> U["Unconscious: distributed associative state"]
 U <-->|selection / compression / feedback| C["Conscious access: symbols, self-model, planning"]
 U --> D["Dream report: noisy partial readout"]
 C <-->|perception / action| R["Material and social environment"]
 R --> U
 U --> P["Adaptive policy update"]
 P --> C
```
The Bulk hypothesis posits a common substrate of living beings, without local identity at that level, and bidirectional information flow. No known measurement identifies it or its coupling. It is not the gravitational bulk of holographic duality. A neural-only alternative explains every test currently proposed here; ontology remains underdetermined. Ego, conscious access and subjective experience are distinct concepts, not interchangeable anatomical compartments. Symbols can be processed without conscious access; affect can be conscious. No claim of literal nonrelational storage: nonverbal does not mean unstructured.

## Latent affect, geometry and spectral representations
Let x_t be sensory and contextual input; z_t in R^d a latent state; a_t = (v_t, r_t, ...), self-reported or operationalized valence/arousal and other dimensions; m_t memory; theta_t a policy parameter. A minimal model:

- z_(t+1) = F(z_t, x_t, m_t, a_t) + epsilon_t
- a_t = A(z_t, body_t, context_t)
- c_t ~ p_phi(c | z_t, context_t): consciously reportable tokens/images.
- d_t ~ p_omega(d | z_t, m_t, sleep_t): noisy dream report, including recall/report bias.
- theta_(t+1) = theta_t - eta * grad L(theta_t; replay(m_t), a_t)
- y_t ~ pi_theta(action | observation); action changes environment and new input.

Affect may weight salience, e.g. w_i = exp(beta * |v_i| + gamma * r_i) normalized across memories. This is a model choice, not established emotional mathematics. Affect-only processing is a stronger original conjecture, challenged by non-conscious motor, perceptual and semantic processing. Geometry: define distances between independently coded events, compare representation similarity across domains. Spectral candidate: construct a fixed k-nearest-neighbor graph W on standardized features, Laplacian L = D-W, compare spectra only against degree/size-matched nulls; no mapping from eigenvalue to qualia has been established. A spectrum is generally non-identifying; distinct graphs can be cospectral. Numerical encodings are investigator models rather than proof that the brain or soul computes in that form.

## Multilayer pattern transfer
```mermaid
flowchart TD
 Z["Candidate relational motif: approach + uncertainty + competing obligations"] --> A["Affective: attraction / commitment"]
 Z --> O["Oniric: two attractive unfamiliar animals"]
 Z --> P["Professional: stability / autonomy"]
 Z --> E["Existential: safety / transformation"]
 Z --> F["Philosophical: unity / plurality"]
```
If f_A and f_B are independent encodings of two domains, shared structure is a hypothesis: S(f_A(x), f_B(y)) exceeds shuffled, frequency-matched and generic-emotion baselines on held-out cases. Do not assume a fractal, homology or universal duality just because binary contrasts can be constructed after the fact. Test counterexamples and alternative motifs. A learned invariance is a measurable transfer property, not necessarily an archetype.

## Dream vignette — anonymized, single retrospective case
A person reported two beautiful luminous snakes, one green, the other color forgotten, kept at home. Unfamiliar handling upset one snake without an attack. Fear was mostly inexperience; there was uncertain recollection of friction with a pet cat. The person spontaneously associated the snakes with two women: a former fiancée and her sister, whom the person fell in love with. No assignment of color or snake to either person was remembered. The dream is an anecdote, not data supporting a clinical conclusion.
Possible subjective readings: a tension between attraction and commitment, familiar care and novel possibilities, fascination and caution, a simulation of error without injury, or simple memory recombination. The pet detail is lower confidence. Jungian shadow integration, anima projection (historical gendered theory, not a fact about women), complexes, prospective function, compensation, individuation and transcendent function provide interpretive vocabulary. The integration is internal, not a recommendation to pursue relationships or handle real snakes. An alternative interpretation is that the motif was constructed after waking. No prophecy or fixed color symbolism is inferred.

```mermaid
flowchart LR
 A[Attraction] --> B[Unfamiliar interaction] --> C[Error and resistance] --> D[No reported injury]
 D --> E[Candidate revised risk model]
 E -.-> F[Future behavior: not yet observed]
```
A candidate emergent skill is managing novel competing needs without impulsive control or avoidance. Measure later behavior, not just similarity of narrative.

## Identity and integration
```mermaid
flowchart TD
 M["Shared substrate? (ontology)"] -.-> U1[Local processing A]
 M -.-> U2[Local processing B]
 U1 <--> E1[Self-model A]
 U2 <--> E2[Self-model B]
 E1 <--> R[Shared observable environment]
 E2 <--> R
```
An alternative model removes M and retains individual nervous systems plus shared environment. These graphs are currently observationally equivalent for the proposed protocols. Jung's transcendent function offers a historical metaphor for a third adaptive response to opposing demands; it does not demonstrate the Bulk.

## Extension: integral experiential unity and recursive psyche
See [IEUH / MRRP](INTEGRAL_EXPERIENCE.md) for the later proposal that episodes are observer-dependent projections, with a distinct operational recurrent model and a speculative timeless totality. The time-indexed equations above remain valid as candidate operational models; they do not establish the ontology.
