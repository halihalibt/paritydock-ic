# Stable Studionet

[Contract](https://explorer-studio.genlayer.com/address/0xab4Fe83E23692aB2D421aC7Ed1dBBE2F9F99dF74) · Chain 61999 · RPC https://studio.genlayer.com/api

The [source](contract.py) matched the deployed code byte for byte. SHA-256 `455a564b2a85142d61e9de5cf7d034292276e4ecc3ea5c437aade853adfc44cf`.

## Consensus

All three transactions below reached FINALIZED with SUCCESS leader execution and MAJORITY_AGREE in NORMAL mode. The denominator counts all recorded vote entries including idle validators.

| Transaction | Agree / entries |
| --- | --- |
| [deploy](https://explorer-studio.genlayer.com/transactions/0xd42ae3591494ce0d513d305eaf408a0b353df78528ad822eeba224823d18ded9) | 3/5 |
| [RESILIENT](https://explorer-studio.genlayer.com/transactions/0xddaf1fc8e02248441c506ee8756b291606e747cdbdc6c9270d4aac4b88b69048) | 3/5 |
| [FRAGILE](https://explorer-studio.genlayer.com/transactions/0xbdcf7df82c57cb444b06e3e5a331fc2517def43623240cecc33e3045f5c91917) | 3/5 |

The XOR stripe has distance 2. The duplicate A layout has distance 1 and loses B if node 2 is erased.

[RPC receipts and finalized records](evidence/live.json) · [Contract schema](evidence/schema.json)

To inspect the records, use genlayer-js 2.2.1 with the studionet preset. Read `inspect_layout` with owner `0xd2c5b017232A27b2A543287b2f54816452520f7D` and the first argument in each [example](examples.json). Set transactionHashVariant to `latest-final`. Compare the decoded JSON with the corresponding record. The deployer and record owner are separate test addresses.

## Fee policy and rejection

The [earlier deployment receipt](evidence/rejection.json) reports FeesDistributionMissing before consensus with genlayer-js 1.1.8. The successful transactions used 2.2.1 with estimateTransactionFees, 300 time units each for leader and validator, zero configured rotations and no appeal. Protocol deposits used Studio faucet tokens. No application payment was attached.

## Offline checks

`python3 test_state.py` replaces storage and model calls with scripted responses. It checks independent disagreement rejection, sender isolation and immutable records. Only the RPC receipts above represent network consensus.
