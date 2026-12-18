# In-the-moment or persistent? Signal Strength and Strategy Use in Proportional Reasoning

Data, analysis code, and materials for the manuscript by Xinyi (Gloria) Guan and Michelle A. Hurst (Rutgers University, New Brunswick).

In two experiments, adults saw two arrays of blue and orange dots and judged which one had the larger proportion of a target color. We varied how easy it was to tell apart the two proportions and the two numerators (the number of target color dots).

- **Experiment 1:** every participant completed the same 266 test trials, in random order.
- **Experiment 2:** in Block 1, participants were assigned to one of four conditions that differed in whether the proportions and the numerators were close or far apart. In Block 2, everyone completed the same trials.

## Preregistrations

- Experiment 1: https://osf.io/9z2xj
- Experiment 2: https://osf.io/72kfz

## Contents

| Path | What it holds |
|---|---|
| `data/` | De-identified trial data and demographics for both experiments. Every column is explained in the [codebook](data/CODEBOOK.md) |
| `analysis/RatioEffects_manuscript.qmd` | The manuscript text together with the R code that produces its statistics, tables, and figures |
| `analysis/bibliography.bib` | References cited in the manuscript |
| `analysis/_extensions/` | The apaquarto template, which formats the manuscript in APA style |
| `materials/experiment1/`, `materials/experiment2/` | The experiment as participants saw it: `index.html` (jsPsych code), `stimuli_conf_2025-06-06.js` (practice and test trials), and the dot images. The trials and images are the same in both folders |
| `materials/stimulus_creation/` | Scripts that created the test trials and dot images (see [Stimulus creation](#stimulus-creation)) |

## Reproducing the results

1. Download or clone this repository.
2. Install [R](https://www.r-project.org/) (we used version 4.5.2) and [Quarto](https://quarto.org/).
3. Install the R packages. In R, run:

   ```r
   install.packages(c("tidyverse", "lmerTest", "papaja", "knitr", "flextable", "diptest"))
   ```

4. In a terminal, from the main folder of the repository, run:

   ```bash
   quarto render analysis/RatioEffects_manuscript.qmd --to apaquarto-docx
   ```

This creates `analysis/RatioEffects_manuscript.docx`. It takes a few minutes because all models are fit from scratch. With other versions of R or its packages, some model estimates can differ slightly in the last digits.

## Which participants and trials are included

The data files contain one complete session for each participant. Incomplete sessions, repeated sessions, and test runs by the research team were removed before the files were created.

The exclusions reported in the manuscript have **not** been applied to the files. The analysis code applies them when it runs:

| | In the data files | Analyzed in the manuscript |
|---|---|---|
| Experiment 1 | 125 participants | 124 participants |
| Experiment 2 | 409 participants | 400 participants |

Trials with response times below 200 ms or above 10,000 ms are also still in the files and are removed by the analysis code.

Names, email addresses, IP addresses, locations, SONA IDs, and answers to the open-ended questions about the task are not shared.

## Notes on the experiment code

- **How it ran:** participants gave consent and reported demographics in Qualtrics, which then sent them to the experiment on Pavlovia. The link carried the participant's IDs and, in Experiment 2, their condition as a number (`version`: 0 = `both_hard`, 1 = `both_easy`, 2 = `num_easy`, 3 = `prop_easy`). The code is written for Pavlovia and may not run if `index.html` is opened on its own.
- **What was changed for sharing:** the link that granted course credit was removed from the end of the Experiment 2 code.
- **Known error in Experiment 1:** each participant should have rated their confidence on 80 trials. Because of a programming error, the number varied from 53 to 129 (see the Procedure section of the manuscript). The error is still in the shared Experiment 1 code. It was fixed for Experiment 2, where every participant gave 40 ratings.

## Stimulus creation

The files in `materials/stimulus_creation/` were used in this order:

| File | What it does |
|---|---|
| `step1_create_stimulus_lists.Rmd` | Selects the test trials and saves `trial_list.csv` and `stim_to_create.csv` |
| `trial_list.csv` | The 266 test trials (pairs of arrays) used in both experiments |
| `stim_to_create.csv` | The 377 different arrays that appear in those trials |
| `stim_to_create_practice.csv` | The arrays for the 6 practice trials, which were chosen by hand |
| `step2_generate_dot_images.py` | Draws the dot images. As saved, it draws the practice images; to draw the test images, change the input file to `stim_to_create.csv` and the output folder to `StimFiles/` |
| `step3_create_jspsych_list.Rmd` | Converts `trial_list.csv` to the format used in the experiment code |

The test trials and the dot positions were generated randomly without a fixed seed. Running the scripts again will therefore give different trials and images. The ones participants saw are `trial_list.csv` and the images in the experiment folders.

## License

- **Code:** [MIT License](LICENSE). This covers the R code in the manuscript file, the experiment code, and the stimulus creation scripts.
- **Data and materials:** [Creative Commons Attribution 4.0 (CC-BY 4.0)](LICENSE-CC-BY-4.0.txt). This covers everything in `data/`, the trial lists, and the dot images. You may reuse them if you credit us.
- **Not covered:** the text of the manuscript, and files made by others, which keep their own licenses (`analysis/_extensions/` and `jspsych-7-pavlovia-2021.12.js`).
