# K-mer counting contest

Build your own Python k-mer counter. The interface and benchmark harness are
provided; **the counting algorithm is yours to write**.

## Students

Use **Use this template → Create a new repository** on GitHub, then clone your
repository. Use Python 3.10 or newer:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

Implement `count_kmers(text, k)` in `src/kmer_tool/counter.py`. Add any helper
modules you need under `src/`. Keep `src/kmer_tool/__main__.py` unchanged.
The starter raises `NotImplementedError` until you implement the function.

The function receives uppercase A/C/G/T text and a positive integer `k`.
Return a dictionary of observed k-mers to positive integer counts:

```python
count_kmers("AAAAA", 2)  # {"AA": 4}: count overlapping occurrences
count_kmers("ACGT", 2)  # {"AC": 1, "CG": 1, "GT": 1}
count_kmers("AC", 3)    # {}
```

Count forward strands as written; do not merge reverse complements. Do not
print from your counting function. Empty input returns `{}`. Use one process
and one computational thread. The starter uses only Python's standard library;
contest submissions must do the same. Do not use the reference checker or
precomputed answers as your implementation.

Run your tool:

```sh
printf 'ACGTACGT\n' > /tmp/dna.txt
python -m kmer_tool --input /tmp/dna.txt --k 3
```

The input is plain ASCII DNA with optional whitespace, **not FASTA or FASTQ**.
The fixed CLI reads the file, removes whitespace, validates it, invokes your
function, and writes one JSON object to stdout. Dictionary order does not matter.
Diagnostics and tracebacks go to stderr.

Try a local benchmark after implementing your counter:

```sh
python -m harness.benchmark --submission . --participant my-alias \
  --machine-id my-laptop --size 100000 --repeats 3
```

This exits with code 1 if any trial fails correctness. It prints the location of
the saved results. Local measurements help you improve your program; official
rankings use instructor runs on the same machine.

## Instructor benchmark

Use a separate, trusted checkout of this template as the harness. Run commands
from that checkout, pointing `--submission` at each student's checkout. The
harness uses its own CLI copy to verify the student's CLI has not changed.
Student modifications to their copy of `harness/` are not used for grading.

```sh
python -m harness.benchmark --submission /path/to/student-repo \
  --participant team-alias --machine-id contest-linux-01 \
  --size 1000000 --repeats 5 --seed 258 --timeout 30 \
  --output results

python -m harness.leaderboard results --output leaderboard.json
```

The interpreter running the harness also runs the submission. Installation of
the student's package is unnecessary: its `src/` is added to `PYTHONPATH`.
Use the same Python version, hardware, suite settings, and dependency policy
for every entry. Execute participants sequentially on an otherwise idle machine;
rotate their order between sessions if you run multiple sessions. Choose a size
large enough that counting work exceeds interpreter startup overhead.

Each trial runs in a fresh process. The suite includes empty and short strings,
k=1, k equal to the input length, overlap and final-window cases, plus seeded
random, repetitive, and periodic performance inputs (k=9). A separate instructor
reference checker compares the entire returned dictionary, outside the timed process.
Input generation and correctness checking are excluded from measurements.

| Measurement | Definition |
| --- | --- |
| `wall_seconds` | End-to-end process time, including Python startup, input, counting, JSON output, and exit |
| `cpu_user_seconds`, `cpu_system_seconds` | OS-reported per-trial user and kernel CPU time |
| `cpu_seconds` | Sum of user and system CPU seconds |
| `cpu_percent` | `100 × cpu_seconds / wall_seconds`; one fully occupied CPU is approximately 100% |
| `peak_rss_bytes` | OS-reported peak resident memory, including the interpreter and result; not Python object size |

The runner uses `os.wait4` for per-child accounting on Linux/macOS. Memory units
are normalized to bytes. Run Windows submissions under WSL/Linux. Multiprocessing
is outside the contest contract: these are single-process memory measurements,
not summed process-tree memory. CPU percentage measures utilization, not CPU
speed or algorithm quality. Timing includes interpreter/I/O overhead deliberately.

The default timeout is 30 seconds per trial. Combined stdout/stderr is checked
every 10 ms against a 64 MB output limit; these watchdog limits can overshoot
slightly between checks. Crashes, timeouts, invalid output, and wrong counts are
recorded without stopping the rest of the suite. There is no hard memory cap.
Run submissions in a disposable, unprivileged environment without credentials;
the harness measures and terminates processes but is not an isolation sandbox.

## Results and leaderboard

Each uniquely named run directory contains:

- `results.json`: versioned metadata, input hashes, settings, source hashes,
  Git commit/dirty state, machine/Python information, and per-trial measurements.
  This is updated after every sample; interrupted runs remain `complete: false`.
- `samples.csv`: flat per-trial metrics for spreadsheets, written when the run finishes.
- `*.stdout.json` and `*.stderr.txt`: actual program output and diagnostics per trial.
- `inputs/`: exact inputs used in the run.

Keep the instructor-generated results as the authoritative records. The exporter
reads nested `results.json` files, ignores duplicate run IDs, and produces a
static `leaderboard.json` that a website can fetch. It contains `groups`, each
with its configuration, host, and `entries` of participant names, correctness,
rank, runtime score, CPU score, peak memory, and submission commit.

Runs with different suite settings, harness/CLI hashes, or recorded machine/Python
metadata go into separate comparison groups. Assign a unique, stable `machine-id`
to each physical benchmark machine; the harness cannot detect hardware changes
behind a reused label. The latest run per participant in each group is shown.
An entry earns a rank only when every configured case and repetition passes.
Failures remain visible with `rank: null`.

The ranking score is the **sum of median wall times** for the three performance
workloads; lower is better. CPU score uses the same aggregation. Memory is the
maximum peak RSS across all trials. There is no combined speed/memory score;
a future website can show both as separate columns. Failed or incomplete runs
cannot get a favorable score by omitting slow cases.

Publish only `leaderboard.json` for a public leaderboard if you want to keep
inputs, source fingerprints, and detailed output private. Treat participant names
as text in the website. The exporter accepts trusted instructor result files,
not independently self-reported student measurements.

## Repository checks

```sh
python -m unittest discover -s tests -v
```

GitHub Actions runs these harness/interface checks on pushes and PRs. They test
the infrastructure using temporary fixtures; passing them does **not** mean a
student has implemented a correct counter. Official benchmarks stay on the
instructor's fixed machine, rather than mixing GitHub-hosted runner measurements.
