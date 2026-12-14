# When merging alternative graphs invents an impossible path

## Question
Does reachability in the union of graphs imply reachability in at least one of the original graphs?

## Minimal counterexample
Consider two fixed configurations: A has the edge S → M; B has the edge M → T. Their union has a path from S to T, but neither original configuration does. Switching configurations during a path is excluded from this example.

## Reproduction
Run `python3 reproduce.py` with Python 3. No network, external libraries, credentials or runtime access are required. The script exhaustively enumerates every possible pair of edge-support sets over two configurations (16 cases). It compares the union-graph rule with an explicit per-configuration reference. It checks that intersection of edge supports gives the same answer as the reference for this fixed two-edge path.

## Limits
This is a teaching example of an established issue in variability-aware verification. It does not evaluate a production system, demonstrate an original algorithm, establish scalability, or cover paths that permit dynamic reconfiguration.

## Prior work
Classen et al., Featured Transition Systems: Foundations for Verifying Variability-Intensive Systems and Their Application to LTL Model Checking, IEEE Transactions on Software Engineering (2013). https://doi.org/10.1109/TSE.2012.86
