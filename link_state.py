"""Part 2: Link-State Routing (Dijkstra, Forwarding Tables, and Hierarchical OSPF).

Complete the three TODO functions below:
  - dijkstra(graph, source)                         (7 code pts)
  - build_forwarding_table(source, dist, pred)      (4 code pts)
  - compute_hierarchical_tables(routers, graph, areas) (4 code pts)

Keep all function names and signatures unchanged so `check_impl.py`,
`run_experiments.py`, and the grading suite can import them.
"""
from __future__ import annotations

from typing import Dict, List, Optional, Tuple


def dijkstra(
    graph: Dict[str, Dict[str, float]],
    source: str,
) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """Run Dijkstra's link-state algorithm from `source` (Control Plane slides 10–11).

    Args:
        graph: Adjacency dictionary `{u: {v: cost, ...}, ...}` for all routers in N.
               Direct link costs are positive floats; missing edges have cost infinity.
        source: Name of the source router (e.g., `"R1"` or `"u"`). Raise `ValueError`
                if `source` is not a key in `graph`.

    Returns:
        `(dist, pred)` where:
          - `dist[v]` is the least-cost path cost D(v) from `source` to `v`
            (`0.0` for `source`, `float('inf')` if unreachable).
          - `pred[v]` is the immediate predecessor router p(v) along the least-cost
            path from `source` to `v` (`None` for `source` and for unreachable nodes).

    Deterministic tie-breaking rules (so your output matches grading tests exactly):
        1. When choosing the next unvisited router `w` with minimum `dist[w]`, break
           equal-cost ties by choosing the alphabetically smallest router name `(dist[w], w)`.
        2. When relaxing neighbor `v` of `w` with candidate cost `cand = dist[w] + cost`:
           update `dist[v] = cand` and `pred[v] = w` if:
             - `cand < dist[v] - 1e-9`, OR
             - `abs(cand - dist[v]) <= 1e-9` and (`pred[v] is None` or `w < pred[v]`).
    """
    # TODO (Part 2): Implement Dijkstra's link-state algorithm.
    raise NotImplementedError("TODO: Implement dijkstra(graph, source)")


def build_forwarding_table(
    source: str,
    dist: Dict[str, float],
    pred: Dict[str, Optional[str]],
) -> Dict[str, str]:
    """Construct `source`'s local forwarding table from Dijkstra's output (Slide 24).

    Args:
        source: Source router name.
        dist: Least-cost dictionary returned by `dijkstra`.
        pred: Predecessor dictionary returned by `dijkstra`.

    Returns:
        Dictionary `{dest: next_hop}` for every reachable router `dest != source`
        (`dist[dest] < float('inf')`), where `next_hop` is the immediate neighbor of
        `source` on the least-cost path from `source` to `dest` (found by walking
        `curr = pred[curr]` backward from `dest` until `pred[curr] == source`).
        Unreachable destinations (`dist[dest] == float('inf')`) must be omitted.
    """
    # TODO (Part 2): Walk `pred` backward from each reachable `dest` to find `source`'s next hop.
    raise NotImplementedError("TODO: Implement build_forwarding_table(source, dist, pred)")


def compute_hierarchical_tables(
    routers: List[str],
    graph: Dict[str, Dict[str, float]],
    areas: Dict[str, str],
) -> Tuple[Dict[str, Dict[str, str]], Dict[str, Dict[str, float]]]:
    """Compute 2-level Hierarchical OSPF forwarding tables & realized path costs (Slide 56).

    Exact step-by-step specification:
      1. Partition routers by area name `areas[r]` (e.g., `"area1"`, `"backbone"`, `"area2"`).
      2. Identify `border_routers`: the set containing ALL routers in `"backbone"`, PLUS
         every non-backbone router `r` that has at least one neighbor `nbr` in `graph[r]`
         with `areas[nbr] == "backbone"` (these are the Area Border Routers, or ABRs).
      3. Precompute intra-area routing: for each area `A`, build the induced subgraph
         containing only routers in `A` (and edges with both endpoints in `A`), and run
         `dijkstra` + `build_forwarding_table` from every router in `A`.
      4. Precompute backbone-core routing: build the induced subgraph on `border_routers`
         (edges in `graph` whose endpoints are both in `border_routers`), and run
         `dijkstra` + `build_forwarding_table` from every router in `border_routers`.
      5. Select next hops `fwd_tables[src][dst]` for each `src != dst`:
         - **Case A (Same non-backbone area: `areas[src] == areas[dst]` and `areas[src] != "backbone"`):**
           If `dst` is reachable inside `A = areas[src]`, set `fwd_tables[src][dst]` to
           the intra-area forwarding table next hop `intra_fwd[A][src][dst]`.
         - **Case B (Inter-area OR `"backbone"` routing):**
           Let `src_gateways` be `[src]` if `src in border_routers`, else the sorted list
           of routers in `areas[src]` that belong to `border_routers`.
           Let `dst_gateways` be `[dst]` if `dst in border_routers`, else the sorted list
           of routers in `areas[dst]` that belong to `border_routers`.
           Find `(g_best, b_best)` minimizing total advertised distance:
               total = c1 + c2 + c3
           where:
               c1 = 0.0 if g == src else intra_dist[areas[src]][src][g]
               c2 = 0.0 if g == b   else backbone_dist[g][b]
               c3 = 0.0 if b == dst else intra_dist[areas[dst]][b][dst]
           breaking ties by `(round(total, 9), g, b)`. If finite:
             - If `src != g_best`: forward via `intra_fwd[areas[src]][src][g_best]`
             - Else if `src != b_best`: forward via `backbone_fwd[src][b_best]`
             - Else: forward via `intra_fwd[areas[dst]][src][dst]`
      6. Compute realized path costs `hier_costs[src][dst]`:
         - `hier_costs[src][src] = 0.0`.
         - For `src != dst`, walk `cur = fwd_tables[cur][dst]` starting at `src` (up to
           `len(routers)` hops), summing `graph[cur][nxt]` along the traversed edges.
           Store `round(cost_sum, 4)` if `dst` is reached, else `float('inf')`.

    Returns:
        `(fwd_tables, hier_costs)`
    """
    # TODO (Part 2): Implement Steps 1–6 above for 2-level Hierarchical OSPF.
    raise NotImplementedError("TODO: Implement compute_hierarchical_tables")
