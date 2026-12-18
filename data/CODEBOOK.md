# Codebook

Missing values are coded `NA` in the trial data and are empty in the demographics files. `qualtrics_id` is a random response ID and links the two files within an experiment.

## `E1_trial_data.csv` and `E2_trial_data.csv`

One row per trial. Both files have the same 28 columns.

| Column | Description |
|---|---|
| `qualtrics_id` | Participant ID |
| `major_color` | Target color for this participant, `blue` or `orange` (the numerator) |
| `version` | Experiment 1: always `mixed`. Experiment 2: Block 1 condition. `both_hard` = close proportions, close numerators; `both_easy` = far proportions, far numerators; `num_easy` = close proportions, far numerators; `prop_easy` = far proportions, close numerators |
| `block` | Which block of the session the trial was in, numbered in the order the participant completed them, with breaks in between. Experiment 1 (1 to 4): the 266 test trials were randomly split into three blocks of 72 and one of 50, so the number does not mark a type of trial. Experiment 2 (1 or 2): 1 = trials specific to the participant's condition, 2 = the same close proportions, close numerators trials for everyone. Practice trials came first and are also labeled 1; use `prac_test` to separate them |
| `prac_test` | `practice` or `test` |
| `trial_index` | Position of the trial in the jsPsych timeline, which also counts instruction and blank screens |
| `left_stim`, `right_stim` | Left and right array, written as target dots, underscore, other dots (e.g., `21_24`) |
| `left_num`, `right_num` | Number of dots in the target color (numerator) |
| `left_other`, `right_other` | Number of dots in the other color |
| `trial_category` | Region of the stimulus space. `LowNum` and `HighNum` = close and far numerators; `LowProp` and `HighProp` = close and far proportions. `NA` on practice trials |
| `rt` | Response time in milliseconds |
| `response` | Key pressed, `arrowleft` or `arrowright` |
| `correct` | `TRUE` if the participant chose the array with the larger proportion |
| `trial_id` | `left_stim` and `right_stim` joined by an underscore |
| `prop_left`, `prop_right` | Proportion of dots in the target color |
| `larger_num` | Side with more target dots: `left`, `right`, or `same` |
| `larger_prop` | Side with the larger proportion: `left` or `right` |
| `ratio_nums` | Larger numerator divided by the smaller numerator |
| `ratio_props` | Larger proportion divided by the smaller proportion |
| `num_congru` | `congru` if the larger numerator and the larger proportion are on the same side, `incongru` if they are on opposite sides, `neutral` if the numerators are equal (practice only) |
| `half_boundary` | `same` if both proportions are on the same side of one half, `opp` if they are on opposite sides, `includes` if either equals one half |
| `confidence` | Confidence rating from 0 (very unsure) to 100 (very sure). `NA` on trials without a probe |
| `confidence_rt` | Response time for the confidence rating in milliseconds |
| `attention` | End-of-study attention question: `Yes`, `Somewhat`, or `No`; `NA` if unanswered. Repeated on every row of a participant |

## `E1_demographics.csv` and `E2_demographics.csv`

One row per participant in the matching trial data file.

| Column | Description |
|---|---|
| `qualtrics_id` | Participant ID |
| `age` | Self-reported age in years |
| `gender` | Self-described gender (free response, converted to lowercase) |
| `race_ethnicity` | Selected categories, separated by commas when more than one was chosen |
