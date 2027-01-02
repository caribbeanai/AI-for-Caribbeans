"""
Pick the lowest cost channel for a USD to local currency remittance.
Toy rates, do not use for actual transfers without verifying.

Author: Adrian Dunkley
"""

from dataclasses import dataclass
from math import isfinite


@dataclass
class Channel:
    name: str
    fixed_fee_usd: float
    percent_fee: float
    rate_vs_mid: float


CHANNELS = [
    Channel("Bank wire", 25.0, 0.0, 0.965),
    Channel("Western Union cash pickup", 8.0, 0.012, 0.972),
    Channel("MoneyGram online", 5.0, 0.010, 0.973),
    Channel("Wise", 0.0, 0.008, 0.995),
    Channel("Remitly economy", 2.99, 0.004, 0.988),
]


def cost(amount_usd: float, mid_rate: float, channel: Channel) -> dict:
    """Deduct both practice fees from the budget, then convert the remainder."""
    values = (amount_usd, mid_rate, channel.fixed_fee_usd,
              channel.percent_fee, channel.rate_vs_mid)
    if not all(isfinite(x) for x in values):
        raise ValueError("Use finite numbers")
    if amount_usd <= 0 or mid_rate <= 0 or channel.rate_vs_mid <= 0:
        raise ValueError("Use a positive budget and exchange rates")
    if channel.fixed_fee_usd < 0 or not 0 <= channel.percent_fee < 1:
        raise ValueError("Check fees. Enter one per cent as 0.01")
    fees = channel.fixed_fee_usd + amount_usd * channel.percent_fee
    if fees >= amount_usd:
        raise ValueError("The fees leave nothing to transfer")
    received_local = (amount_usd - fees) * mid_rate * channel.rate_vs_mid
    effective_fee_usd = amount_usd - received_local / mid_rate
    return {
        "channel": channel.name,
        "received_local": round(received_local, 2),
        "effective_fee_usd": round(effective_fee_usd, 2),
    }


def main():
    print("Teaching example only. All fees and exchange rates are invented.")
    amount_usd = 500
    jmd_mid = 156.0
    print(f"Sending USD {amount_usd} at mid rate {jmd_mid} JMD/USD\n")
    results = sorted(
        (cost(amount_usd, jmd_mid, c) for c in CHANNELS),
        key=lambda r: -r["received_local"],
    )
    for r in results:
        print(f"{r['channel']:30} receives JMD {r['received_local']:>10,.2f}  (fee USD {r['effective_fee_usd']:.2f})")


if __name__ == "__main__":
    main()
