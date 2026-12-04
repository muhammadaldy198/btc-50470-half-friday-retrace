import os

# Forecast for the Dec 6 close, written Dec 5 with BTC near $47,950.

TEXT = (
    "BTC closes Dec 6 at $50,470: half Friday's $53,528-to-$47,410 leg retraced. "
    "Fear at 3, $663M of BTC liquidations (80% long) and record realised losses "
    "spent the sellers; shut weekend ETFs pause the outflow. Broken $52,884 "
    "realised price caps it. Wrong below $47,410."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
