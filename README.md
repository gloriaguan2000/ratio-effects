# In-the-moment or persistent? Signal Strength and Strategy Use in Proportional Reasoning

Data, analysis code, and materials for the manuscript by Xinyi (Gloria) Guan and Michelle A. Hurst (Rutgers University, New Brunswick).

In two experiments, adults judged which of two dot arrays had the larger proportion of a target color. Experiment 1 intermixed all trial types within participants. Experiment 2 manipulated the discriminability of the numerators and of the proportions between participants in Block 1, followed by a Block 2 with identical trials for everyone.

## Preregistrations

- Experiment 1: https://osf.io/9z2xj
- Experiment 2: https://osf.io/72kfz

## Contents

| Path | What it holds |
|---|---|
| `data/` | De-identified trial data and demographics for both experiments, with a [codebook](data/CODEBOOK.md) |
| `analysis/RatioEffects_manuscript.qmd` | The manuscript with all analysis code; every reported statistic, table, and figure is computed here |
| `analysis/bibliography.bib`, `analysis/_extensions/` | References and the apaquarto template used for rendering |
| `materials/experiment1/`, `materials/experiment2/` | jsPsych code, trial lists, and dot images for each experiment (the images are the same in both) |
| `materials/stimulus_creation/` | Scripts and lists used to create the stimuli |

## Reproducing the results

1. Install [R](https://www.r-project.org/) (the manuscript was rendered with R 4.5.2) and [Quarto](https://quarto.org/).
2. Install the R packages:

   ```r
   install.packages(c("tidyverse", "lmerTest", "papaja", "knitr", "flextable", "diptest"))
   ```

3. From the repository root, run:

   ```bash
   quarto render analysis/RatioEffects_manuscript.qmd --to apaquarto-docx
   ```

Rendering takes a few minutes because the mixed-effects models are fit from scratch. Other versions of R or lme4 can change the last reported digit of some model estimates.

## Notes on the data

- The data files include every participant with complete task data. The exclusions reported in the manuscript are applied in the analysis code.
- Names, email addresses, IP addresses, locations, SONA IDs, and free-text responses are not shared.

## Notes on the materials

- The experiments ran on Pavlovia and were launched from a Qualtrics consent form, which passed the participant IDs and, in Experiment 2, the condition (`version`, 0 to 3) in the URL. The SONA credit link was removed from the Experiment 2 code.
- In Experiment 1, the confidence probes were indexed incorrectly, so the number of probes varied across participants (see the Procedure section of the manuscript). The shared code still contains this error, so that it matches how the data were collected.
- The test trials were sampled randomly without a fixed seed, so rerunning the creation scripts gives a different list. `trial_list.csv` is the list used in both experiments.
