# Stable Studionet deployment

[Contract](https://explorer-studio.genlayer.com/address/0xab4Fe83E23692aB2D421aC7Ed1dBBE2F9F99dF74) · Chain 61999 · RPC https://studio.genlayer.com/api

[Deployment](https://explorer-studio.genlayer.com/transactions/0xd42ae3591494ce0d513d305eaf408a0b353df78528ad822eeba224823d18ded9) reached FINALIZED / SUCCESS / MAJORITY_AGREE. Source readback matched contract.py byte for byte.

[Deployment receipt](evidence/deploy.json) · [Studio schema](evidence/schema.json)

The [legacy deployment envelope](evidence/rejection.json) was rejected before consensus with FeesDistributionMissing. The successful deployment used genlayer-js 2.2.1 with the Studio fee policy and faucet test tokens. Application value was zero.

Run `python3 test_state.py` for scripted model disagreement, storage isolation and immutability checks. These checks are offline.
