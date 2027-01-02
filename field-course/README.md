# Can you trust an AI summary of a market order?

By Adrian Dunkley · [AI for Caribbeans](../README.md)

The stallholder has set aside two boxes of mangoes. Your cousin gets a voice note asking for two dozen. The assistant writes “two boxes confirmed”. You have a correct number and the wrong unit. The sale can still go wrong.

This short course follows one invented Saturday order in Saint Lucia. You can use paper, the [practice notebook](practice.ipynb) or the [Python script](practice.py). Try each exercise before looking at the worked answer. For the script, use Python 3.10 or later and run `python3 field-course/practice.py` from the repository root. For the script, use Python 3.10 or later and run `python3 field-course/practice.py` from the repository root. For the script, use Python 3.10 or later and run `python3 field-course/practice.py` from the repository root. For the script, use Python 3.10 or later and run `python3 field-course/practice.py` from the repository root. For the script, use Python 3.10 or later and run `python3 field-course/practice.py` from the repository root. No model account or customer data is required.

## Contents

1. [Read an order without making a promise](#1-read-an-order)
2. [Test a suspiciously good result](#2-test-the-result)
3. [Correct the process at the stall](#3-change-the-handover)
4. [Prompt cards, printable checklist and a second order](market-sheet.md)
5. [Sources and course links](#further-study)

![A number without a unit cannot settle a market order. Compare the quantity and pack size, then ask before changing the order.](decision.svg)

## 1. Read an order

**Buyer.** “Keep two dozen mangoes for Saturday morning. No green ones this time. If you have enough for another dozen, tell me first.”

**Packing card.** A box holds 18 mangoes. The stall has two packed boxes. Of those 36 mangoes, eight are still green. The seller can open the boxes.

**AI draft.** “Two boxes of ripe mangoes confirmed for collection at 8 a.m. on Saturday. An extra dozen will be included if available.”

Draw a line under every statement that changes the buyer’s request. A younger learner can use 36 counters and turn eight over. Put the order on one side of the table and everything left on the other.

**Worked answer.** Two dozen means 24. The stall has 28 eligible fruit if the seller checks the eight green ones and the remaining 28 meet the buyer’s requirement. Four eligible fruit remain after setting aside 24. Two boxes would give the buyer 12 more mangoes than requested. No one agreed to 8 a.m. A request to hear about extras gives no permission to increase the order.

Try a reply. “You asked for 24 mangoes for Saturday morning, with no green ones. What time would suit you? We’ll ask before adding any more.” The seller still needs to check the fruit before confirming the sale.

## 2. Test the result

A relative builds a tool that flags an order when a person should review it. On eight invented messages the stallholder marks three that need a call. The tool flags three too. Can you declare a match?

| Message | Needs a call | Tool flags it | Reason in the answer key |
| --- | --- | --- | --- |
| A | Yes | Yes | Boxes or dozens unclear |
| B | No | No | Quantity and timing complete |
| C | Yes | No | Two different pickup times |
| D | No | Yes | A greeting confused the tool |
| E | No | No | Exact quantity agreed |
| F | Yes | Yes | Substitution requires permission |
| G | No | No | Collection confirmed |
| H | No | No | No change requested |

The two lists disagree on C and D. The tool is right on six of eight messages, or 75%. **Precision** asks how many flags were useful. Two out of three were. **Recall** asks how many necessary calls the tool caught. Again it caught two out of three. Matching totals hid a missed customer and an unnecessary interruption.

Predict the result if you flag every message. You will catch all three necessary calls, but only three of eight flags are useful. The seller has to check every order. Use the [notebook](practice.ipynb) to test an assistant that flags none. When there are no flags, precision is undefined. Explain why “zero correct flags” and “zero precision” can be different statements.

## 3. Change the handover

One person plays the buyer, one the seller and one the checker. Read the message once as you would say it at home. Let the buyer decide whether they want to explain a local expression. Preserve the original words next to any translation. Never assign a meaning to an entire community from one person’s example.

Ask the checker to repeat back the number, the unit, the date and what still requires a decision. Now replace “tell me first” with “add them if you have them”. Only the permission changes. The stall still lacks enough suitable fruit for another dozen.

**Test your handover.** If the next person sees only “24 mangoes, Saturday”, what could go wrong? They may pack green fruit, assume a time or add extras. A better record keeps the requirement, unanswered question and approval step together. Compare the [completed handover](market-sheet.md) with yours.

## Further study

The worked figures come from this example. The definitions follow [Google’s classification lesson](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall). The [Saint Lucia profile](../countries/st-lucia/README.md) offers a local starting point. Continue with [supervised learning](../courses/02-supervised-ml/README.md) or [language model evaluation](../courses/05-llms/lesson_06_evaluation.md). For the wider service problem, see [CAIA’s regional evaluation proposal](https://caribbeanaiassociation.com/research/archive/lac-eval/).
