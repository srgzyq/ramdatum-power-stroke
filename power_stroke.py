"""Screen nominal power stroke for a fixed-stop, air-over-oil press cycle."""
import argparse
from decimal import Decimal
import re


def mm(value):
    """Parse nonnegative millimetres without rounding the user's inputs."""
    if not re.fullmatch(r"(?:[0-9]{1,9}(?:\.[0-9]{0,6})?|\.[0-9]{1,6})", value):
        raise argparse.ArgumentTypeError("use unsigned mm, up to 9 whole and 6 decimal digits")
    return Decimal(value)


def check(loaded, early, available):
    """Return required travel and signed margin. All inputs are Decimal mm."""
    if loaded < 0 or early < 0 or available <= 0:
        raise ValueError("distances must be nonnegative and available stroke positive")
    required = loaded + early
    return required, available - required


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--nominal", type=mm, help="nominal contact to fixed stop (mm)")
    group.add_argument("--earliest", type=mm, help="earliest contact to fixed stop (mm)")
    parser.add_argument("--early", type=mm, help="maximum earlier contact shift (mm), zero if none")
    parser.add_argument("--available", type=mm, required=True, nargs="+",
                        help="one or more candidate power strokes (mm)")
    args = parser.parse_args()
    if (args.nominal is None) != (args.early is None):
        parser.error("use --nominal with --early, or --earliest alone")
    if min(args.available) <= 0:
        parser.error("available power stroke must be positive")
    loaded = args.nominal if args.nominal is not None else args.earliest
    for available in args.available:
        required, margin = check(loaded, args.early or Decimal(0), available)
        if margin < 0:
            result = f"short by {-margin:f} mm"
        elif margin == 0:
            result = "at limit (zero nominal margin)"
        else:
            result = f"nominal margin {margin:f} mm"
        print(f"{required:f} mm required | {available:f} mm available | {result}")
    print("Travel only. Verify changeover, load, mounting and clearances separately.")


if __name__ == "__main__":
    main()
