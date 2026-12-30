# Power stroke calculator for air-over-oil presses

How much travel needs boosted force if a part touches the tool earlier than expected?
This small Python command-line tool compares that distance with one or more nominal power strokes.
It works offline with the Python 3.8+ standard library. Inputs are in millimetres.

## Try a bushing press-fit

The tool normally travels 8 mm under load. A taller part can make contact 5 mm earlier.
The stop stays fixed, and the operation needs boosted force from contact to the stop.

```sh
python3 power_stroke.py --nominal 8 --early 5 --available 12 24
```

| Required travel | Available power stroke | Travel check |
| ---: | ---: | --- |
| 13 mm | 12 mm | Short by 1 mm |
| 13 mm | 24 mm | 11 mm nominal margin |

Changing the total approach travel alone does not increase the available power stroke.
The second result says nothing about whether the longer cylinder fits behind the mounting face.

## Choose one measurement method

- **Nominal contact** — enter the travel from normal contact to the fixed stop and the largest possible shift toward earlier contact. Use `--early 0` if that shift is zero.
- **Earliest contact** — if your measurement already covers the worst case, enter it directly. The calculator rejects an extra shift in this mode.

```sh
python3 power_stroke.py --earliest 13 --available 12 24
```

Both commands should give the same result. The signed margin equals the available power stroke minus the required travel. Zero means there is no nominal reserve.

See the [RAMDATUM illustrated guide to power stroke and total stroke](https://ramdatum.com/power-stroke-vs-total-stroke?utm_source=github&utm_medium=referral&utm_campaign=power_stroke&utm_content=readme) to compare contact positions visually.

## Scope and checks

Use this calculation only when the end position is fixed and boost is required throughout the loaded move. Enter the power stroke separately from total cylinder travel. Verify actual pressure, force, changeover position, cycle timing, tolerances, mounting dimensions and service space against the proposed configuration. A positive travel margin alone cannot establish interchangeability or machine suitability.

Run the examples and input checks locally with `python3 -m unittest -v`.
