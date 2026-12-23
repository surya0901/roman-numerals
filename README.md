# Roman numerals

**[Live demo](https://surya0901.github.io/roman-numerals/)** Runs this repository's own Python in the browser with [Pyodide](https://pyodide.org).

Converts integers to Roman numerals and back, from the command line or as a module. One file, standard library only.

```
$ python roman.py 1994 2026 xlii
MCMXCIV
MMXXVI
42
$ python roman.py IIII
error: 'IIII' is not a standard Roman numeral
```

The [Codédex tutorial](https://www.codedex.io/projects/convert-roman-numerals-with-python) covers one direction, integer to numeral. The reverse direction is the more interesting half, because of validation.

## How it works

**Integer to numeral** is a greedy loop over thirteen symbols, largest first. The trick is treating the subtractive pairs (CM, CD, XC, XL, IX, IV) as symbols of their own. With those in the table, taking the largest symbol that fits always gives the standard form.

**Numeral to integer** reads right to left. A symbol smaller than something to its right is subtracted, otherwise added. That is enough to read any valid numeral.

**Validation** is the part that is easy to get wrong. The reading loop accepts garbage: `IIII` sums to 4, `IC` to 99, `VX` to 5. Writing a rule for each kind of mistake (no more than three repeats, V L D never repeat, I only before V and X, and so on) is long and easy to leave a hole in. Instead, the parser converts its answer back to a numeral and checks it matches the input. Every number from 1 to 3999 has exactly one standard spelling, so any other spelling fails the comparison. Two short functions check each other.

## Tests

```
python -m unittest discover -s tests -t .
```

The round trip test runs all 3,999 values. The malformed cases are ones that a naive sum would accept.

## Limits

1 to 3999 only. Larger numbers historically used an overline (a bar over a numeral multiplies it by 1,000), which has no plain text form.
