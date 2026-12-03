# sigma

Summary statistics for a stream of numbers. Pipe in numbers separated by spaces or newlines and get count, sum, min, max, mean, median, standard deviation (sigma) and the 95th and 99th percentiles. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install sigma
```

## Usage

```bash
sigma 3 1 4 1 5 9 2 6          # Numbers as arguments
seq 1 100 | sigma              # Numbers from a pipe
cut -d, -f3 data.csv | sigma   # One column of a CSV
sigma < latencies.txt          # Numbers from a file
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
```

## Output

A table of count, sum, min, max, mean, median, stdev, p95 and p99. Exit code 0 on success, 1 when the input is empty or holds a non-number.

## Notes

- stdev is the sample standard deviation (n - 1); 0 for a single value.
- Percentiles use linear interpolation between the two nearest ranks.
- The first token that is not a number stops the run. No silent skipping.
- Born from redo: the timing summary, set free for any numbers.

## Tests

```bash
python -m unittest discover -s test -v
```
