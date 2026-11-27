# Assignment 2 — TCP Congestion Control & Link-State Routing

Read `assignment-02-description.pdf` on Canvas before starting. Requires **Python 3.10 or newer** (standard library only — no third-party packages to install).

**Important:** You do **not** write any simulation, logging, CSV, or plotting code. Once you complete the `TODO` functions in `congestion_control.py` and `link_state.py`, `run_experiments.py` automatically runs every scenario, saves the `.csv` tables and `.log` traces, and generates all `.svg` plots for your report.

## Starter Files

| File | Edit? | Purpose |
|---|:---:|---|
| `congestion_control.py` | **YES** | **Part 1 & Bonus:** Implement `Tahoe`, `Reno`, `Cubic`, and optional `MyCongestionControl`. |
| `link_state.py` | **YES** | **Part 2:** Implement `dijkstra`, `build_forwarding_table`, and `compute_hierarchical_tables`. |
| `check_impl.py` | No | Built-in self-checker for your code (`python3 check_impl.py`) and submission files (`--submission`). |
| `run_experiments.py` | No | Pre-built CLI experiment runner (`--student-id YOUR_ID --part 1\|2\|bonus\|all`). |
| `sim_core.py` | No | FIFO bottleneck simulator, 8-router ISP simulator, and standalone SVG plot generator. |

---

## How to Run Step-by-Step

### 1. Implement & Sanity-Check Your Code
Complete the `TODO` methods in `congestion_control.py` and `link_state.py`, then run:

```sh
python3 check_impl.py
```

Fix any `[FAIL]` items before running the experiments.

### 2. Run Official Experiments Using Your University Student ID
Replace `YOUR_STUDENT_ID` with your numeric university ID (e.g., `12345678`):

```sh
python3 run_experiments.py --student-id YOUR_STUDENT_ID --part 1
python3 run_experiments.py --student-id YOUR_STUDENT_ID --part 2
```

If attempting the **Part 3 Bonus** (`MyCongestionControl` in `congestion_control.py`):

```sh
python3 run_experiments.py --student-id YOUR_STUDENT_ID --part bonus
```

Or run everything at once:

```sh
python3 run_experiments.py --student-id YOUR_STUDENT_ID --part all
```

### Outputs Automatically Generated for Your Report
- **Part 1:** `results_part1.csv`, `logs/part1_events.log`, and 7 `.svg` plots in `plots/`
- **Part 2:** `results_part2.csv`, `logs/part2_events.log`, and `plots/exp2a_hop_vs_invbw_delay.svg`
- **Part 3 Bonus (if attempted):** `results_bonus.csv`, `plots/bonus_3a_deep_buffer.svg`, and `plots/bonus_3b_vs_reno.svg`

---

## Write `REPORT.pdf`, Verify & Package Your Submission

1. Write your own report (Word, Google Docs, LaTeX, etc.) covering Parts 1 and 2 (plus Part 3 if attempted) as described in `assignment-02-description.pdf`, and export it as **`REPORT.pdf`** in this folder.
2. Run the pre-submission verifier:
   ```sh
   python3 check_impl.py --submission --student-id YOUR_STUDENT_ID
   ```
3. Create `assignment2_<student-id>_<firstname_lastname>.zip` opening directly to:
   ```text
   congestion_control.py
   link_state.py
   sim_core.py              # unchanged
   README.md
   REPORT.pdf               # your self-authored report exported as PDF
   results_part1.csv
   results_part2.csv
   results_bonus.csv        # include if attempting Bonus Part 3
   plots/                   # generated .svg plot files
   ```
