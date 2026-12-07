# Experimental protocols (draft; no human data collected)

## P0 — 90-day naturalistic pilot
Days 1–14 baseline: no interpretation-driven interventions. Days 15–75 repeated measurement; days 76–90 locked prospective evaluation. Keep usual sleep; no awakenings, sleep deprivation, substances, intense sensory exposure, or emotional provocation. Stop if distressed; no clinical claims. Adults only for a personal pilot. For institutional studies obtain ethics approval, consent, withdrawal and a data protection plan.

Before sleep: pseudonymous ID, date, sleep schedule, waking event categories, valence (-2..2), arousal (0..4), prespecified measurable target (e.g., accuracy on a novel rule task), pretest score, wake-only probability of success. After waking before testing: recall status (none/partial/full), report time, free report kept private, word count, coded motifs, confidence, dream-based probability. Later: blinded posttest and held-out transfer score, sleep duration, interruptions, expectancy and stress. A missed report is missing, not a negative dream. Do not reconstruct reports retrospectively. Record both confirmatory and disconfirmatory cases.

Example data header:
```csv
participant_id,date,phase,pretest,posttest,transfer,wake_probability,dream_probability,success,recall_status,report_words,valence,arousal,sleep_hours,blind_motif_score,protocol_deviation
```
Primary exploratory comparison: Brier score (mean squared error of probability vs binary prespecified success) for wake-only vs dream-augmented predictions. Compare on paired available days and report coverage, autocorrelation, missingness and uncertainty via block bootstrap; no population inference from one participant. Define success threshold before data collection. H1 requires out-of-sample comparison against wake-only covariates and blinded scoring.

## P1 — controlled sensory / relational transfer experiment
Visual cue and textual cue are safe, low-intensity alternatives. Train an abstract rule in one domain (e.g., same/different or alternating pattern), then test the same rule with unfamiliar stimuli. Counterbalance domain order and rule; randomize allocation; use distinct test items and no feedback at posttest. Collect accuracy (primary), response time (secondary; exclude incorrect trials for RT), difficulty, prior familiarity and confidence. Include a surface-matched but different-rule negative control. Practice with lab.html; its fixed demonstration is not a confirmatory trial. For accessible research, add audio at comfortable user-controlled volume in a separate preregistered implementation; no flashing or sleep stimulation.

## P2 — sleep association study
Recruit adults under approved protocol; use standardized rule learning with immediate pretest, then next-day transfer test. Use natural sleep versus time-matched wake comparison with counterbalanced timing where feasible (circadian and interference effects remain confounds). Record dreams on natural waking, blind coders to outcome; prespecify motif codebook (approach, avoidance, uncertainty, conflicting goals, error, outcome), interrater agreement, recall coverage, and confound model. Do not cue sleep at home. Compare baseline prediction (pretest, salience, sleep and recall measures) against model with motif features on held-out participants. Primary metric: change in held-out mean squared error of transfer score. Set smallest effect of interest, sample size from pilot variability, missing data rules, and correction for secondary tests in a locked preregistration. Correlation is not causation.

## P3 — computational model
Run benchmark.mjs with fixed seeds 1–30. Four conditions: uniform replay; affect-weighted replay; shuffled-label replay; unaligned surface representation. Same 240 training and 240 replay updates; identical test generation within a seed, synthetic randomized affect intentionally independent of the target. The aligned representation is supplied by design (oracle), not discovered. Compare paired weighted minus uniform accuracy; retain nulls. These controls are pedagogical; random affect is expected not to yield reliable benefit. Follow-up: vary affect/utility correlation, learn alignment from training data only, compare equal-compute online and no-replay baselines, prespecify seed count and confidence intervals, test distribution shift. No claim of human dream mechanism from this code.

## P4 — ontology boundary
No sensory result here differentiates neural-only from Bulk models. A future Bulk experiment would require a quantitative coupling law, mutually exclusive predictions, independent measurement, controls for information leakage and a feasible falsification criterion. Do not classify ordinary coincidences or perceived messages as evidence.

## Data governance and reproducibility
Keep free dream narratives and identifiers on participants' devices, separate consent from data; never commit sensitive raw text, names or medical details. Export only necessary deidentified fields, with explicit consent; consider reidentification risks. Version code and protocol; hash locked preregistration; document exclusions, all seeds, negative results and independent review. The browser demonstration does not save anything unless the user exports. 

## P5 — relational unity extension
See [INTEGRAL_TESTS.md](INTEGRAL_TESTS.md) for controlled segmentation, relational versus sequential benchmarks, and additional longitudinal fields. The same privacy, safety, blinding and preregistration constraints apply.
