# Personal Finance

*By Adrian Dunkley*

A money transfer advertises a small fixed fee. What will the recipient receive after the percentage charge and currency conversion? Work it out by hand, then test the script. All figures below are classroom inputs.

## Projects

- [budget_assistant.py](budget_assistant.py) A spending classifier and monthly summary in your local currency.
- [remittance_optimiser.py](remittance_optimiser.py) Compare USD to JMD transfers with invented charges. Provider names in the sample do not indicate real prices.
- [savings_goal_simulator.py](savings_goal_simulator.py) How long to a goal, including small monthly amounts.

## Can the household afford this budget?

The earlier edition used these figures for a person earning US$1,500 per month remotely. Use them as hypothetical spending plans. They do not establish current prices or what you can afford.

| Country | Currency | One-bedroom rent | Food and basics | Transport | Net savings target |
|--------|---------|--------------------------|----------------|-----------|--------------------|
| Jamaica | JMD | ~95,000 | ~70,000 | ~25,000 | ~25,000 |
| Trinidad and Tobago | TTD | ~4,500 | ~3,500 | ~1,500 | ~1,000 |
| Barbados | BBD | ~2,200 | ~1,800 | ~600 | ~400 |
| Saint Lucia (OECS) | XCD | ~3,000 | ~2,400 | ~800 | ~500 |
| Bahamas | BSD | ~1,400 | ~1,100 | ~400 | ~300 |

**Try the Jamaica row.** Use an invented rate of J$156 per US dollar and ignore charges for this first calculation. The monthly income is J$234,000. The four amounts total J$215,000, including the savings target. The household has J$19,000 left for everything omitted. List three costs you would check before deciding the plan works. Never add two currencies in one total.

## Compare two quotes

For this exercise the sender has US$500 in total. Deduct a US$5 fixed fee and 1% of the full budget, leaving US$490. At 98% of a practice reference rate of J$156 per US dollar, the recipient receives 490 × 156 × 0.98 = **J$74,911.20**. At the reference rate the difference from a free transfer is US$19.80. This is the precise fee convention in the sample code. Real quotes may apply charges differently.

Run the [six tests](test_examples.py) with `python3 applications/personal-finance/test_examples.py` from the repository root. Change only the percentage fee. If it falls to zero, the recipient gets another J$764.40. Check that a budget no larger than the fees raises an error.

**Method** · The [World Bank remittance price methodology](https://remittanceprices.worldbank.org/methodology) distinguishes the transfer fee from the exchange rate margin. The numerical examples are independent of the Bank’s data.

## AI for everyday money

- Give a model three invented transactions to classify. Compare the result with the Python rules. Leave bank statements, names and account details out.
- Use an LLM to draft a polite reply to a debt collector.
- Use a small script to alert you when JMD weakens past a threshold.
- Simulate a susu contribution register with invented member codes. Test how the assistant handles a duplicate payment.
