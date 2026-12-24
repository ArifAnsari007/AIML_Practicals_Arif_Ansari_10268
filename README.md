**Name: Arif Ansari | ERP:- 10268**

# Introduction to AI and ML: Practicals and Tutorials

Solutions for 30 practicals and 15 tutorials. Units 1-2 use Prolog (SWI-Prolog); Units 3-5 use Python.

## Setup
1. Install [SWI-Prolog](https://www.swi-prolog.org/Download.html) and Python 3.9 or later.
2. Install the Python libraries: `pip install -r requirements.txt`

## Run
```bash
swipl Unit1_Prolog/P01_knowledge_base.pl
python Unit3_Python/P13_blocks_world.py
python Unit4_Python/P23_tictactoe_minimax.py          # play against the computer
python Unit4_Python/P23_tictactoe_minimax.py --demo   # computer vs computer
```
Use `python3` if `python` is not available. Practicals 14, 17, 18 and 23 ask for input.

Note: Practicals 1 and 4 mention Visual Prolog. These programs are written for SWI-Prolog;
Visual Prolog needs explicit domain and predicate declarations.

## Practicals
| No. | Topic | File |
|---|---|---|
| 1 | Knowledge base | [P01_knowledge_base.pl](Unit1_Prolog/P01_knowledge_base.pl) |
| 2 | Arithmetic factorial fibonacci | [P02_arithmetic_factorial_fibonacci.pl](Unit1_Prolog/P02_arithmetic_factorial_fibonacci.pl) |
| 3 | List operations | [P03_list_operations.pl](Unit1_Prolog/P03_list_operations.pl) |
| 4 | Timetable | [P04_timetable.pl](Unit1_Prolog/P04_timetable.pl) |
| 5 | Student performance | [P05_student_performance.pl](Unit1_Prolog/P05_student_performance.pl) |
| 6 | Bfs | [P06_bfs.pl](Unit1_Prolog/P06_bfs.pl) |
| 7 | Greedy best first | [P07_greedy_best_first.pl](Unit2_Prolog/P07_greedy_best_first.pl) |
| 8 | A star | [P08_a_star.pl](Unit2_Prolog/P08_a_star.pl) |
| 9 | Hill climbing | [P09_hill_climbing.pl](Unit2_Prolog/P09_hill_climbing.pl) |
| 10 | Simulated annealing | [P10_simulated_annealing.pl](Unit2_Prolog/P10_simulated_annealing.pl) |
| 11 | Map coloring | [P11_map_coloring.pl](Unit2_Prolog/P11_map_coloring.pl) |
| 12 | N queens | [P12_n_queens.pl](Unit2_Prolog/P12_n_queens.pl) |
| 13 | Blocks world | [P13_blocks_world.py](Unit3_Python/P13_blocks_world.py) |
| 14 | Course advisory | [P14_course_advisory.py](Unit3_Python/P14_course_advisory.py) |
| 15 | Resolution unification | [P15_resolution_unification.py](Unit3_Python/P15_resolution_unification.py) |
| 16 | Semantic network | [P16_semantic_network.py](Unit3_Python/P16_semantic_network.py) |
| 17 | Legal eligibility | [P17_legal_eligibility.py](Unit3_Python/P17_legal_eligibility.py) |
| 18 | Car fault expert system | [P18_car_fault_expert_system.py](Unit3_Python/P18_car_fault_expert_system.py) |
| 19 | Bayes theorem | [P19_bayes_theorem.py](Unit4_Python/P19_bayes_theorem.py) |
| 20 | Bayesian network | [P20_bayesian_network.py](Unit4_Python/P20_bayesian_network.py) |
| 21 | Confidence factors | [P21_confidence_factors.py](Unit4_Python/P21_confidence_factors.py) |
| 22 | Weather prediction | [P22_weather_prediction.py](Unit4_Python/P22_weather_prediction.py) |
| 23 | Tictactoe minimax | [P23_tictactoe_minimax.py](Unit4_Python/P23_tictactoe_minimax.py) |
| 24 | Alpha beta pruning | [P24_alpha_beta_pruning.py](Unit4_Python/P24_alpha_beta_pruning.py) |
| 25 | Naive bayes | [P25_naive_bayes.py](Unit5_Python/P25_naive_bayes.py) |
| 26 | Scaling | [P26_scaling.py](Unit5_Python/P26_scaling.py) |
| 27 | Exam prediction | [P27_exam_prediction.py](Unit5_Python/P27_exam_prediction.py) |
| 28 | Bias variance | [P28_bias_variance.py](Unit5_Python/P28_bias_variance.py) |
| 29 | Confusion matrix | [P29_confusion_matrix.py](Unit5_Python/P29_confusion_matrix.py) |
| 30 | Loan approval | [P30_loan_approval.py](Unit5_Python/P30_loan_approval.py) |

## Tutorials
Written answers are in the [Tutorials](Tutorials) folder, one file per unit.
