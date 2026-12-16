# ParityDock

Can a backup stripe survive any **f** node losses? ParityDock certifies small binary linear storage layouts described in ordinary language. A storage planner can inspect a specific erasure set instead of relying on replica counts.

## Interface

Deploy [contract.py](contract.py) with no arguments. Call `certify(label, width, nodes, failures)` with the argument array from [examples.json](examples.json). Each example pairs an expected state with arguments. Read `inspect_layout(owner, label)` for the JSON certificate. The empty string denotes absence. Labels are immutable per sender, 1–48 characters with nonblank content. Use a new label for a revised stripe.

Source symbols are A through F in order (width 1–6). Each of 1–12 nodes stores one equal-length XOR block, described in up to 160 characters. Set failures from zero through the node count. Node indices start at zero.

## Consensus and proof

The leader extracts one row per node. Each validator independently extracts from the same descriptions without seeing a proposed answer in its prompt. Agreement requires identical ordered equations including unknowns. A different equation fails even if it happens to give the same distance. No model chooses the resilience verdict.

For each nonzero input difference d, compute the indices where the binary dot product of a row with d is one. Losing precisely these nodes makes two inputs indistinguishable. The smallest support size over all differences is the minimum distance. At most 63 differences and 12 nodes are scanned. Distance zero means the stripe already loses information.

Unknown rows contribute zero to the floor. Each can add at most one to the support of the floor witness, giving a conservative ceiling. RESILIENT requires floor > failures. FRAGILE requires ceiling ≤ failures. Otherwise the record says REVIEW. The witness lists only known rows to erase. With unknowns, erase those unknown nodes as well for a guaranteed counterexample. critical_deltas counts minimizing differences for known rows.

For A, B, A XOR B, any one erasure leaves two independent equations. Replacing the parity node with another copy of A makes the single B node critical.

## Verification and limits

Run `python3 test.py` from this directory with Python 3.10+ for an offline pairwise codeword comparison over 340 layouts plus parser and uncertainty checks. It does not simulate validators. See [network evidence](EVIDENCE.md).

Consensus interprets public descriptions. It cannot prove actual block contents, independence of physical failure domains or correct restoration software. Ambiguous or malicious text may mislead multiple models. Errors and Byzantine corruption require a different model.
