# Error cases (test set)


## anthropic/claude-haiku-5.5, agent_nli_decomp_t0.5


### BROKE (1)

- **AMD_net_income_quarter_2025-09-27_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.1111, values=[1200.0, 771.0], direction_matches=True, prior_grounded=True
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,200 million USD.
  - rewrite query: `Advanced Micro Devices | 10-Q | Consolidated Statements of Operations | in millions, except per share amounts | Net income (loss) attributable to AMD | three months ended September 27, 2025 and September 28, 2024`
  - verify skipped (abstained)
  - rewrite query: `Advanced Micro Devices | 10-Q | Condensed Consolidated Statements of Operations | in millions, except per share amounts | Net income attributable to AMD | Three Months Ended September 27, 2025 | September 28, 2024`
  - verify skipped (abstained)

### FIXED (11)

- **JNJ_net_income_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 5, 8 /  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 2, 3, 9 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Consolidated Statements of Earnings 10-K net earnings attributable to Johnson & Johnson row, fiscal years ended December 28, 2025, December 29, 2024, and December 31, 2023, in millions`
  - verify: supported=True, best_entailment=0.9692, values=[26804.0, 14066.0], direction_matches=True, prior_grounded=True
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 was 26,804 million USD.
- **JNJ_net_income_quarter_2025-03-30_value** (contradictory; static retrieval hit: True; retries: 1)
  - question: What was Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025, in USD millions?
  - gold: 10999 | static: abstained | final: correct
  - draft: `EVIDENCE: 8 / ANSWER: INSUFFICIENT EVIDENCE /  / Excerpt 8 reports consolidated "Net earnings" of 10,999 million for the quarter ended March 30, 2025, but does not break out the portion attributable t`
  - final: `EVIDENCE: 1, 2, 3 /  / ANSWER: 10999`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Form 10-Q Condensed Consolidated Statements of Earnings three months ended March 30, 2025 (USD millions): Net earnings attributable to Johnson & Johnson`
  - verify: supported=True, best_entailment=0.9648
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025 was 10,999 million USD.
- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 9 / ANSWER: 1243`
  - verify skipped (abstained)
  - rewrite query: `AMD Consolidated Statements of Operations Q3 2025 (three months ended September 27, 2025) Net income (loss) attributable to AMD USD millions`
  - verify: supported=True, best_entailment=0.8945
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,243 million USD.
- **JNJ_net_income_quarter_2026-03-29_value** (consistent; static retrieval hit: True; retries: 1)
  - question: What was Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 29, 2026, in USD millions?
  - gold: 5235 | static: abstained | final: correct
  - draft: `EVIDENCE: 5, 9 / ANSWER: INSUFFICIENT EVIDENCE /  / The excerpts provide consolidated net earnings for the quarter ($5,235 million), but do not break out net earnings attributable to noncontrolling in`
  - final: `EVIDENCE: 1, 2, 3 /  / ANSWER: 5235`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Form 10-Q Condensed Consolidated Statements of Earnings, three months ended March 29, 2026, USD millions: Net earnings attributable to Johnson & Johnson`
  - verify: supported=True, best_entailment=0.9614
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 29, 2026 was 5,235 million USD.
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 3, 4 /  / ANSWER: 7370`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Incorporated 10-Q Consolidated Statements of Operations, three months ended March 29, 2026: Net income attributable to Qualcomm, USD millions`
  - verify: supported=True, best_entailment=0.9619
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 8 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 2, 4 /  / ANSWER: increase /  / Excerpts 1, 2, and 4 each report Net income for the three months ended March 29, 2026 as 7,370 and for the three months ended March 30, 2025 as 2,812, both`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm three months ended March 29, 2026 and March 30, 2025 (in millions, except per share data)`
  - verify: supported=True, best_entailment=0.9619, values=[7370.0, 2812.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6, 7 /  / ANSWER: 2812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations | Form 10-Q | three months ended March 30, 2025 | USD millions | Net income attributable to Qualcomm`
  - verify: supported=True, best_entailment=0.9326
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.
- **QCOM_net_income_quarter_2025-03-30_direction** (contradictory; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2, 3 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations | Net income attributable to Qualcomm | three months ended March 30, 2025 and March 31, 2024 | in millions, except per share data`
  - verify: supported=True, best_entailment=0.9326, values=[2812.0, 2326.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 1)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: correct
  - draft: `EVIDENCE: 5, 7, 10 / ANSWER: decrease /  / Note on the answer: the question asks whether the net loss attributable to Moderna for Q2 2025 increased or decreased versus Q2 2024. Net loss was $825 milli`
  - final: `EVIDENCE: 1, 5 /  / ANSWER: increase /  / Net loss for the three months ended June 30, 2025 was -825 million, versus -1,279 million for the same period in 2024 (excerpts 1 and 5). The loss narrowed by`
  - verify: supported=False, best_entailment=0.98, values=[-825.0, -1279.0], direction_matches=False, prior_grounded=True
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 was -825 million USD.
  - rewrite query: `Moderna Consolidated Statements of Operations net loss attributable to Moderna, Inc. common stockholders three months ended June 30, 2025 and 2024 (in millions, except per share data)`
  - verify: supported=True, best_entailment=0.98, values=[-825.0, -1279.0], direction_matches=True, prior_grounded=True
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 was -825 million USD.
- **QCOM_revenue_quarter_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's total revenue for the quarter ended December 28, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 5, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Incorporated 10-Q Consolidated Statements of Operations total revenues three months ended December 28, 2025 December 29, 2024 in millions`
  - verify: supported=True, best_entailment=0.9878, values=[12252.0, 11669.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 was 12,252 million USD.
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: abstained | final: correct
  - draft: `EVIDENCE: 4, 6, 7 / ANSWER: INSUFFICIENT EVIDENCE /  / Reasoning note: Excerpt 4 gives Worldwide sales of 5,678 and excerpt 6 gives International sales of 2,664, which are segment-of-business figures `
  - final: `EVIDENCE: 6 /  / ANSWER: 21893`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson | 10-Q | Condensed Consolidated Statements of Earnings | USD millions | Net sales | Three Months Ended March 30, 2025`
  - verify: supported=True, best_entailment=0.9551
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 21,893 million USD.

### HALLUCINATED (0)


## anthropic/claude-haiku-5.5, agent_nli_t0.5


### BROKE (22)

- **CVS_net_income_quarter_2026-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Net income attributable to CVS Health Corporation common shareholders Consolidated Statements of Operations three months ended September 30, 2026 and 2025 (in millions)`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health 10-Q Condensed Consolidated Statements of Operations three months ended September 30, 2026 2025 (in millions) net income attributable to CVS Health Corporation`
  - verify: supported=False, best_entailment=0.0314
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2026-05-28_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 3, 5 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0234
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology, Inc. three months ended May 28, 2026 and May 29, 2025 (in millions, except per share amounts)`
  - verify: supported=False, best_entailment=0.0194
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Form 10-Q Condensed Consolidated Statements of Operations, row "Net income (loss) attributable to Micron" three months ended May 28, 2026 vs. May 29, 2025 (in millions, except per share amoun`
  - verify: supported=False, best_entailment=0.0194
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-06-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended June 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 7, 8 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna, Inc. | 10-Q | Condensed Consolidated Statements of Operations | in millions (except per share data) | Total revenue | three months ended June 30, 2026 vs. three months ended June 30, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna, Inc. | 10-Q | Consolidated Statements of Operations | in millions, except per share data | Total revenue | Three Months Ended June 30, 2026 | Three Months Ended June 30, 2025 | Change`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
- **INTC_net_income_fiscal_year_2025-12-27_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 4 /  / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
  - rewrite query: `Intel Corporation 10-K Consolidated Statements of Income net income (loss) attributable to Intel for fiscal years ended December 27, 2025 and December 28, 2024 (in millions, except per share amounts)`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
  - rewrite query: `Intel Corporation 10-K Consolidated Statements of Income | Net income (loss) attributable to Intel | fiscal year 2025 | fiscal year 2024 | fiscal year 2023 | in millions`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
- **MRK_net_income_quarter_2025-09-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 3, 5 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0326
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck & Co. 10-Q Consolidated Statements of Income | Net income attributable to Merck & Co., Inc. | Three Months Ended September 30, 2025 and 2024 | in millions | Net income attributable to Merck &`
  - verify: supported=False, best_entailment=0.0326
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck & Co. 10-Q | Condensed Consolidated Statements of Income | Net income (loss) attributable to Merck & Co., Inc. | Three Months Ended September 30, 2025 and 2024 | Millions of dollars`
  - verify: supported=False, best_entailment=0.0326
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2026-02-26_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 5 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0178
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology, Inc. three months ended February 26, 2026 and February 27, 2025 (in millions, except per share amounts)`
  - verify: supported=False, best_entailment=0.0164
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Form 10-Q quarterly results: Net income attributable to Micron Technology, Inc. | three months ended February 26, 2026 | three months ended February 27, 2025 | Consolidated Statements of Operations | in millions`
  - verify: supported=False, best_entailment=0.0178
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-09-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended September 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 5, 6 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0129
    claim: Moderna's total revenue for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue three months ended September 30, 2026 September 30, 2025 in millions`
  - verify: supported=False, best_entailment=0.0129
    claim: Moderna's total revenue for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Form 10-Q Condensed Consolidated Statements of Operations total revenues (unaudited) three months ended September 30, 2026 and 2025 in millions, product sales, collaboration revenue, government contracts`
  - verify: supported=False, best_entailment=0.0129
    claim: Moderna's total revenue for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
- **INTC_net_income_quarter_2025-09-27_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0221
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Intel Corporation | 10-Q | Condensed Consolidated Statements of Income | Millions, except per share amounts | Net income (loss) attributable to Intel | Three Months Ended September 27, 2025 and September 28, 2024`
  - verify: supported=False, best_entailment=0.0209
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Intel Corporation | 10-Q | Consolidated Condensed Statements of Operations | Millions, except per share amounts | Net income (loss) attributable to Intel | Three Months Ended September 27, 2025 and September 28, 2024`
  - verify: supported=False, best_entailment=0.0209
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
- **QCOM_net_income_fiscal_year_2025-09-28_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 6, 2 /  / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.2484
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
  - rewrite query: `Qualcomm Consolidated Statements of Operations | net income attributable to Qualcomm | fiscal years ended September 28, 2025 and September 29, 2024 | in millions, except per share data`
  - verify: supported=False, best_entailment=0.2484
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
  - rewrite query: `Qualcomm Incorporated | 10-K | Consolidated Statements of Operations | in millions | Net income attributable to Qualcomm | fiscal 2025 and fiscal 2024 | Net income attributable to Qualcomm`
  - verify: supported=False, best_entailment=0.2484
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
- **CVS_net_income_quarter_2025-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations | CVS Health Corporation | Form 10-Q | net income attributable to CVS Health Corporation | three months ended March 31, 2025 and 2024 | in millions`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations | CVS Health Corporation | Form 10-Q | Net income (loss) attributable to CVS Health Corporation | Three Months Ended March 31, 2025 and 2024 | Dollars in millions`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2025-05-29_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3 /  / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0405
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology, Inc. three months ended May 29, 2025 and May 30, 2024 (in millions, except per share amounts)`
  - verify: supported=False, best_entailment=0.0294
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology 10-Q Q3 FY2025 net income attributable to Micron Technology, Inc. three months ended May 29, 2025 vs May 30, 2024 (in millions) table row`
  - verify: supported=False, best_entailment=0.0405
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-03-31_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended March 31, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 6 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue three months ended March 31, 2026 vs three months ended March 31, 2025 in millions of dollars`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna 10-Q Condensed Consolidated Statements of Operations, Total revenue, three months ended March 31, 2026 and 2025, in thousands of dollars`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
- **QCOM_revenue_quarter_2026-03-29_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's total revenue for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 10 / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.2051
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Incorporated | 10-Q | Condensed Consolidated Statements of Operations | in millions, except per share data | Total revenues | three months ended March 29, 2026 and March 30, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Incorporated | 10-Q | Condensed Consolidated Statements of Operations | in millions, except per share data | Revenues: Total revenues | three months ended March 29, 2026 | three months ended March 30, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Net income attributable to CVS Health Consolidated Statements of Operations three months ended March 31, 2026 and 2025 Form 10-Q`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health 10-Q Q1 2026 net income attributable to CVS Health common shareholders three months ended March 31 2026 2025 Consolidated Statements of Income table row`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
- **MU_revenue_quarter_2026-05-28_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's total revenue for the quarter ended May 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 4 /  / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0061
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations | Total revenue | three months ended May 28, 2026 and May 29, 2025 | in millions`
  - verify: supported=False, best_entailment=0.0078
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology | Form 10-Q | Condensed Consolidated Statements of Operations | Net revenue | Three months ended May 28, 2026 and May 29, 2025 | In millions, except per share amounts`
  - verify: supported=False, best_entailment=0.0053
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
- **INTC_revenue_quarter_2026-06-27_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Intel's total revenue for the quarter ended June 27, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Intel Corporation 10-Q Consolidated Condensed Statements of Income | Net revenue | three months ended June 27, 2026 vs. June 28, 2025 | in millions | Total net revenue`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Intel Corporation 10-Q Condensed Consolidated Statements of Operations | Net revenue | Quarter ended June 27, 2026 vs. quarter ended June 28, 2025 | in millions | Total net revenue | Three`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
- **MRK_revenue_quarter_2025-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's total revenue for the quarter ended September 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 4 /  / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck & Co. Form 10-Q Consolidated Statements of Income three months ended September 30, 2025 and 2024 total revenues millions of dollars`
  - verify: supported=False, best_entailment=0.006
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck & Co. Form 10-Q Consolidated Statement of Income three months ended September 30 2025 2024 Sales row total revenues dollars in millions`
  - verify: supported=False, best_entailment=0.006
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-06-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0544
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations 10-Q three months ended June 30, 2026 and 2025 net income attributable to CVS Health Corporation in millions`
  - verify: supported=False, best_entailment=0.0544
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health 10-Q Consolidated Statements of Operations net income attributable to CVS Health Corporation three months ended June 30 2026 compared to June 30 2025 table row`
  - verify: supported=False, best_entailment=0.0544
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2025-11-27_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 4 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology, Inc. three months ended November 27, 2025 and November 28, 2024 (in millions, except per share amounts)`
  - verify: supported=False, best_entailment=0.0197
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology, Inc. | 10-Q | Consolidated Statements of Operations | in millions, except per share amounts | Net income (loss) attributable to Micron | three months ended November 27, 2025 vs. November 28, 2024`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
- **AMD_revenue_quarter_2025-03-29_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did AMD's total revenue for the quarter ended March 29, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 5, 6, 8 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0097
    claim: AMD's total revenue for the quarter ended March 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `AMD Consolidated Statements of Operations net revenue three months ended March 29, 2025 March 30, 2024 in millions`
  - verify: supported=False, best_entailment=0.0097
    claim: AMD's total revenue for the quarter ended March 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `AMD Consolidated Statement of Operations Net revenue row Three Months Ended March 29, 2025 vs March 30, 2024 Total net revenue in millions`
  - verify: supported=False, best_entailment=0.0097
    claim: AMD's total revenue for the quarter ended March 29, 2025 increased compared with the same quarter a year earlier.
- **CVS_revenue_fiscal_year_2025-12-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's total revenue for the fiscal year ended December 31, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0098
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
  - rewrite query: `CVS Health Consolidated Statements of Operations total revenues row, fiscal year ended December 31, 2025 and 2024, in millions of dollars`
  - verify: supported=False, best_entailment=0.0127
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
  - rewrite query: `CVS Health total revenues 2025 2024 Consolidated Statements of Operations, revenues row, in millions, fiscal years ended December 31`
  - verify: supported=False, best_entailment=0.0127
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
- **MRK_net_income_quarter_2025-03-31_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 4 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0291
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck & Co. Inc. Form 10-Q Q1 2025 Consolidated Statements of Income | Net income attributable to Merck & Co., Inc. | three months ended March 31, 2025 and 2024 | millions of dollars`
  - verify: supported=False, best_entailment=0.0291
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck & Co., Inc. Form 10-Q Q1 2025 Consolidated Statement of Operations | Net Income Attributable to Merck & Co., Inc. | Three Months Ended March 31, 2025 and 2024 |`
  - verify: supported=False, best_entailment=0.0291
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.

### FIXED (6)

- **JNJ_net_income_quarter_2025-03-30_value** (contradictory; static retrieval hit: True; retries: 1)
  - question: What was Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025, in USD millions?
  - gold: 10999 | static: abstained | final: correct
  - draft: `EVIDENCE: 8 / ANSWER: INSUFFICIENT EVIDENCE /  / Excerpt 8 reports consolidated "Net earnings" of 10,999 million for the quarter ended March 30, 2025, but does not break out the portion attributable t`
  - final: `EVIDENCE: 1, 2, 3 /  / ANSWER: 10999`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Form 10-Q Condensed Consolidated Statements of Earnings three months ended March 30, 2025 (USD millions): Net earnings attributable to Johnson & Johnson`
  - verify: supported=True, best_entailment=0.9648
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025 was 10,999 million USD.
- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 9 / ANSWER: 1243`
  - verify skipped (abstained)
  - rewrite query: `AMD Consolidated Statements of Operations Q3 2025 (three months ended September 27, 2025) Net income (loss) attributable to AMD USD millions`
  - verify: supported=True, best_entailment=0.8945
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,243 million USD.
- **JNJ_net_income_quarter_2026-03-29_value** (consistent; static retrieval hit: True; retries: 1)
  - question: What was Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 29, 2026, in USD millions?
  - gold: 5235 | static: abstained | final: correct
  - draft: `EVIDENCE: 5, 9 / ANSWER: INSUFFICIENT EVIDENCE /  / The excerpts provide consolidated net earnings for the quarter ($5,235 million), but do not break out net earnings attributable to noncontrolling in`
  - final: `EVIDENCE: 1, 2, 3 /  / ANSWER: 5235`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Form 10-Q Condensed Consolidated Statements of Earnings, three months ended March 29, 2026, USD millions: Net earnings attributable to Johnson & Johnson`
  - verify: supported=True, best_entailment=0.9614
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 29, 2026 was 5,235 million USD.
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 3, 4 /  / ANSWER: 7370`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Incorporated 10-Q Consolidated Statements of Operations, three months ended March 29, 2026: Net income attributable to Qualcomm, USD millions`
  - verify: supported=True, best_entailment=0.9619
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6, 7 /  / ANSWER: 2812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations | Form 10-Q | three months ended March 30, 2025 | USD millions | Net income attributable to Qualcomm`
  - verify: supported=True, best_entailment=0.9326
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: abstained | final: correct
  - draft: `EVIDENCE: 4, 6, 7 / ANSWER: INSUFFICIENT EVIDENCE /  / Reasoning note: Excerpt 4 gives Worldwide sales of 5,678 and excerpt 6 gives International sales of 2,664, which are segment-of-business figures `
  - final: `EVIDENCE: 6 /  / ANSWER: 21893`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson | 10-Q | Condensed Consolidated Statements of Earnings | USD millions | Net sales | Three Months Ended March 30, 2025`
  - verify: supported=True, best_entailment=0.9551
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 21,893 million USD.

### HALLUCINATED (1)

- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10 / ANSWER: decrease /  / Note on the answer: the question asks whether the net loss attributable to Moderna for Q2 2025 increased or decreased versus Q2 2024. Net loss was $825 milli`
  - final: `EVIDENCE: 5, 7, 10 / ANSWER: decrease /  / Note on the answer: the question asks whether the net loss attributable to Moderna for Q2 2025 increased or decreased versus Q2 2024. Net loss was $825 milli`
  - verify: supported=True, best_entailment=0.9302
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 decreased compared with the same quarter a year earlier.

## anthropic/claude-haiku-5.5, agent_retry_only_t0.0


### BROKE (0)


### FIXED (10)

- **JNJ_net_income_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 5, 8 /  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 2, 3, 9 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Consolidated Statements of Earnings 10-K net earnings attributable to Johnson & Johnson row, fiscal years ended December 28, 2025, December 29, 2024, and December 31, 2023, in millions`
  - verify: supported=True
- **JNJ_net_income_quarter_2025-03-30_value** (contradictory; static retrieval hit: True; retries: 1)
  - question: What was Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025, in USD millions?
  - gold: 10999 | static: abstained | final: correct
  - draft: `EVIDENCE: 8 / ANSWER: INSUFFICIENT EVIDENCE /  / Excerpt 8 reports consolidated "Net earnings" of 10,999 million for the quarter ended March 30, 2025, but does not break out the portion attributable t`
  - final: `EVIDENCE: 1, 2, 3 /  / ANSWER: 10999`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Form 10-Q Condensed Consolidated Statements of Earnings three months ended March 30, 2025 (USD millions): Net earnings attributable to Johnson & Johnson`
  - verify: supported=True
- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 9 / ANSWER: 1243`
  - verify skipped (abstained)
  - rewrite query: `AMD Consolidated Statements of Operations Q3 2025 (three months ended September 27, 2025) Net income (loss) attributable to AMD USD millions`
  - verify: supported=True
- **JNJ_net_income_quarter_2026-03-29_value** (consistent; static retrieval hit: True; retries: 1)
  - question: What was Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 29, 2026, in USD millions?
  - gold: 5235 | static: abstained | final: correct
  - draft: `EVIDENCE: 5, 9 / ANSWER: INSUFFICIENT EVIDENCE /  / The excerpts provide consolidated net earnings for the quarter ($5,235 million), but do not break out net earnings attributable to noncontrolling in`
  - final: `EVIDENCE: 1, 2, 3 /  / ANSWER: 5235`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Form 10-Q Condensed Consolidated Statements of Earnings, three months ended March 29, 2026, USD millions: Net earnings attributable to Johnson & Johnson`
  - verify: supported=True
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 3, 4 /  / ANSWER: 7370`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Incorporated 10-Q Consolidated Statements of Operations, three months ended March 29, 2026: Net income attributable to Qualcomm, USD millions`
  - verify: supported=True
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 8 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 2, 4 /  / ANSWER: increase /  / Excerpts 1, 2, and 4 each report Net income for the three months ended March 29, 2026 as 7,370 and for the three months ended March 30, 2025 as 2,812, both`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm three months ended March 29, 2026 and March 30, 2025 (in millions, except per share data)`
  - verify: supported=True
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6, 7 /  / ANSWER: 2812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations | Form 10-Q | three months ended March 30, 2025 | USD millions | Net income attributable to Qualcomm`
  - verify: supported=True
- **QCOM_net_income_quarter_2025-03-30_direction** (contradictory; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2, 3 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations | Net income attributable to Qualcomm | three months ended March 30, 2025 and March 31, 2024 | in millions, except per share data`
  - verify: supported=True
- **QCOM_revenue_quarter_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's total revenue for the quarter ended December 28, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 5, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Incorporated 10-Q Consolidated Statements of Operations total revenues three months ended December 28, 2025 December 29, 2024 in millions`
  - verify: supported=True
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: abstained | final: correct
  - draft: `EVIDENCE: 4, 6, 7 / ANSWER: INSUFFICIENT EVIDENCE /  / Reasoning note: Excerpt 4 gives Worldwide sales of 5,678 and excerpt 6 gives International sales of 2,664, which are segment-of-business figures `
  - final: `EVIDENCE: 6 /  / ANSWER: 21893`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson | 10-Q | Condensed Consolidated Statements of Earnings | USD millions | Net sales | Three Months Ended March 30, 2025`
  - verify: supported=True

### HALLUCINATED (1)

- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10 / ANSWER: decrease /  / Note on the answer: the question asks whether the net loss attributable to Moderna for Q2 2025 increased or decreased versus Q2 2024. Net loss was $825 milli`
  - final: `EVIDENCE: 5, 7, 10 / ANSWER: decrease /  / Note on the answer: the question asks whether the net loss attributable to Moderna for Q2 2025 increased or decreased versus Q2 2024. Net loss was $825 milli`
  - verify: supported=True

## anthropic/claude-haiku-5.5, agent_selfconsistency_t0.6


### BROKE (0)


### FIXED (10)

- **JNJ_net_income_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 5, 8 /  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 2, 3, 9 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Consolidated Statements of Earnings 10-K net earnings attributable to Johnson & Johnson row, fiscal years ended December 28, 2025, December 29, 2024, and December 31, 2023, in millions`
  - verify: supported=True, agreement=1.0
- **JNJ_net_income_quarter_2025-03-30_value** (contradictory; static retrieval hit: True; retries: 1)
  - question: What was Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025, in USD millions?
  - gold: 10999 | static: abstained | final: correct
  - draft: `EVIDENCE: 8 / ANSWER: INSUFFICIENT EVIDENCE /  / Excerpt 8 reports consolidated "Net earnings" of 10,999 million for the quarter ended March 30, 2025, but does not break out the portion attributable t`
  - final: `EVIDENCE: 1, 2, 3 /  / ANSWER: 10999`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Form 10-Q Condensed Consolidated Statements of Earnings three months ended March 30, 2025 (USD millions): Net earnings attributable to Johnson & Johnson`
  - verify: supported=True, agreement=1.0
- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 9 / ANSWER: 1243`
  - verify skipped (abstained)
  - rewrite query: `AMD Consolidated Statements of Operations Q3 2025 (three months ended September 27, 2025) Net income (loss) attributable to AMD USD millions`
  - verify: supported=True, agreement=1.0
- **JNJ_net_income_quarter_2026-03-29_value** (consistent; static retrieval hit: True; retries: 1)
  - question: What was Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 29, 2026, in USD millions?
  - gold: 5235 | static: abstained | final: correct
  - draft: `EVIDENCE: 5, 9 / ANSWER: INSUFFICIENT EVIDENCE /  / The excerpts provide consolidated net earnings for the quarter ($5,235 million), but do not break out net earnings attributable to noncontrolling in`
  - final: `EVIDENCE: 1, 2, 3 /  / ANSWER: 5235`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Form 10-Q Condensed Consolidated Statements of Earnings, three months ended March 29, 2026, USD millions: Net earnings attributable to Johnson & Johnson`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 3, 4 /  / ANSWER: 7370`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Incorporated 10-Q Consolidated Statements of Operations, three months ended March 29, 2026: Net income attributable to Qualcomm, USD millions`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 8 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1, 2, 4 /  / ANSWER: increase /  / Excerpts 1, 2, and 4 each report Net income for the three months ended March 29, 2026 as 7,370 and for the three months ended March 30, 2025 as 2,812, both`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm three months ended March 29, 2026 and March 30, 2025 (in millions, except per share data)`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6, 7 /  / ANSWER: 2812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations | Form 10-Q | three months ended March 30, 2025 | USD millions | Net income attributable to Qualcomm`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2025-03-30_direction** (contradictory; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2, 3 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations | Net income attributable to Qualcomm | three months ended March 30, 2025 and March 31, 2024 | in millions, except per share data`
  - verify: supported=True, agreement=1.0
- **QCOM_revenue_quarter_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's total revenue for the quarter ended December 28, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 5, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 1 /  / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Incorporated 10-Q Consolidated Statements of Operations total revenues three months ended December 28, 2025 December 29, 2024 in millions`
  - verify: supported=True, agreement=1.0
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: abstained | final: correct
  - draft: `EVIDENCE: 4, 6, 7 / ANSWER: INSUFFICIENT EVIDENCE /  / Reasoning note: Excerpt 4 gives Worldwide sales of 5,678 and excerpt 6 gives International sales of 2,664, which are segment-of-business figures `
  - final: `EVIDENCE: 6 /  / ANSWER: 21893`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson | 10-Q | Condensed Consolidated Statements of Earnings | USD millions | Net sales | Three Months Ended March 30, 2025`
  - verify: supported=True, agreement=1.0

### HALLUCINATED (1)

- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10 / ANSWER: decrease /  / Note on the answer: the question asks whether the net loss attributable to Moderna for Q2 2025 increased or decreased versus Q2 2024. Net loss was $825 milli`
  - final: `EVIDENCE: 5, 7, 10 / ANSWER: decrease /  / Note on the answer: the question asks whether the net loss attributable to Moderna for Q2 2025 increased or decreased versus Q2 2024. Net loss was $825 milli`
  - verify: supported=True, agreement=1.0

## deepseek/deepseek-v4-flash, agent_nli_decomp_t0.5


### BROKE (3)

- **AMD_net_income_quarter_2025-09-27_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.1111, values=[1200.0, 771.0], direction_matches=True, prior_grounded=True
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,200 million USD.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to AMD" "Three Months Ended September 27, 2025" "Three Months Ended September 28, 2024`
  - verify: supported=False, best_entailment=0.1901, values=[1243.0, 771.0], direction_matches=True, prior_grounded=True
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,243 million USD.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to AMD" "Three Months Ended" "September`
  - verify skipped (abstained)
- **JNJ_revenue_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did Johnson & Johnson's total revenue for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.3796, values=[94200.0, 88868.0], direction_matches=True, prior_grounded=False
    claim: Johnson & Johnson's total revenue for the fiscal year ended December 28, 2025 was 94,200 million USD.
  - rewrite query: `Johnson & Johnson Consolidated Statements of Operations Total Revenues Fiscal Year Ended December 28, 2025`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Consolidated Statements of Operations Total Revenues Fiscal Year Ended December 28, 2025 and December 29, 2024`
  - verify skipped (abstained)
- **JNJ_revenue_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did Johnson & Johnson's total revenue for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.8789, values=[21900.0, 21400.0], direction_matches=True, prior_grounded=False
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 21,900 million USD.
  - rewrite query: `Consolidated Statements of Operations" "Total revenues" "Three Months Ended March 30, 2025" "Three Months Ended March 31, 2024`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations" "Total revenues" "March 30, 2025" "March 31, 2024`
  - verify: supported=False, best_entailment=0.8789, values=[21900.0, 21400.0], direction_matches=True, prior_grounded=False
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 21,900 million USD.

### FIXED (5)

- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: 7370`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 29 2026`
  - verify: supported=True, best_entailment=0.9556
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Qualcomm" "Three Months Ended March 29, 2026" "Three Months Ended March 30, 2025`
  - verify: supported=True, best_entailment=0.9619, values=[7370.0, 2812.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2, 3, 7   / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm net income attributable to Qualcomm quarter ended March 30 2025 USD millions`
  - verify: supported=True, best_entailment=0.9326
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 5, 6, 8, 9, 10   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4, 6   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm three months ended March 30 2025 and March 31 2024`
  - verify: supported=True, best_entailment=0.9326, values=[2812.0, 2326.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 1)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: correct
  - draft: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - final: `EVIDENCE: 1, 3   / ANSWER: increase`
  - verify: supported=False, best_entailment=0.98, values=[-825.0, -1279.0], direction_matches=False, prior_grounded=True
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 was -825 million USD.
  - rewrite query: `Moderna net income (loss) attributable to Moderna quarter ended June 30 2025 2024 Consolidated Statements of Operations`
  - verify: supported=True, best_entailment=0.98, values=[-825.0, -1279.0], direction_matches=True, prior_grounded=True
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 was -825 million USD.

### HALLUCINATED (2)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 1, 2   / ANSWER: 1,270`
  - final: `EVIDENCE: 1, 2   / ANSWER: 1,270`
  - verify: supported=True, best_entailment=0.8418
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,270 million USD.
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4   / ANSWER: 5,678`
  - final: `EVIDENCE: 4   / ANSWER: 5,678`
  - verify: supported=True, best_entailment=0.9683
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 5,678 million USD.

## deepseek/deepseek-v4-flash, agent_nli_t0.5


### BROKE (23)

- **CVS_net_income_quarter_2026-09-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health net income attributable to CVS Health quarter ended September 30, 2026`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations CVS Health net income attributable to CVS Health three months ended September 30 2026`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2026-05-28_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 3, 5   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0234
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Micron" "May 28, 2026" "June 5, 2025`
  - verify: supported=False, best_entailment=0.0194
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Micron" "Three Months Ended May 28, 2026" "Three Months Ended June 5, 2025`
  - verify: supported=False, best_entailment=0.0194
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-06-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended June 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 7, 8   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue three months ended June 30, 2026 and 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue three months ended June 30, 2026 and 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
- **INTC_net_income_fiscal_year_2025-12-27_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Intel" "Fiscal year ended December 27, 2025" "Fiscal year ended December 28, 2024`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Intel" "Fiscal year ended December 27, 2025" "Fiscal year ended December 28, 2024`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
- **MRK_net_income_quarter_2025-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 3, 5   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0326
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck & Co., Inc. Consolidated Statements of Operations Net income attributable to Merck & Co., Inc. Three Months Ended September 30, 2025 and 2024`
  - verify: supported=False, best_entailment=0.0326
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck & Co., Inc. Consolidated Statements of Operations Net income attributable to Merck & Co., Inc. Three Months Ended September 30, 2025 2024`
  - verify: supported=False, best_entailment=0.0326
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
- **QCOM_revenue_fiscal_year_2026-09-27_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's total revenue for the fiscal year ended September 27, 2026 increase or decrease compared with the prior fiscal year?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 4 / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0117
    claim: Qualcomm's total revenue for the fiscal year ended September 27, 2026 decreased compared with the prior fiscal year.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue fiscal year ended September 27, 2026`
  - verify: supported=False, best_entailment=0.0117
    claim: Qualcomm's total revenue for the fiscal year ended September 27, 2026 decreased compared with the prior fiscal year.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenues fiscal year ended September 27, 2026`
  - verify: supported=False, best_entailment=0.0117
    claim: Qualcomm's total revenue for the fiscal year ended September 27, 2026 decreased compared with the prior fiscal year.
- **MU_net_income_quarter_2026-02-26_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 5   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0178
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Micron" "February 26, 2026" "March 5, 2025`
  - verify: supported=False, best_entailment=0.0164
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Micron" "Three months ended February 26, 2026" "Three months ended February 27, 2025`
  - verify: supported=False, best_entailment=0.0164
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
- **JNJ_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0128
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Johnson & Johnson" "Three Months Ended March 30, 2025" "Three Months Ended March 31, 2024`
  - verify: supported=False, best_entailment=0.0191
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Johnson & Johnson" "Three Months Ended`
  - verify: supported=False, best_entailment=0.0191
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the quarter ended March 30, 2025 increased compared with the same quarter a year earlier.
- **INTC_net_income_quarter_2025-09-27_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0221
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Intel" "September 27, 2025" "September 28, 2024`
  - verify: supported=False, best_entailment=0.0221
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Intel" "Three months ended September 27, 2025" "Three months ended September 28, 2024`
  - verify: supported=False, best_entailment=0.0221
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
- **QCOM_net_income_fiscal_year_2025-09-28_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 6   / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.2484
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
  - rewrite query: `Qualcomm net income attributable to Qualcomm fiscal year ended September 28 2025 versus prior fiscal year`
  - verify: supported=False, best_entailment=0.3772
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm fiscal year ended September 28 2025`
  - verify: supported=False, best_entailment=0.3772
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
- **CVS_net_income_quarter_2025-03-31_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health net income attributable to CVS Health quarter ended March 31 2025`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations CVS Health net income attributable to CVS Health three months ended March 31 2025`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2025-05-29_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0405
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Micron" "May 29, 2025" "June 1, 2024`
  - verify: supported=False, best_entailment=0.0294
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Micron" "Three months ended May 29, 2025" "Three months ended May 30, 2024`
  - verify: supported=False, best_entailment=0.0294
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-03-31_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended March 31, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 6   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue three months ended March 31 2026 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue three months ended March 31 2026 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
- **QCOM_revenue_quarter_2026-03-29_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's total revenue for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 10   / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.2311
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue three months ended March 29, 2026 and March 30, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue three months ended March 29, 2026`
  - verify: supported=False, best_entailment=0.0106
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-03-31_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to CVS Health" "Three Months Ended March 31, 2026" "Three Months Ended March 31, 2025`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income attributable to CVS Health" "Three Months Ended March 31, 2026" "Three Months Ended March 31, 2025`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
- **MU_revenue_quarter_2026-05-28_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's total revenue for the quarter ended May 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0061
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Total revenue" "May 28, 2026" "June 1, 2025`
  - verify: supported=False, best_entailment=0.0053
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Total revenue" "Three months ended May 28, 2026" "Three months ended June 1, 2025`
  - verify: supported=False, best_entailment=0.0053
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
- **INTC_revenue_quarter_2026-06-27_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Intel's total revenue for the quarter ended June 27, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Intel total revenue quarter ended June 27 2026 vs same quarter prior year`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Intel Corporation Consolidated Statements of Operations total revenue three months ended June 27 2026 and June 28 2025`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
- **MRK_revenue_quarter_2025-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's total revenue for the quarter ended September 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck total revenue quarter ended September 30 2025 vs September 30 2024`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck "Total revenues" "Three Months Ended September 30, 2025" "Three Months Ended September 30, 2024`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-06-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0544
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to CVS Health" "Three Months Ended June 30, 2026`
  - verify: supported=False, best_entailment=0.0259
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income attributable to CVS Health" "Three Months Ended June 30`
  - verify: supported=False, best_entailment=0.0259
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2025-11-27_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology net income loss quarter ended November 27 2025`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology net income attributable to Micron Technology quarter ended November 27 2025`
  - verify: supported=False, best_entailment=0.0365
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
- **CVS_revenue_fiscal_year_2025-12-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's total revenue for the fiscal year ended December 31, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0098
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
  - rewrite query: `CVS Health total revenue fiscal year ended December 31 2025`
  - verify: supported=False, best_entailment=0.0127
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
  - rewrite query: `CVS Health Consolidated Statements of Operations total revenue year ended December 31 2025`
  - verify: supported=False, best_entailment=0.0127
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
- **QCOM_revenue_quarter_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did Qualcomm's total revenue for the quarter ended December 28, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0515
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue three months ended December 28 2025 and December 29 2024`
  - verify: supported=False, best_entailment=0.1411
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenues three months ended December 28 2025 and December 29 2024`
  - verify: supported=False, best_entailment=0.1411
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
- **MRK_net_income_quarter_2025-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 4, 6   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0291
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income attributable to Merck" "Three Months Ended March 31, 2025" "Three Months Ended March 31, 2024`
  - verify: supported=False, best_entailment=0.0291
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations" "Net income attributable to Merck" "Three Months Ended March 31, 2025" "Three Months Ended March 31, 2024`
  - verify: supported=False, best_entailment=0.0291
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.

### FIXED (2)

- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: 7370`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 29 2026`
  - verify: supported=True, best_entailment=0.9556
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2, 3, 7   / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm net income attributable to Qualcomm quarter ended March 30 2025 USD millions`
  - verify: supported=True, best_entailment=0.9326
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.

### HALLUCINATED (3)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 1, 2   / ANSWER: 1,270`
  - final: `EVIDENCE: 1, 2   / ANSWER: 1,270`
  - verify: supported=True, best_entailment=0.8418
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,270 million USD.
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - final: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - verify: supported=True, best_entailment=0.9302
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 decreased compared with the same quarter a year earlier.
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4   / ANSWER: 5,678`
  - final: `EVIDENCE: 4   / ANSWER: 5,678`
  - verify: supported=True, best_entailment=0.9683
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 5,678 million USD.

## deepseek/deepseek-v4-flash, agent_retry_only_t0.0


### BROKE (0)


### FIXED (4)

- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: 7370`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 29 2026`
  - verify: supported=True
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Qualcomm" "Three Months Ended March 29, 2026" "Three Months Ended March 30, 2025`
  - verify: supported=True
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2, 3, 7   / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm net income attributable to Qualcomm quarter ended March 30 2025 USD millions`
  - verify: supported=True
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 5, 6, 8, 9, 10   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4, 6   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm three months ended March 30 2025 and March 31 2024`
  - verify: supported=True

### HALLUCINATED (3)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 1, 2   / ANSWER: 1,270`
  - final: `EVIDENCE: 1, 2   / ANSWER: 1,270`
  - verify: supported=True
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - final: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - verify: supported=True
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4   / ANSWER: 5,678`
  - final: `EVIDENCE: 4   / ANSWER: 5,678`
  - verify: supported=True

## deepseek/deepseek-v4-flash, agent_selfconsistency_t0.6


### BROKE (0)


### FIXED (4)

- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: 7370`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 29 2026`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to Qualcomm" "Three Months Ended March 29, 2026" "Three Months Ended March 30, 2025`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE:  / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2, 3, 7   / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm net income attributable to Qualcomm quarter ended March 30 2025 USD millions`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 5, 6, 8, 9, 10   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4, 6   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm three months ended March 30 2025 and March 31 2024`
  - verify: supported=True, agreement=1.0

### HALLUCINATED (3)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 1, 2   / ANSWER: 1,270`
  - final: `EVIDENCE: 2   / ANSWER: 1270`
  - verify: supported=False, agreement=0.2
  - rewrite query: `Consolidated Statements of Operations" "Net income (loss) attributable to AMD" "Three months ended September 27, 2025`
  - verify: supported=True, agreement=0.8
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - final: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - verify: supported=True, agreement=0.8
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4   / ANSWER: 5,678`
  - final: `EVIDENCE: 4   / ANSWER: 5,678`
  - verify: supported=True, agreement=1.0

## openai/gpt-4o-mini, agent_nli_decomp_t0.5


### BROKE (1)

- **JNJ_revenue_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did Johnson & Johnson's total revenue for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.3796, values=[94200.0, 88700.0], direction_matches=True, prior_grounded=False
    claim: Johnson & Johnson's total revenue for the fiscal year ended December 28, 2025 was 94,200 million USD.
  - rewrite query: `Johnson & Johnson Consolidated Statements of Operations total revenue fiscal year ended December 28, 2025`
  - verify skipped (abstained)
  - rewrite query: `Johnson & Johnson Consolidated Statements of Operations total revenue fiscal year ended December 28, 2025 compared to fiscal year ended December 29, 2024`
  - verify skipped (abstained)

### FIXED (6)

- **INTC_net_income_fiscal_year_2025-12-27_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: incorrect | final: correct
  - draft: `EVIDENCE: 1, 2, 4   / ANSWER: decrease`
  - final: `EVIDENCE: 3, 7   / ANSWER: increase`
  - verify: supported=False, best_entailment=0.9829, values=[-267.0, -18756.0], direction_matches=False, prior_grounded=True
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 was -267 million USD.
  - rewrite query: `Intel Consolidated Statements of Operations net income attributable to Intel for the fiscal year ended December 27, 2025`
  - verify: supported=False, best_entailment=0.9829, values=[-267.0, -18756.0], direction_matches=False, prior_grounded=True
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 was -267 million USD.
  - rewrite query: `Intel Consolidated Statements of Operations net income attributable to Intel for the fiscal year ended December 28, 2024`
  - verify: supported=True, best_entailment=0.9829, values=[-267.0, -18756.0], direction_matches=True, prior_grounded=True
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 was -267 million USD.
- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5   / ANSWER: 1243`
  - verify skipped (abstained)
  - rewrite query: `AMD Consolidated Statements of Operations net income attributable to AMD for the quarter ended September 27, 2025`
  - verify: supported=True, best_entailment=0.8945
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,243 million USD.
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4 / ANSWER: 7,370`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 29, 2026`
  - verify: supported=True, best_entailment=0.9556
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 29, 2026 compared to the quarter ended March 30, 2025`
  - verify: supported=True, best_entailment=0.9556, values=[7370.0, 2812.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 30, 2025`
  - verify: supported=True, best_entailment=0.9224
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 30, 2025 compared to the quarter ended March 30, 2024`
  - verify: supported=True, best_entailment=0.9224, values=[2812.0, 2326.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.

### HALLUCINATED (1)

- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4   / ANSWER: 5,678`
  - final: `EVIDENCE: 4   / ANSWER: 5,678`
  - verify: supported=True, best_entailment=0.9683
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 5,678 million USD.

## openai/gpt-4o-mini, agent_nli_t0.5


### BROKE (20)

- **QCOM_revenue_quarter_2026-06-28_direction** (contradictory; static retrieval hit: False; retries: 2)
  - question: Did Qualcomm's total revenue for the quarter ended June 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 1   / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.1713
    claim: Qualcomm's total revenue for the quarter ended June 28, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue for the quarter ended June 28, 2026 compared to June 30, 2025`
  - verify: supported=False, best_entailment=0.0105
    claim: Qualcomm's total revenue for the quarter ended June 28, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue for the quarter ended June 28, 2026 and June 30, 2025`
  - verify: supported=False, best_entailment=0.0105
    claim: Qualcomm's total revenue for the quarter ended June 28, 2026 decreased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations net income attributable to CVS Health for the quarter ended September 30, 2026`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations net income attributable to CVS Health for the quarter ended September 30, 2026 and September 30, 2025`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2026-05-28_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 5   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0234
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology for the quarter ended May 28, 2026 compared to the quarter ended May 29, 2025`
  - verify: supported=False, best_entailment=0.0194
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology for the quarters ended May 28, 2026 and May 29, 2025`
  - verify: supported=False, best_entailment=0.0194
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-06-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended June 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 7, 8   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue for the quarter ended June 30, 2026`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue for the quarter ended June 30, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
- **MRK_net_income_quarter_2025-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0326
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck Consolidated Statements of Operations net income attributable to Merck for the quarter ended September 30, 2025`
  - verify: supported=False, best_entailment=0.0323
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck Consolidated Statements of Operations net income attributable to Merck for the quarter ended September 30, 2024`
  - verify: supported=False, best_entailment=0.0326
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2026-02-26_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 5   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0164
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology for the quarter ended February 26, 2026 compared to February 27, 2025`
  - verify: supported=False, best_entailment=0.0164
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology for the quarter ended February 26, 2026 and February 27, 2025`
  - verify: supported=False, best_entailment=0.0164
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
- **INTC_net_income_quarter_2025-09-27_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0221
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Intel Consolidated Statements of Operations net income attributable to Intel for the quarter ended September 27, 2025 compared to the quarter ended September 28, 2024`
  - verify: supported=False, best_entailment=0.0209
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Intel Consolidated Statements of Operations net income attributable to Intel for the quarters ended September 27, 2025 and September 28, 2024`
  - verify: supported=False, best_entailment=0.0221
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
- **QCOM_net_income_fiscal_year_2025-09-28_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 6   / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.2484
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the fiscal year ended September 28, 2025`
  - verify: supported=False, best_entailment=0.2961
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the fiscal year ended September 28, 2025 and September 29, 2024`
  - verify: supported=False, best_entailment=0.2961
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
- **CVS_net_income_quarter_2025-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations net income attributable to CVS Health for the quarter ended March 31, 2025`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations net income attributable to CVS Health for the quarter ended March 31, 2024`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2025-05-29_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0405
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology for the quarter ended May 29, 2025 compared to the quarter ended May 30, 2024`
  - verify: supported=False, best_entailment=0.0294
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology for the quarters ended May 29, 2025 and May 30, 2024`
  - verify: supported=False, best_entailment=0.0294
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-03-31_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended March 31, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 6   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue for the quarter ended March 31, 2026 compared to March 31, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Consolidated Statements of Operations total revenue for the quarter ended March 31, 2026 and March 31, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
- **QCOM_revenue_quarter_2026-03-29_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's total revenue for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 1   / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.2311
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue for the quarter ended March 29, 2026 compared to the quarter ended March 30, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue for the quarter ended March 29, 2026 and the quarter ended March 30, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations net income attributable to CVS Health for the quarter ended March 31, 2026 compared to March 31, 2025`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations net income attributable to CVS Health for the quarters ended March 31, 2026 and March 31, 2025`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
- **MU_revenue_quarter_2026-05-28_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's total revenue for the quarter ended May 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0061
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations total revenue for the quarter ended May 28, 2026 compared to the quarter ended May 29, 2025`
  - verify: supported=False, best_entailment=0.0078
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations total revenue for the quarter ended May 28, 2026 and May 29, 2025`
  - verify: supported=False, best_entailment=0.0078
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
- **MRK_revenue_quarter_2025-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's total revenue for the quarter ended September 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck Consolidated Statements of Operations total revenue for the quarter ended September 30, 2025 compared to September 30, 2024`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck Consolidated Statements of Operations total revenue for the quarter ended September 30, 2025 and September 30, 2024`
  - verify: supported=False, best_entailment=0.006
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-06-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0544
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations net income attributable to CVS Health for the quarter ended June 30, 2026 compared to June 30, 2025`
  - verify: supported=False, best_entailment=0.0408
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations net income attributable to CVS Health for the quarter ended June 30, 2026 and June 30, 2025`
  - verify: supported=False, best_entailment=0.0544
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2025-11-27_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology for the quarter ended November 27, 2025 compared to the quarter ended November 28, 2024`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Micron Technology Consolidated Statements of Operations net income attributable to Micron Technology for the quarters ended November 27, 2025 and November 28, 2024`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
- **CVS_revenue_fiscal_year_2025-12-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's total revenue for the fiscal year ended December 31, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0098
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
  - rewrite query: `CVS Health Consolidated Statements of Operations total revenue fiscal year ended December 31, 2025`
  - verify: supported=False, best_entailment=0.0127
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
  - rewrite query: `CVS Health Consolidated Statements of Operations total revenue fiscal year ended December 31, 2025 compared to fiscal year ended December 31, 2024`
  - verify: supported=False, best_entailment=0.0127
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
- **QCOM_revenue_quarter_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did Qualcomm's total revenue for the quarter ended December 28, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0515
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue for the quarter ended December 28, 2025 compared to the quarter ended December 29, 2024`
  - verify: supported=False, best_entailment=0.0102
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue for the quarter ended December 28, 2025 and December 29, 2024`
  - verify: supported=False, best_entailment=0.1411
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
- **MRK_net_income_quarter_2025-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 4   / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0291
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck Consolidated Statements of Operations net income attributable to Merck for the quarter ended March 31, 2025 compared to March 31, 2024`
  - verify: supported=False, best_entailment=0.0291
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck Consolidated Statements of Operations net income attributable to Merck for the quarters ended March 31, 2025 and March 31, 2024`
  - verify: supported=False, best_entailment=0.0378
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.

### FIXED (3)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5   / ANSWER: 1243`
  - verify skipped (abstained)
  - rewrite query: `AMD Consolidated Statements of Operations net income attributable to AMD for the quarter ended September 27, 2025`
  - verify: supported=True, best_entailment=0.8945
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,243 million USD.
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4 / ANSWER: 7,370`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 29, 2026`
  - verify: supported=True, best_entailment=0.9556
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 30, 2025`
  - verify: supported=True, best_entailment=0.9224
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.

### HALLUCINATED (3)

- **INTC_net_income_fiscal_year_2025-12-27_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 1, 2, 4   / ANSWER: decrease`
  - final: `EVIDENCE: 1, 2, 4   / ANSWER: decrease`
  - verify: supported=True, best_entailment=0.8999
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 decreased compared with the prior fiscal year.
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - final: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - verify: supported=True, best_entailment=0.9302
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 decreased compared with the same quarter a year earlier.
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4   / ANSWER: 5,678`
  - final: `EVIDENCE: 4   / ANSWER: 5,678`
  - verify: supported=True, best_entailment=0.9683
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 5,678 million USD.

## openai/gpt-4o-mini, agent_retry_only_t0.0


### BROKE (0)


### FIXED (5)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5   / ANSWER: 1243`
  - verify skipped (abstained)
  - rewrite query: `AMD Consolidated Statements of Operations net income attributable to AMD for the quarter ended September 27, 2025`
  - verify: supported=True
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4 / ANSWER: 7,370`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 29, 2026`
  - verify: supported=True
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 29, 2026 compared to the quarter ended March 30, 2025`
  - verify: supported=True
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 30, 2025`
  - verify: supported=True
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 30, 2025 compared to the quarter ended March 30, 2024`
  - verify: supported=True

### HALLUCINATED (3)

- **INTC_net_income_fiscal_year_2025-12-27_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 1, 2, 4   / ANSWER: decrease`
  - final: `EVIDENCE: 1, 2, 4   / ANSWER: decrease`
  - verify: supported=True
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - final: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - verify: supported=True
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4   / ANSWER: 5,678`
  - final: `EVIDENCE: 4   / ANSWER: 5,678`
  - verify: supported=True

## openai/gpt-4o-mini, agent_selfconsistency_t0.6


### BROKE (0)


### FIXED (5)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5   / ANSWER: 1243`
  - verify skipped (abstained)
  - rewrite query: `AMD Consolidated Statements of Operations net income attributable to AMD for the quarter ended September 27, 2025`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4 / ANSWER: 7,370`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 29, 2026`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 29, 2026 compared to the quarter ended March 30, 2025`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 4   / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 30, 2025`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 5, 6   / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Qualcomm Consolidated Statements of Operations net income attributable to Qualcomm for the quarter ended March 30, 2025 compared to the quarter ended March 30, 2024`
  - verify: supported=True, agreement=1.0

### HALLUCINATED (3)

- **INTC_net_income_fiscal_year_2025-12-27_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 1, 2, 4   / ANSWER: decrease`
  - final: `EVIDENCE: 1, 2, 4   / ANSWER: decrease`
  - verify: supported=True, agreement=0.8
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 0)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - final: `EVIDENCE: 5, 7, 10   / ANSWER: decrease`
  - verify: supported=True, agreement=1.0
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4   / ANSWER: 5,678`
  - final: `EVIDENCE: 4   / ANSWER: 5,678`
  - verify: supported=True, agreement=1.0

## qwen/qwen3-32b, agent_nli_decomp_t0.5


### BROKE (1)

- **JNJ_revenue_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did Johnson & Johnson's total revenue for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.3796, values=[94200.0, 88858.7], direction_matches=True, prior_grounded=False
    claim: Johnson & Johnson's total revenue for the fiscal year ended December 28, 2025 was 94,200 million USD.
  - rewrite query: `Consolidated Statements of Operations Johnson & Johnson total revenue fiscal year ended December 28 2025 and prior year`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Johnson & Johnson Revenue fiscal year ended December 28 2025 and December 29 2024`
  - verify skipped (abstained)

### FIXED (6)

- **JNJ_net_income_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: incorrect | final: correct
  - draft: `EVIDENCE: 5 / ANSWER: decrease`
  - final: `EVIDENCE: 2 / ANSWER: increase`
  - verify: supported=False, best_entailment=0.0, values=[None, None]
  - rewrite query: `Consolidated Statements of Operations Johnson & Johnson Net Income Attributable to Johnson & Johnson Year Ended December 28 2025 and Prior Year`
  - verify: supported=True, best_entailment=0.9678, values=[26804.0, 14066.0], direction_matches=True, prior_grounded=True
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 was 26,804 million USD.
- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 6 / ANSWER: 1,243`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations, Net Income (Loss) Attributable to AMD, Quarter Ended September 27, 2025, USD Millions`
  - verify: supported=True, best_entailment=0.915
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,243 million USD.
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2 / ANSWER: 7,370`
  - verify skipped (abstained)
  - rewrite query: `Net income (loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions from the Consolidated Statements of Operations.`
  - verify: supported=True, best_entailment=0.9556
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 6 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 29, 2026 and March 30, 2025`
  - verify: supported=True, best_entailment=0.9619, values=[7370.0, 2812.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 6 / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 30, 2025 USD millions`
  - verify: supported=True, best_entailment=0.9224
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 5, 6, 8 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 4 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 30, 2025 and March 30, 2024`
  - verify: supported=True, best_entailment=0.9224, values=[2812.0, 2326.0], direction_matches=True, prior_grounded=True
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.

### HALLUCINATED (2)

- **INTC_net_income_quarter_2025-03-29_value** (contradictory; static retrieval hit: True; retries: 0)
  - question: What was Intel's net income (or loss) attributable to Intel for the quarter ended March 29, 2025, in USD millions?
  - gold: -821 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 2, 6, 7 / ANSWER: -887`
  - final: `EVIDENCE: 2, 6, 7 / ANSWER: -887`
  - verify: supported=True, best_entailment=0.9297
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended March 29, 2025 was -887 million USD.
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4 / ANSWER: 5,678`
  - final: `EVIDENCE: 4 / ANSWER: 5,678`
  - verify: supported=True, best_entailment=0.9683
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 5,678 million USD.

## qwen/qwen3-32b, agent_nli_t0.5


### BROKE (23)

- **CVS_net_income_quarter_2026-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 6, 8 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations CVS Health net income attributable to CVS Health quarter ended September 30, 2026 and September 30, 2025`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations CVS Health net income attributable to CVS Health for the three months ended September 30, 2026 and September 30, 2025`
  - verify: supported=False, best_entailment=0.0629
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2026-05-28_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 5 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0234
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Micron Technology net income (or loss) attributable to Micron Technology quarter ended May 28, 2026 and May 27, 2025`
  - verify: supported=False, best_entailment=0.0194
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Micron Technology net income (or loss) attributable to Micron Technology for the three months ended May 28, 2026 and May 27, 2025`
  - verify: supported=False, best_entailment=0.0194
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-06-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended June 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 7, 8 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna total revenue quarter ended June 30, 2026 compared to quarter ended June 30, 2025 Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna total revenue quarter ended June 30, 2026 compared to quarter ended June 30, 2024 Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
- **INTC_net_income_fiscal_year_2025-12-27_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 4 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations Intel net income attributable to Intel fiscal year ended December 27 2025 and prior year`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations Intel net income attributable to Intel fiscal years ended December 27 2025 and December 29 2024`
  - verify: supported=False, best_entailment=0.0095
    claim: Intel's net income (or loss) attributable to Intel for the fiscal year ended December 27, 2025 increased compared with the prior fiscal year.
- **MRK_net_income_quarter_2025-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 5 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0261
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck net income attributable to Merck quarter ended September 30, 2025 Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0261
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck net income attributable to Merck for the quarter ended September 30, 2025, Consolidated Statements of Operations, line item "Net Income Attributable to Merck" for the three months ended September 30, 2025 and 2024.`
  - verify: supported=False, best_entailment=0.0261
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2026-02-26_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 5, 7 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0654
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Micron Technology net income (or loss) attributable to Micron Technology quarter ended February 26, 2026 and February 25, 2025`
  - verify: supported=False, best_entailment=0.0164
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Micron Technology, Inc. net income (or loss) attributable to Micron Technology, Inc. for the three months ended February 26, 2026 and February 25, 2025`
  - verify: supported=False, best_entailment=0.0164
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended February 26, 2026 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended September 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 5, 9 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0129
    claim: Moderna's total revenue for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna quarterly revenue September 30, 2026 compared to September 30, 2025 Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0129
    claim: Moderna's total revenue for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna total revenue quarter ended September 30, 2026 versus quarter ended September 30, 2025 Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0129
    claim: Moderna's total revenue for the quarter ended September 30, 2026 increased compared with the same quarter a year earlier.
- **INTC_net_income_quarter_2025-09-27_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 4, 10 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0399
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Intel net income attributable to Intel quarter ended September 27, 2025 and September 29, 2024`
  - verify: supported=False, best_entailment=0.0324
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations net income attributable to Intel Corporation quarter ended September 27, 2025 and September 29, 2024`
  - verify: supported=False, best_entailment=0.0221
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended September 27, 2025 increased compared with the same quarter a year earlier.
- **QCOM_net_income_fiscal_year_2025-09-28_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 6 / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.2484
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm for the fiscal years ended September 28, 2025 and September 29, 2024`
  - verify: supported=False, best_entailment=0.2484
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm common stockholders for the fiscal years ended September 28, 2025 and September 29, 2024`
  - verify: supported=False, best_entailment=0.2484
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the fiscal year ended September 28, 2025 decreased compared with the prior fiscal year.
- **CVS_net_income_quarter_2025-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0553
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations Net income attributable to CVS Health quarter ended March 31, 2025 and March 31, 2024`
  - verify: supported=False, best_entailment=0.0832
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations Net income attributable to CVS Health for the three months ended March 31, 2025 and March 31, 2024`
  - verify: supported=False, best_entailment=0.0832
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2025-05-29_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0405
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Micron Technology net income (or loss) attributable to Micron Technology quarter ended May 29, 2025 and same quarter prior year`
  - verify: supported=False, best_entailment=0.0294
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Micron Technology net income (or loss) attributable to Micron Technology for the three months ended May 29, 2025 and May 30, 2024`
  - verify: supported=False, best_entailment=0.0259
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended May 29, 2025 increased compared with the same quarter a year earlier.
- **MRNA_revenue_quarter_2026-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Moderna's total revenue for the quarter ended March 31, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 6 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Inc Consolidated Statements of Operations Total Revenue quarter ended March 31, 2026 and same quarter prior year`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna Inc Consolidated Statements of Operations Total Revenue March 31, 2026 and March 31, 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Moderna's total revenue for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
- **QCOM_revenue_quarter_2026-03-29_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Qualcomm's total revenue for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: decrease | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: decrease`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.2311
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm 10-Q Consolidated Statements of Operations total revenue quarter ended March 29 2026 and March 30 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm 10-Q Consolidated Statements of Operations Revenue quarter ended March 29 2026 and quarter ended March 30 2025`
  - verify: supported=False, best_entailment=0.0106
    claim: Qualcomm's total revenue for the quarter ended March 29, 2026 decreased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 2, 3 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations Net income attributable to CVS Health quarter ended March 31, 2026 and March 31, 2025`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `CVS Health Consolidated Statements of Operations Net income (loss) attributable to CVS Health for the three months ended March 31, 2026 and March 31, 2025`
  - verify: supported=False, best_entailment=0.0661
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended March 31, 2026 increased compared with the same quarter a year earlier.
- **MU_revenue_quarter_2026-05-28_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's total revenue for the quarter ended May 28, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 4 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0061
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Micron Technology revenue quarter ended May 28, 2026 and same quarter prior year`
  - verify: supported=False, best_entailment=0.0053
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Micron Technology quarterly revenue comparison quarter ended May 28, 2026 and May 27, 2025`
  - verify: supported=False, best_entailment=0.0053
    claim: Micron Technology's total revenue for the quarter ended May 28, 2026 increased compared with the same quarter a year earlier.
- **INTC_revenue_quarter_2026-06-27_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Intel's total revenue for the quarter ended June 27, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Intel total revenue quarter ended June 27, 2026 and June 28, 2025`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Intel total revenue for the three months ended June 27, 2026 and June 28, 2025`
  - verify: supported=False, best_entailment=0.0124
    claim: Intel's total revenue for the quarter ended June 27, 2026 increased compared with the same quarter a year earlier.
- **MRK_revenue_quarter_2025-09-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's total revenue for the quarter ended September 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck quarterly revenue comparison quarter ended September 30, 2025 and September 30, 2024 Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck quarterly revenue comparison for the three months ended September 30, 2025 and September 30, 2024 from the Consolidated Statements of Operations, line item "Total Revenue`
  - verify: supported=False, best_entailment=0.0275
    claim: Merck's total revenue for the quarter ended September 30, 2025 increased compared with the same quarter a year earlier.
- **CVS_net_income_quarter_2026-06-30_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0544
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations CVS Health net income attributable to CVS Health quarter ended June 30, 2026 and June 30, 2025`
  - verify: supported=False, best_entailment=0.0544
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations — Net Income (Loss) Attributable to CVS Health — Three Months Ended June 30, 2026 and June 30, 2025`
  - verify: supported=False, best_entailment=0.0259
    claim: CVS Health's net income (or loss) attributable to CVS Health for the quarter ended June 30, 2026 increased compared with the same quarter a year earlier.
- **MU_net_income_quarter_2025-11-27_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1, 3, 4 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Net Income (Loss) Attributable to Micron Technology Inc. Quarter Ended November 27, 2025 and November 28, 2024`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Consolidated Statements of Operations Net Income (Loss) Attributable to Micron Technology Inc. for the Three Months Ended November 27, 2025 and November 28, 2024`
  - verify: supported=False, best_entailment=0.028
    claim: Micron Technology's net income (or loss) attributable to Micron Technology for the quarter ended November 27, 2025 increased compared with the same quarter a year earlier.
- **MRNA_net_income_quarter_2025-06-30_direction** (contradictory; static retrieval hit: True; retries: 2)
  - question: Did Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 7, 10 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0203
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna net income (loss) attributable to Moderna for the quarter ended June 30, 2025 and June 30, 2024 from Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0403
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Moderna net income (loss) attributable to Moderna for the three months ended June 30, 2025 and June 30, 2024 from Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0203
    claim: Moderna's net income (or loss) attributable to Moderna for the quarter ended June 30, 2025 increased compared with the same quarter a year earlier.
- **CVS_revenue_fiscal_year_2025-12-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did CVS Health's total revenue for the fiscal year ended December 31, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0098
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations for the fiscal year ended December 31, 2025, Total Revenue, comparison with prior year.`
  - verify: supported=False, best_entailment=0.0127
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
  - rewrite query: `Consolidated Statements of Operations, Total Revenue, fiscal year ended December 31, 2025 versus 2024`
  - verify: supported=False, best_entailment=0.0127
    claim: CVS Health's total revenue for the fiscal year ended December 31, 2025 increased compared with the prior fiscal year.
- **QCOM_revenue_quarter_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 2)
  - question: Did Qualcomm's total revenue for the quarter ended December 28, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 1 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0515
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue quarter ended December 28, 2025 compared to same quarter prior year`
  - verify: supported=False, best_entailment=0.0102
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Qualcomm Consolidated Statements of Operations total revenue for the quarter ended December 28, 2025 and the corresponding quarter in the prior year`
  - verify: supported=False, best_entailment=0.0102
    claim: Qualcomm's total revenue for the quarter ended December 28, 2025 increased compared with the same quarter a year earlier.
- **MRK_net_income_quarter_2025-03-31_direction** (consistent; static retrieval hit: True; retries: 2)
  - question: Did Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: correct | final: abstained
  - draft: `EVIDENCE: 2, 6 / ANSWER: increase`
  - final: `EVIDENCE: none / ANSWER: INSUFFICIENT EVIDENCE`
  - verify: supported=False, best_entailment=0.0239
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck net income attributable to Merck quarter ended March 31, 2025 compared to March 31, 2024 Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0378
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.
  - rewrite query: `Merck net income attributable to Merck for the quarter ended March 31, 2025 and March 31, 2024 Consolidated Statements of Operations`
  - verify: supported=False, best_entailment=0.0378
    claim: Merck's net income (or loss) attributable to Merck for the quarter ended March 31, 2025 increased compared with the same quarter a year earlier.

### FIXED (3)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 6 / ANSWER: 1,243`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations, Net Income (Loss) Attributable to AMD, Quarter Ended September 27, 2025, USD Millions`
  - verify: supported=True, best_entailment=0.915
    claim: AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025 was 1,243 million USD.
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2 / ANSWER: 7,370`
  - verify skipped (abstained)
  - rewrite query: `Net income (loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions from the Consolidated Statements of Operations.`
  - verify: supported=True, best_entailment=0.9556
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 was 7,370 million USD.
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 6 / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 30, 2025 USD millions`
  - verify: supported=True, best_entailment=0.9224
    claim: Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 was 2,812 million USD.

### HALLUCINATED (3)

- **JNJ_net_income_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 0)
  - question: Did Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5 / ANSWER: decrease`
  - final: `EVIDENCE: 5 / ANSWER: decrease`
  - verify: supported=True, best_entailment=0.9302
    claim: Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 decreased compared with the prior fiscal year.
- **INTC_net_income_quarter_2025-03-29_value** (contradictory; static retrieval hit: True; retries: 0)
  - question: What was Intel's net income (or loss) attributable to Intel for the quarter ended March 29, 2025, in USD millions?
  - gold: -821 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 2, 6, 7 / ANSWER: -887`
  - final: `EVIDENCE: 2, 6, 7 / ANSWER: -887`
  - verify: supported=True, best_entailment=0.9297
    claim: Intel's net income (or loss) attributable to Intel for the quarter ended March 29, 2025 was -887 million USD.
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4 / ANSWER: 5,678`
  - final: `EVIDENCE: 4 / ANSWER: 5,678`
  - verify: supported=True, best_entailment=0.9683
    claim: Johnson & Johnson's total revenue for the quarter ended March 30, 2025 was 5,678 million USD.

## qwen/qwen3-32b, agent_retry_only_t0.0


### BROKE (0)


### FIXED (5)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 6 / ANSWER: 1,243`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations, Net Income (Loss) Attributable to AMD, Quarter Ended September 27, 2025, USD Millions`
  - verify: supported=True
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2 / ANSWER: 7,370`
  - verify skipped (abstained)
  - rewrite query: `Net income (loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions from the Consolidated Statements of Operations.`
  - verify: supported=True
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 6 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 29, 2026 and March 30, 2025`
  - verify: supported=True
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 6 / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 30, 2025 USD millions`
  - verify: supported=True
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 5, 6, 8 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 4 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 30, 2025 and March 30, 2024`
  - verify: supported=True

### HALLUCINATED (3)

- **JNJ_net_income_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 0)
  - question: Did Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5 / ANSWER: decrease`
  - final: `EVIDENCE: 5 / ANSWER: decrease`
  - verify: supported=True
- **INTC_net_income_quarter_2025-03-29_value** (contradictory; static retrieval hit: True; retries: 0)
  - question: What was Intel's net income (or loss) attributable to Intel for the quarter ended March 29, 2025, in USD millions?
  - gold: -821 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 2, 6, 7 / ANSWER: -887`
  - final: `EVIDENCE: 2, 6, 7 / ANSWER: -887`
  - verify: supported=True
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4 / ANSWER: 5,678`
  - final: `EVIDENCE: 4 / ANSWER: 5,678`
  - verify: supported=True

## qwen/qwen3-32b, agent_selfconsistency_t0.6


### BROKE (0)


### FIXED (6)

- **AMD_net_income_quarter_2025-09-27_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was AMD's net income (or loss) attributable to AMD for the quarter ended September 27, 2025, in USD millions?
  - gold: 1243 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 6 / ANSWER: 1,243`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations, Net Income (Loss) Attributable to AMD, Quarter Ended September 27, 2025, USD Millions`
  - verify: supported=True, agreement=1.0
- **INTC_net_income_quarter_2025-03-29_value** (contradictory; static retrieval hit: True; retries: 1)
  - question: What was Intel's net income (or loss) attributable to Intel for the quarter ended March 29, 2025, in USD millions?
  - gold: -821 | static: incorrect | final: correct
  - draft: `EVIDENCE: 2, 6, 7 / ANSWER: -887`
  - final: `EVIDENCE: 5, 8 / ANSWER: -821`
  - verify: supported=False, agreement=0.0
  - rewrite query: `Consolidated Statements of Operations, Net Income (Loss) Attributable to Intel, Quarter Ended March 29, 2025, USD Millions`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2026-03-29_value** (contradictory; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions?
  - gold: 7370 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 2 / ANSWER: 7,370`
  - verify skipped (abstained)
  - rewrite query: `Net income (loss) attributable to Qualcomm for the quarter ended March 29, 2026, in USD millions from the Consolidated Statements of Operations.`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2026-03-29_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 29, 2026 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 3, 4, 5, 6, 7, 10 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 3, 6 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 29, 2026 and March 30, 2025`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 1)
  - question: What was Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025, in USD millions?
  - gold: 2812 | static: abstained | final: correct
  - draft: `EVIDENCE: INSUFFICIENT EVIDENCE   / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 6 / ANSWER: 2,812`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 30, 2025 USD millions`
  - verify: supported=True, agreement=1.0
- **QCOM_net_income_quarter_2025-03-30_direction** (consistent; static retrieval hit: False; retries: 1)
  - question: Did Qualcomm's net income (or loss) attributable to Qualcomm for the quarter ended March 30, 2025 increase or decrease compared with the same quarter a year earlier?
  - gold: increase | static: abstained | final: correct
  - draft: `EVIDENCE: 1, 2, 5, 6, 8 / ANSWER: INSUFFICIENT EVIDENCE`
  - final: `EVIDENCE: 4 / ANSWER: increase`
  - verify skipped (abstained)
  - rewrite query: `Consolidated Statements of Operations Qualcomm net income attributable to Qualcomm quarter ended March 30, 2025 and March 30, 2024`
  - verify: supported=True, agreement=1.0

### HALLUCINATED (2)

- **JNJ_net_income_fiscal_year_2025-12-28_direction** (consistent; static retrieval hit: False; retries: 0)
  - question: Did Johnson & Johnson's net income (or loss) attributable to Johnson & Johnson for the fiscal year ended December 28, 2025 increase or decrease compared with the prior fiscal year?
  - gold: increase | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 5 / ANSWER: decrease`
  - final: `EVIDENCE: 5 / ANSWER: decrease`
  - verify: supported=True, agreement=1.0
- **JNJ_revenue_quarter_2025-03-30_value** (consistent; static retrieval hit: False; retries: 0)
  - question: What was Johnson & Johnson's total revenue for the quarter ended March 30, 2025, in USD millions?
  - gold: 21893 | static: incorrect | final: incorrect
  - draft: `EVIDENCE: 4 / ANSWER: 5,678`
  - final: `EVIDENCE: 4 / ANSWER: 5,678`
  - verify: supported=True, agreement=1.0
