"""Part 1 & Part 3 (Bonus): TCP Congestion Control Algorithms.

Complete the TODO methods in:
  - Tahoe               (Part 1 — required, 5 code pts)
  - Reno                (Part 1 — required, 5 code pts)
  - Cubic               (Part 1 — required, 5 code pts)
  - MyCongestionControl (Part 3 — optional 30-point Bonus: 10 code pts + 20 report pts)

Units & state variables across all controllers:
  - `self.cwnd`      : Congestion window in MSS segments (float, >= 1.0).
  - `self.ssthresh`  : Slow-start threshold in MSS segments (float, >= 2.0).
  - `now_sec`        : Current simulation time in seconds (float).
  - `rtt_ms`         : Most recent SampleRTT in milliseconds (float).
  - `self.min_rtt_ms`: Minimum SampleRTT observed so far in ms (updated by `self._observe_rtt(rtt_ms)`).

Keep all class names, constructor signatures, and method signatures unchanged so
`check_impl.py`, `run_experiments.py`, and the grading suite can import them.
"""
from __future__ import annotations


class CongestionController:
    """Base interface for segment-level congestion window controllers (in units of MSS)."""

    def __init__(self, init_cwnd: float = 1.0, init_ssthresh: float = 32.0) -> None:
        self.cwnd: float = float(init_cwnd)
        self.ssthresh: float = float(init_ssthresh)
        self.min_rtt_ms: float = float("inf")

    def _observe_rtt(self, rtt_ms: float) -> None:
        if rtt_ms > 0.0 and rtt_ms < self.min_rtt_ms:
            self.min_rtt_ms = rtt_ms

    def on_ack(self, now_sec: float, rtt_ms: float) -> None:
        """Called once for each newly acknowledged segment."""
        raise NotImplementedError

    def on_triple_dup_ack(self, now_sec: float, rtt_ms: float) -> None:
        """Called when packet loss is detected via three duplicate ACKs."""
        raise NotImplementedError

    def on_recovery_ack(self, now_sec: float, rtt_ms: float) -> None:
        """Optional hook called when the recovery ACK exits Fast Recovery."""
        pass

    def on_timeout(self, now_sec: float, rtt_ms: float) -> None:
        """Called when packet loss is detected via a retransmission timeout."""
        raise NotImplementedError


class Tahoe(CongestionController):
    """TCP Tahoe (Transport Layer slides 113–118).

    Protocol rules (`cwnd` and `ssthresh` in MSS):
      - Slow Start (`cwnd < ssthresh`): increase `cwnd` by `1.0` MSS per ACK.
      - Congestion Avoidance (`cwnd >= ssthresh`): increase `cwnd` by `1.0 / cwnd` MSS per ACK.
      - On BOTH triple duplicate ACK and timeout: set `ssthresh` to half of `cwnd`
        (clamped to at least `2.0` MSS) and reset `cwnd` to `1.0` MSS.
    """

    def on_ack(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Implement Slow Start and Congestion Avoidance for TCP Tahoe.
        raise NotImplementedError("TODO: Implement Tahoe.on_ack")

    def on_triple_dup_ack(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Update ssthresh (floor 2.0) and reset cwnd to 1.0.
        raise NotImplementedError("TODO: Implement Tahoe.on_triple_dup_ack")

    def on_timeout(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Update ssthresh (floor 2.0) and reset cwnd to 1.0.
        raise NotImplementedError("TODO: Implement Tahoe.on_timeout")


class Reno(CongestionController):
    """TCP Reno (Transport Layer slides 114, 118).

    Protocol rules (`cwnd` and `ssthresh` in MSS):
      - Slow Start & Congestion Avoidance on `on_ack`: same as TCP Tahoe.
      - Fast Recovery on `on_triple_dup_ack`: set `ssthresh` to half of `cwnd`
        (clamped to at least `2.0`), inflate `cwnd` to `ssthresh + 3.0`, and mark
        `in_fast_recovery = True`.
      - Exit Fast Recovery on `on_recovery_ack`: if `in_fast_recovery`, deflate
        `cwnd` to `ssthresh` and clear `in_fast_recovery`.
      - On `on_timeout`: clear `in_fast_recovery`, set `ssthresh` to half of `cwnd`
        (clamped to at least `2.0`), and reset `cwnd` to `1.0`.
    """

    def __init__(self, init_cwnd: float = 1.0, init_ssthresh: float = 32.0) -> None:
        super().__init__(init_cwnd, init_ssthresh)
        self.in_fast_recovery: bool = False

    def on_ack(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Implement Slow Start and Congestion Avoidance for TCP Reno.
        raise NotImplementedError("TODO: Implement Reno.on_ack")

    def on_triple_dup_ack(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Enter Fast Recovery.
        raise NotImplementedError("TODO: Implement Reno.on_triple_dup_ack")

    def on_recovery_ack(self, now_sec: float, rtt_ms: float) -> None:
        # TODO (Part 1): Exit Fast Recovery if currently active.
        raise NotImplementedError("TODO: Implement Reno.on_recovery_ack")

    def on_timeout(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Handle retransmission timeout.
        raise NotImplementedError("TODO: Implement Reno.on_timeout")


class Cubic(CongestionController):
    """TCP CUBIC (Transport Layer slides 119–120, with C = 0.4 and beta = 0.5).

    Protocol rules:
      - Initial Slow Start: while `w_max is None` and `cwnd < ssthresh`, grow `cwnd`
        by `1.0` MSS per ACK and return.
      - Cubic Congestion Avoidance:
          * If `w_max is None` (entered from Slow Start without a prior loss), initialize
            `w_max = cwnd`, `epoch_start = now_sec`, and `K = 0.0`; otherwise compute
            `K = ((w_max * (1.0 - beta)) / c) ** (1.0 / 3.0)`.
          * Elapsed time since last reduction: `t = max(0.0, now_sec - epoch_start)`.
          * Target window one RTT ahead (`rtt_sec = rtt_ms / 1000.0`):
                W_cubic = c * ((t + rtt_sec - K) ** 3) + w_max
          * Per-ACK increment: if `W_cubic > cwnd`, add `max((W_cubic - cwnd) / cwnd, 1.0 / cwnd)`;
            otherwise add `0.15 / cwnd` near the plateau.
      - On `on_triple_dup_ack`: record `w_max = cwnd`, set `ssthresh = max(2.0, cwnd * beta)`,
        set `cwnd = ssthresh`, and reset `epoch_start = now_sec`.
      - On `on_timeout`: record `w_max = cwnd`, set `ssthresh = max(2.0, cwnd * beta)`,
        reset `cwnd = 1.0`, and reset `epoch_start = now_sec`.
    """

    def __init__(
        self,
        init_cwnd: float = 1.0,
        init_ssthresh: float = 32.0,
        c: float = 0.4,
        beta: float = 0.5,
    ) -> None:
        super().__init__(init_cwnd, init_ssthresh)
        self.c: float = c
        self.beta: float = beta
        self.w_max: float | None = None
        self.epoch_start: float = 0.0

    def on_ack(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Implement initial Slow Start and CUBIC window growth.
        raise NotImplementedError("TODO: Implement Cubic.on_ack")

    def on_triple_dup_ack(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Record w_max, reduce window by beta, and reset epoch_start.
        raise NotImplementedError("TODO: Implement Cubic.on_triple_dup_ack")

    def on_timeout(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Part 1): Record w_max, update ssthresh, reset cwnd = 1.0 and epoch_start.
        raise NotImplementedError("TODO: Implement Cubic.on_timeout")


class MyCongestionControl(CongestionController):
    """Part 3 (Optional 30-Point Bonus): Design a Delay-Aware Congestion Controller.

    If you are NOT attempting the Bonus, leave these methods raising `NotImplementedError`;
    `run_experiments.py --part all` will skip Part 3 automatically.

    Goal (Transport Layer slides 122–124):
      In Experiment 1A, Tahoe, Reno, and CUBIC keep growing `cwnd` until the `8x BDP`
      router buffer overflows, driving average RTT over 200 ms (5–7x base RTT).
      Design your own controller using `rtt_ms` and `self.min_rtt_ms` (plus ACKs,
      triple duplicate ACKs, and timeouts) to keep throughput high WITHOUT filling
      deep queues! Do NOT import or read `sim_core` internals.

    How to run & test (`run_experiments.py` runs both tests automatically):
        python3 run_experiments.py --student-id YOUR_ID --part bonus

      - Test 3A (Solo on 8x BDP Deep Buffer, base RTT = 40 ms):
          Target: Achieve utilization >= 85% of bottleneck link capacity (`C`)
                  AND keep average RTT <= 80.0 ms (vs. > 200 ms for Reno/CUBIC!).
      - Test 3B (Shared Link: 1 MyCongestionControl flow + 1 TCP Reno flow):
          Observation test (no pass/fail cutoff): Measures your bandwidth share when
          sharing a bottleneck buffer with greedy loss-based TCP Reno so you can
          analyze the coexistence trade-off in `REPORT.pdf`.
    """

    def __init__(self, init_cwnd: float = 2.0, init_ssthresh: float = 32.0) -> None:
        super().__init__(init_cwnd, init_ssthresh)
        # Add any custom state variables you need here.

    def on_ack(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Bonus Part 3): Implement your custom ACK window update.
        raise NotImplementedError("TODO (Bonus): Implement MyCongestionControl.on_ack")

    def on_triple_dup_ack(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Bonus Part 3): Implement your custom 3-duplicate-ACK response.
        raise NotImplementedError("TODO (Bonus): Implement MyCongestionControl.on_triple_dup_ack")

    def on_timeout(self, now_sec: float, rtt_ms: float) -> None:
        self._observe_rtt(rtt_ms)
        # TODO (Bonus Part 3): Implement your custom timeout response.
        raise NotImplementedError("TODO (Bonus): Implement MyCongestionControl.on_timeout")
