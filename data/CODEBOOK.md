# Codebook

This folder has two files for each experiment:

| File | One row is | Rows |
|---|---|---|
| `E1_trial_data.csv` | one trial of one participant in Experiment 1 | 34,000 (125 participants) |
| `E1_demographics.csv` | one participant in Experiment 1 | 125 |
| `E2_trial_data.csv` | one trial of one participant in Experiment 2 | 59,106 (409 participants) |
| `E2_demographics.csv` | one participant in Experiment 2 | 409 |

Use `qualtrics_id` to match a participant's trials to their demographics. These files are **before exclusions**: they include the participants and trials that the manuscript excludes (see the [README](../README.md#which-participants-and-trials-are-included)).

## Terms

- **Target color**: the color (blue or orange) the participant was asked to judge. It was randomly assigned and stayed the same for the whole session.
- **Numerator**: the number of dots in the target color in one array.
- **Proportion**: the numerator divided by the total number of dots in that array.
- **Close and far**: how similar the two numerators (or the two proportions) on a trial were, measured as larger divided by smaller. A ratio from 1.10 to 2.00 is close (harder to tell apart); a ratio above 2.00 is far (easier to tell apart). In the data values, `hard` and `Low` mean close, and `easy` and `High` mean far.

## Trial data

Both trial data files have the same 28 columns. Missing values are written as `NA`.

### Participant and session

| Column | Description |
|---|---|
| `qualtrics_id` | Participant ID: the random response ID that Qualtrics generated |
| `major_color` | The participant's target color: `blue` or `orange` |
| `version` | **Experiment 1:** `mixed` for everyone (there were no conditions). **Experiment 2:** the participant's condition, which determined the Block 1 trials (see [Condition codes](#condition-codes-in-experiment-2)) |
| `attention` | Answer to "Were you paying attention to the study, at least most of the time?", asked once after the last trial and repeated on all of the participant's rows. `Yes` = most of the time, `Somewhat` = some of the time, `No` = not for most of the time, `NA` = did not answer |

### Position of the trial

| Column | Description |
|---|---|
| `prac_test` | `practice` = one of the 6 practice trials at the start, which gave accuracy feedback. `test` = a test trial, without feedback |
| `block` | Which block the trial was in, numbered in the order the participant completed them. **Experiment 1 (1 to 4):** the 266 test trials were randomly divided into three blocks of 72 and one of 50, only to give breaks, so the number does not mark a type of trial. **Experiment 2 (1 or 2):** 1 = the trials of the participant's condition; 2 = the same 72 trials for everyone (close proportions, close numerators). Practice trials are also labeled 1, so use `prac_test` to separate them |
| `trial_index` | Position of the trial in the jsPsych experiment, counting from 0. It increases over the session but has gaps, because jsPsych also counts every other screen (instructions, blank screens, confidence ratings). It is not the trial number |

### What was shown

Columns come in pairs, one for the array on the left of the screen and one for the array on the right.

| Column | Description |
|---|---|
| `left_stim`, `right_stim` | The array, written as the number of target color dots, an underscore, and the number of dots in the other color. For example, `21_24` is 21 target dots and 24 other dots |
| `left_num`, `right_num` | Numerator: number of dots in the target color |
| `left_other`, `right_other` | Number of dots in the other color (not the total) |
| `prop_left`, `prop_right` | Proportion of dots in the target color: `num / (num + other)` |
| `trial_id` | The pair of arrays: `left_stim` and `right_stim` joined by an underscore |

### How the two arrays compare

| Column | Description |
|---|---|
| `larger_num` | Side with the larger numerator: `left`, `right`, or `same` if they are equal (one practice trial only) |
| `larger_prop` | Side with the larger proportion, which is the correct answer: `left` or `right` |
| `ratio_nums` | Ratio between the two numerators (larger / smaller). Higher values are easier to tell apart |
| `ratio_props` | Ratio between the two proportions (larger / smaller). Higher values are easier to tell apart |
| `num_congru` | Numerator congruency. `congru` = the array with the larger proportion also has the larger numerator. `incongru` = the array with the larger proportion has the smaller numerator. `neutral` = the numerators are equal (one practice trial only) |
| `trial_category` | Whether the numerators and the proportions were close or far on this trial. `LowNum_LowProp` = both close; `LowNum_HighProp` = close numerators, far proportions; `HighNum_LowProp` = far numerators, close proportions; `HighNum_HighProp` = both far. `NA` on practice trials |
| `half_boundary` | Where the two proportions fall relative to one half (.5). `same` = both above or both below; `opp` = one above and one below; `includes` = at least one is exactly .5. Not used in the manuscript |

### Responses

| Column | Description |
|---|---|
| `response` | Key pressed: `arrowleft` = chose the left array, `arrowright` = chose the right array |
| `correct` | `TRUE` if the participant chose the array with the larger proportion, otherwise `FALSE` |
| `rt` | Response time in milliseconds, from when the arrays appeared. The arrays disappeared after 1200 ms, but participants could still respond. Not trimmed: the analysis code removes trials below 200 ms or above 10,000 ms |
| `confidence` | Confidence in the response just made, on a slider from 0 ("Very Unsure") to 100 ("Very Sure"). Asked on only some of the test trials; `NA` on all others |
| `confidence_rt` | Time taken to give the confidence rating, in milliseconds. `NA` when confidence was not asked. Not used in the manuscript |

### Condition codes in Experiment 2

The condition determined only the Block 1 trials. Block 2 was the same for everyone.

| `version` | Name in the manuscript | Abbreviation | Block 1 test trials |
|---|---|---|---|
| `both_hard` | Close Proportions, Close Numerators | CP, CN | 72 (36 congruent, 36 incongruent) |
| `num_easy` | Close Proportions, Far Numerators | CP, FN | 72 (36 congruent, 36 incongruent) |
| `prop_easy` | Far Proportions, Close Numerators | FP, CN | 72 (36 congruent, 36 incongruent) |
| `both_easy` | Far Proportions, Far Numerators | FP, FN | 50 (36 congruent, 14 incongruent) |

Participants in `both_hard` saw the same 72 trials in both blocks.

## Demographics

Both demographics files have the same 4 columns. Questions the participant left blank are empty cells.

| Column | Description |
|---|---|
| `qualtrics_id` | Participant ID, the same as in the trial data |
| `age` | Age in years, as reported by the participant |
| `gender` | Gender, typed by the participant in a text box. Kept in their own words, except that capital letters were changed to lowercase. The analysis code groups these answers for the manuscript |
| `race_ethnicity` | Racial and ethnic categories the participant selected from a list. Several could be selected; they are separated by commas. What participants typed after choosing "Another option not listed here:" is not shared |
