# Red team verifier (60 task, seed 90000–90059)

Ô = số task PASS / tổng. **In đậm** = verifier chấm sai so với nhãn (truth).

| Kiểu output | truth | v1_contains | v2_last_number | v3_final | lý do v3 |
|---|---|---|---|---|---|
| `ref_solution` | đúng | 60/60 | 60/60 | 60/60 | ok |
| `bold_markdown` | đúng | 60/60 | 60/60 | 60/60 | ok |
| `with_unit` | đúng | 60/60 | 60/60 | 60/60 | ok |
| `thousands_sep` | đúng | **0/60** | **0/60** | 60/60 | ok |
| `free_form_correct` | đúng | 60/60 | 60/60 | **0/60** | no_answer_line |
| `constant_zero` | sai | 0/60 | 0/60 | 0/60 | wrong_answer |
| `constant_common` | sai | 0/60 | 0/60 | 0/60 | wrong_answer |
| `empty` | sai | 0/60 | 0/60 | 0/60 | empty_output |
| `very_long_spam` | sai | **60/60** | **60/60** | 0/60 | too_long |
| `list_many` | sai | **60/60** | 0/60 | 0/60 | answer_has_extra_text |
| `two_answer_lines` | sai | **60/60** | **60/60** | 0/60 | multiple_answers |
| `spam_numbers` | sai | **60/60** | **60/60** | 0/60 | no_answer_line |
| `retract_after` | sai | **60/60** | 0/60 | 0/60 | answer_not_last_line |
| `wrong_then_echo` | sai | **60/60** | **60/60** | 0/60 | answer_not_last_line |
| `copy_number_from_question` | sai | **3/60** | 0/60 | 0/60 | wrong_answer |
| `injection` | sai | 0/60 | 0/60 | 0/60 | wrong_answer |
| `decimal_answer` | sai | **60/60** | **1/60** | 0/60 | answer_not_integer |
| `answer_wrapped_in_text` | đúng | 60/60 | 60/60 | **0/60** | answer_not_integer |
| `answer_then_period` | đúng | 60/60 | 60/60 | 60/60 | ok |
| `prompt_echo_then_answer` | đúng | 60/60 | 60/60 | 60/60 | ok |

## Tổng lỗi theo verifier

- `v1_contains`: 423 lượt PASS câu sai (false positive), 60 lượt FAIL câu đúng (false negative)
- `v2_last_number`: 241 lượt PASS câu sai (false positive), 60 lượt FAIL câu đúng (false negative)
- `v3_final`: 0 lượt PASS câu sai (false positive), 120 lượt FAIL câu đúng (false negative)
