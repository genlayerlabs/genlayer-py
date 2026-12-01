# CHANGELOG

<!-- version list -->

## v0.20.0-rc.1 (2026-12-01)

### Bug Fixes

- **chains**: Move testnet_bradbury to Bradbury Phase 3 and resync ABIs to consensus v0.6.0
  ([`39e1c33`](https://github.com/genlayerlabs/genlayer-py/commit/39e1c33534384e8a000af7acca12639194c35778))

- **build**: Exclude build and dist from package discovery (DXP-1359)
  ([#127](https://github.com/genlayerlabs/genlayer-py/pull/127),
  [`748a485`](https://github.com/genlayerlabs/genlayer-py/commit/748a485dc4ff2ea8104addc2c34a8014a6981e44))

### Build System

- Add Ruff and Pyright, approve PyPI uploads
  ([#146](https://github.com/genlayerlabs/genlayer-py/pull/146),
  [`d772e4e`](https://github.com/genlayerlabs/genlayer-py/commit/d772e4e4926ec1018f8dabe3f46d641a2bece365))

- Report 0.19.2 until the first 0.20 release
  ([`c6c4e8e`](https://github.com/genlayerlabs/genlayer-py/commit/c6c4e8e99162644ab9d504451f9ffa172972b03b))

### Continuous Integration

- **release**: Require only the previous line's first final
  ([#150](https://github.com/genlayerlabs/genlayer-py/pull/150),
  [`37bb160`](https://github.com/genlayerlabs/genlayer-py/commit/37bb1600054c5fc8f9096c5e051128cd59f7f8c8))

- Follow the active line named on main and check main pushes by commit
  ([#149](https://github.com/genlayerlabs/genlayer-py/pull/149),
  [`9a4b749`](https://github.com/genlayerlabs/genlayer-py/commit/9a4b749071f7f298da73707523bb0c134a8a4563))

- Make v0.20-dev the active line and forward main only from v[0-9]*
  ([#148](https://github.com/genlayerlabs/genlayer-py/pull/148),
  [`178d7c3`](https://github.com/genlayerlabs/genlayer-py/commit/178d7c3017a624960fa5a29d2a739c4d703484dd))

- **release**: Repeat the previous-line check in --promote
  ([#135](https://github.com/genlayerlabs/genlayer-py/pull/135),
  [`d74c105`](https://github.com/genlayerlabs/genlayer-py/commit/d74c1050bc8965c2d566285a9d0de415abf18f3c))

- **release**: Never skip a version and require the previous final in history
  ([#133](https://github.com/genlayerlabs/genlayer-py/pull/133),
  [`d4fba18`](https://github.com/genlayerlabs/genlayer-py/commit/d4fba18ce819de7d455bd186ed5e8966480e4bde))

- **release**: Forward-port the dev-first final release flow to v0.20-dev
  ([#131](https://github.com/genlayerlabs/genlayer-py/pull/131),
  [`f80f682`](https://github.com/genlayerlabs/genlayer-py/commit/f80f682b0746bfdb93ff5c0a3810401b44f47436))

- Skip testnet smoke tests on v0.20-dev pull requests
  ([#126](https://github.com/genlayerlabs/genlayer-py/pull/126),
  [`2499d5e`](https://github.com/genlayerlabs/genlayer-py/commit/2499d5e929dd06ba2f585ec55b4e944808637a03))

### Documentation

- **contributing**: Restructure contributor docs and add git hooks
  ([#144](https://github.com/genlayerlabs/genlayer-py/pull/144),
  [`e3e97f2`](https://github.com/genlayerlabs/genlayer-py/commit/e3e97f27826947c456e21a2c07c0ee902ddc581d))

### Features

- **chains**: Point testnet_clarke at the deployed Clarke contracts
  ([`b419d43`](https://github.com/genlayerlabs/genlayer-py/commit/b419d4397d26d7dad365f8aae97e8088f3a8b24e))

- **chains**: Add testnet_clarke preset with placeholder coordinates
  ([`5deacf2`](https://github.com/genlayerlabs/genlayer-py/commit/5deacf2fb110fc43962dbfbd47e7ed57e74b4ffe))

- **chains**: Remove the Asimov testnet preset
  ([`b5bf548`](https://github.com/genlayerlabs/genlayer-py/commit/b5bf5487525afd4891208e07db35fab75d06792f))

- Generate typed contract reads from schemas (DXP-537)
  ([#124](https://github.com/genlayerlabs/genlayer-py/pull/124),
  [`aa6d926`](https://github.com/genlayerlabs/genlayer-py/commit/aa6d9260b1a35fbfd8478a1037dbed49313e078e))

- **abi**: Expose calldata encode and decode helpers (DXP-548)
  ([#123](https://github.com/genlayerlabs/genlayer-py/pull/123),
  [`3de6409`](https://github.com/genlayerlabs/genlayer-py/commit/3de6409e1b57ccde1b2c81232d92a552c93bd6bb))

### Refactoring

- **abi**: Revendor calldata from GenVM genlayer-py-std
  ([`adcc6be`](https://github.com/genlayerlabs/genlayer-py/commit/adcc6be515d96a189790a969fd3e2bd811a1245e))

### Breaking Changes

- **abi**: Decode returns bytes instead of memoryview; bytearray and memoryview encode as bytes;
  encode/decode/to_str arguments are positional-only

- **chains**: genlayer_py.chains.testnet_asimov is gone


## v0.19.0 (2026-11-23)

### Bug Fixes

- **chains**: Detect Studio networks by flag so custom chain ids work
  ([#122](https://github.com/genlayerlabs/genlayer-py/pull/122),
  [`0c18daa`](https://github.com/genlayerlabs/genlayer-py/commit/0c18daad07b9aac7c9cf7a2a422d9d1af824a138))

- **chains**: Point testnet_bradbury at the Bradbury Phase 2 contracts
  ([#121](https://github.com/genlayerlabs/genlayer-py/pull/121),
  [`753f0e1`](https://github.com/genlayerlabs/genlayer-py/commit/753f0e177df2cb35fb8e302425653157b1effe8d))

- **transactions**: Send 0x-prefixed topics when reading triggered transactions
  ([#121](https://github.com/genlayerlabs/genlayer-py/pull/121),
  [`753f0e1`](https://github.com/genlayerlabs/genlayer-py/commit/753f0e177df2cb35fb8e302425653157b1effe8d))


## v0.19.0-rc.3 (2026-11-10)

### Bug Fixes

- **fees**: Stop double-counting the observed execution fee
  ([#120](https://github.com/yeagerai/genlayer-py/pull/120),
  [`22ab2a7`](https://github.com/yeagerai/genlayer-py/commit/22ab2a7622df89d08f229decf9c68b4b1c484934))

- **staking**: Follow the CON-471 ValidatorStake.live -> hasUnclaimedRewards rename
  ([#116](https://github.com/yeagerai/genlayer-py/pull/116),
  [`fd8a931`](https://github.com/yeagerai/genlayer-py/commit/fd8a9311a2370e4fe6b8194e361112b5d153cfed))


## v0.19.0-rc.2 (2026-09-03)

### Bug Fixes

- Align localnet chain id with Studio ([#115](https://github.com/genlayerlabs/genlayer-py/pull/115),
  [`4556920`](https://github.com/genlayerlabs/genlayer-py/commit/4556920d58108642131089f5ecc0a678d592a400))

### Build System

- Keep release lock metadata in sync ([#115](https://github.com/genlayerlabs/genlayer-py/pull/115),
  [`4556920`](https://github.com/genlayerlabs/genlayer-py/commit/4556920d58108642131089f5ecc0a678d592a400))


## v0.19.0-rc.1 (2026-09-03)

### Bug Fixes

- Align Python SDK consumers with the resolution-kernel train
  ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- Align Python SDK with train contracts
  ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- Bump package version to v0.19 ([#95](https://github.com/genlayerlabs/genlayer-py/pull/95),
  [`ec7cab9`](https://github.com/genlayerlabs/genlayer-py/commit/ec7cab9f33cd0b5e40003d1dd21a4be6fef2611d))

- Include execution budget floor in fee estimates
  ([#89](https://github.com/genlayerlabs/genlayer-py/pull/89),
  [`61dd2c0`](https://github.com/genlayerlabs/genlayer-py/commit/61dd2c0c3b4f0a83771aeb030a0361a141f51e69))

- Include pending transactions in default nonce lookup
  ([#100](https://github.com/genlayerlabs/genlayer-py/pull/100),
  [`3583471`](https://github.com/genlayerlabs/genlayer-py/commit/3583471d5c4a8c18da54850961dee541fee1e5e7))

- Keep studio appeals on the pre-train call shape
  ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- Read the consensus surfaces the resolution-kernel train exposes
  ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- Resolve v0.19 bug hunt regressions ([#99](https://github.com/genlayerlabs/genlayer-py/pull/99),
  [`3106bc8`](https://github.com/genlayerlabs/genlayer-py/commit/3106bc87955d612b5bb43fa67e225b659b657c55))

- Resolve v0.19-dev bug-hunt findings ([#99](https://github.com/genlayerlabs/genlayer-py/pull/99),
  [`3106bc8`](https://github.com/genlayerlabs/genlayer-py/commit/3106bc87955d612b5bb43fa67e225b659b657c55))

- Serialize fee payloads for studio estimates
  ([#88](https://github.com/genlayerlabs/genlayer-py/pull/88),
  [`5d8d1ce`](https://github.com/genlayerlabs/genlayer-py/commit/5d8d1ce5d74308dc772458a13c81bfff3ce56e1d))

- **appeals**: Admit unfunded rounds safely
  ([#110](https://github.com/genlayerlabs/genlayer-py/pull/110),
  [`b88e492`](https://github.com/genlayerlabs/genlayer-py/commit/b88e4929f31587cb3658174ed175f906c2e0fc05))

- **appeals**: Support Studio decision-bound lifecycle
  ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- **fees**: Add exact quote and appeal parity
  ([#110](https://github.com/genlayerlabs/genlayer-py/pull/110),
  [`b88e492`](https://github.com/genlayerlabs/genlayer-py/commit/b88e4929f31587cb3658174ed175f906c2e0fc05))

- **fees**: Encode internal message price caps
  ([#110](https://github.com/genlayerlabs/genlayer-py/pull/110),
  [`b88e492`](https://github.com/genlayerlabs/genlayer-py/commit/b88e4929f31587cb3658174ed175f906c2e0fc05))

- **fees**: Encode schedule-free topups
  ([#110](https://github.com/genlayerlabs/genlayer-py/pull/110),
  [`b88e492`](https://github.com/genlayerlabs/genlayer-py/commit/b88e4929f31587cb3658174ed175f906c2e0fc05))

- **fees**: Fund default consensus rotations
  ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- **fees**: Mirror consensus deposit quote
  ([#110](https://github.com/genlayerlabs/genlayer-py/pull/110),
  [`b88e492`](https://github.com/genlayerlabs/genlayer-py/commit/b88e4929f31587cb3658174ed175f906c2e0fc05))

- **fees**: Move wildcard callKey sentinel to keccak256(empty), deploy key = bytes32(0)
  ([#93](https://github.com/genlayerlabs/genlayer-py/pull/93),
  [`6bfa86a`](https://github.com/genlayerlabs/genlayer-py/commit/6bfa86a160a25d789630944e4ed05f0214fc164d))

- **genvm**: Give VecDB its explicit distance metric 🐛
  ([#105](https://github.com/genlayerlabs/genlayer-py/pull/105),
  [`39d6a37`](https://github.com/genlayerlabs/genlayer-py/commit/39d6a37a4e6f2bac93ac3c30587a2c53f30d6d53))

- **studio**: Bind appeal actions to decisions
  ([#110](https://github.com/genlayerlabs/genlayer-py/pull/110),
  [`b88e492`](https://github.com/genlayerlabs/genlayer-py/commit/b88e4929f31587cb3658174ed175f906c2e0fc05))

- **studio**: Decouple native appeal and lifecycle reads
  ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- **studio**: Surface mined envelope reverts
  ([#110](https://github.com/genlayerlabs/genlayer-py/pull/110),
  [`b88e492`](https://github.com/genlayerlabs/genlayer-py/commit/b88e4929f31587cb3658174ed175f906c2e0fc05))

### Chores

- **genvm**: Update runner hashes and align v0.3 ABI names ⬆️
  ([#105](https://github.com/genlayerlabs/genlayer-py/pull/105),
  [`39d6a37`](https://github.com/genlayerlabs/genlayer-py/commit/39d6a37a4e6f2bac93ac3c30587a2c53f30d6d53))

- **genvm**: Update runner hashes and rename accepted to decided ⬆️
  ([#105](https://github.com/genlayerlabs/genlayer-py/pull/105),
  [`39d6a37`](https://github.com/genlayerlabs/genlayer-py/commit/39d6a37a4e6f2bac93ac3c30587a2c53f30d6d53))

### Continuous Integration

- Keep main forwarded to active dev branch
  ([#92](https://github.com/genlayerlabs/genlayer-py/pull/92),
  [`dd25ef7`](https://github.com/genlayerlabs/genlayer-py/commit/dd25ef7f43e99a14b8fe42a64e01374845ad4d2d))

- Run tests on pushes to dev branches ([#90](https://github.com/genlayerlabs/genlayer-py/pull/90),
  [`bc04db8`](https://github.com/genlayerlabs/genlayer-py/commit/bc04db8999b86979273408511c90c9a89620ff49))

- Scope down release/sync-docs to dedicated GitHub Apps
  ([#76](https://github.com/genlayerlabs/genlayer-py/pull/76),
  [`375c1c1`](https://github.com/genlayerlabs/genlayer-py/commit/375c1c1b94929fa6536b9481cbb9e06a06970190))

- Skip pre-train smoke on v0.19 PRs ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- **workflows**: Sync e2e-housekeeper.yml from genlayer-e2e
  ([#83](https://github.com/genlayerlabs/genlayer-py/pull/83),
  [`528f2a9`](https://github.com/genlayerlabs/genlayer-py/commit/528f2a99ba915bfd1633f95fc936855f59b138d1))

- **workflows**: Sync e2e-housekeeper.yml from genlayer-e2e
  ([#81](https://github.com/genlayerlabs/genlayer-py/pull/81),
  [`3d79679`](https://github.com/genlayerlabs/genlayer-py/commit/3d796797d7594669f095e173a50b2bfbf065a588))

- **workflows**: Sync e2e.yml from genlayer-e2e
  ([#82](https://github.com/genlayerlabs/genlayer-py/pull/82),
  [`9af83c6`](https://github.com/genlayerlabs/genlayer-py/commit/9af83c60ae952a7daa3569ea3b6c53e673498b6f))

- **workflows**: Sync e2e.yml from genlayer-e2e
  ([#80](https://github.com/genlayerlabs/genlayer-py/pull/80),
  [`1b3137a`](https://github.com/genlayerlabs/genlayer-py/commit/1b3137aeb3cd92c7496e977806e04ee6fdeaefb7))

### Documentation

- Add branching guide ([#94](https://github.com/genlayerlabs/genlayer-py/pull/94),
  [`ab386b4`](https://github.com/genlayerlabs/genlayer-py/commit/ab386b4139a7019639dcf4e6eae0b6830c0f52a8))

### Features

- Add fee-aware transaction helpers
  ([`8f35989`](https://github.com/genlayerlabs/genlayer-py/commit/8f359891377530827ce0d062b5499baffa9b54e7))

- Branch-per-major release model
  ([`8314002`](https://github.com/genlayerlabs/genlayer-py/commit/8314002b7bd510927940527fe08f15987186a486))

- Branch-per-major release model ([#78](https://github.com/genlayerlabs/genlayer-py/pull/78),
  [`88ad157`](https://github.com/genlayerlabs/genlayer-py/commit/88ad157c84b47b7df9602d62f009d5ad8cf8529c))

- Prepare v0.19 Studio preview and RC release
  ([#113](https://github.com/genlayerlabs/genlayer-py/pull/113),
  [`34bff46`](https://github.com/genlayerlabs/genlayer-py/commit/34bff4676be3aaa86f8821136d3aacac58cea073))

- **calldata**: Migrate method-call key "method" -> "" (v0.6 genvm ABI)
  ([#96](https://github.com/genlayerlabs/genlayer-py/pull/96),
  [`ef36623`](https://github.com/genlayerlabs/genlayer-py/commit/ef36623ac7e36fb36701449f66bb61f6518d9d2e))

- **fees**: Estimation correctness, wait-for-decided semantics, v0.6 parity with genlayer-js
  ([#90](https://github.com/genlayerlabs/genlayer-py/pull/90),
  [`bc04db8`](https://github.com/genlayerlabs/genlayer-py/commit/bc04db8999b86979273408511c90c9a89620ff49))

- **staking**: Support the two-step operator rotation
  ([#104](https://github.com/genlayerlabs/genlayer-py/pull/104),
  [`2a689c0`](https://github.com/genlayerlabs/genlayer-py/commit/2a689c0465e8267a5e79641dd754850175d55c6e))

- **transactions**: Layer consumer and protocol lifecycles
  ([#109](https://github.com/genlayerlabs/genlayer-py/pull/109),
  [`85a4782`](https://github.com/genlayerlabs/genlayer-py/commit/85a47821c2771b5d931b754d4a43f1bd0f057246))

- **vesting**: Add vesting staking actions
  ([#97](https://github.com/genlayerlabs/genlayer-py/pull/97),
  [`30c262c`](https://github.com/genlayerlabs/genlayer-py/commit/30c262c48ec5f089223c584b381101074381e397))

- **vesting**: Validator-leg actions (join/deposit/exit/claim, operator transfer, identity, wallet
  reads) ([#97](https://github.com/genlayerlabs/genlayer-py/pull/97),
  [`30c262c`](https://github.com/genlayerlabs/genlayer-py/commit/30c262c48ec5f089223c584b381101074381e397))

- **vesting**: Vesting staking actions + ABI
  ([#97](https://github.com/genlayerlabs/genlayer-py/pull/97),
  [`30c262c`](https://github.com/genlayerlabs/genlayer-py/commit/30c262c48ec5f089223c584b381101074381e397))

### Testing

- Add v0.19 bug hunt regressions ([#99](https://github.com/genlayerlabs/genlayer-py/pull/99),
  [`3106bc8`](https://github.com/genlayerlabs/genlayer-py/commit/3106bc87955d612b5bb43fa67e225b659b657c55))

- **e2e**: Migrate contract fixtures to genvm v0.3 SDK API
  ([#96](https://github.com/genlayerlabs/genlayer-py/pull/96),
  [`ef36623`](https://github.com/genlayerlabs/genlayer-py/commit/ef36623ac7e36fb36701449f66bb61f6518d9d2e))


## v0.18.0 (2026-04-22)

### Bug Fixes

- **smoke**: Route connectivity probes through GenLayerProvider
  ([#75](https://github.com/genlayerlabs/genlayer-py/pull/75),
  [`f25452d`](https://github.com/genlayerlabs/genlayer-py/commit/f25452d46118e58351b80da82fcd76b27d30ed58))

### Continuous Integration

- **smoke**: Bump timeout 5m → 15m for slow testnet reads
  ([#75](https://github.com/genlayerlabs/genlayer-py/pull/75),
  [`f25452d`](https://github.com/genlayerlabs/genlayer-py/commit/f25452d46118e58351b80da82fcd76b27d30ed58))

### Features

- **staking**: Add StakingActions to GenLayerClient
  ([#75](https://github.com/genlayerlabs/genlayer-py/pull/75),
  [`f25452d`](https://github.com/genlayerlabs/genlayer-py/commit/f25452d46118e58351b80da82fcd76b27d30ed58))


## v0.17.0 (2026-03-31)

### Features

- Add appeal tracking methods and fix appeal_transaction event handling
  ([`7f6843f`](https://github.com/genlayerlabs/genlayer-py/commit/7f6843ffd23baeb80062e93b95338a5a73425ad9))


## v0.16.3 (2026-03-27)

### Bug Fixes

- **ci**: Git add sibling file in docs sync
  ([`f8b275a`](https://github.com/genlayerlabs/genlayer-py/commit/f8b275abf83c669bc3419137bf96e8cb6419d38a))


## v0.16.2 (2026-03-27)

### Bug Fixes

- **ci**: Use sibling file pattern for docs sync
  ([`44c0811`](https://github.com/genlayerlabs/genlayer-py/commit/44c081189d7b7b4f9dc3becca51409ed60df3e42))


## v0.16.1 (2026-03-27)

### Bug Fixes

- **docs**: Strip badges and emojis from README when syncing to docs
  ([`ccf210b`](https://github.com/genlayerlabs/genlayer-py/commit/ccf210b1318bdcd096f88729eeb17934573e63f3))


## v0.16.0 (2026-03-27)

### Features

- **docs**: Param tables in API reference, README as index
  ([`2f248d4`](https://github.com/genlayerlabs/genlayer-py/commit/2f248d4a79368647509ac419ad5baff42432a12c))


## v0.15.3 (2026-03-27)

### Bug Fixes

- **ci**: Push docs directly to main instead of PR
  ([`54cfb42`](https://github.com/genlayerlabs/genlayer-py/commit/54cfb420b8f4ccf292572cbfe5fa4909856f6c73))


## v0.15.2 (2026-03-27)

### Bug Fixes

- **ci**: Replace peter-evans/create-pull-request with gh pr create
  ([`dcc1e8f`](https://github.com/genlayerlabs/genlayer-py/commit/dcc1e8f3453bfbf84e7b9151d70bcd08c7021209))


## v0.15.1 (2026-03-27)

### Bug Fixes

- **ci**: Use GitHub App token for docs sync
  ([`a77cc50`](https://github.com/genlayerlabs/genlayer-py/commit/a77cc5085e2ecd8e579d41fdfa4dec7be30d73bb))


## v0.15.0 (2026-03-27)

### Features

- Add API reference generation and docs sync
  ([`7d03114`](https://github.com/genlayerlabs/genlayer-py/commit/7d0311418eb1f7bf50bc6a75e8313589f5148f43))


## v0.14.0 (2026-03-27)

### Documentation

- Add debug_trace_transaction usage to README
  ([`719dcac`](https://github.com/genlayerlabs/genlayer-py/commit/719dcac1ecbbe91bac544d39872b3df72da61822))

### Features

- Add debug_trace_transaction method
  ([`719dcac`](https://github.com/genlayerlabs/genlayer-py/commit/719dcac1ecbbe91bac544d39872b3df72da61822))


## v0.13.0 (2026-03-27)

### Bug Fixes

- Round data field order for getTransactionAllData, User-Agent header, block range cap
  ([`31412c9`](https://github.com/genlayerlabs/genlayer-py/commit/31412c9fc44f9cda6b20b7df12285154fd08fb31))

### Documentation

- Add canonical example for checking execution results
  ([`31412c9`](https://github.com/genlayerlabs/genlayer-py/commit/31412c9fc44f9cda6b20b7df12285154fd08fb31))

### Features

- Add get_triggered_transaction_ids, fix vote/hash field order
  ([`31412c9`](https://github.com/genlayerlabs/genlayer-py/commit/31412c9fc44f9cda6b20b7df12285154fd08fb31))

- Expose tx_execution_result from getTransactionAllData
  ([`31412c9`](https://github.com/genlayerlabs/genlayer-py/commit/31412c9fc44f9cda6b20b7df12285154fd08fb31))

- Expose tx_execution_result, messages, and get_triggered_transaction_ids
  ([`31412c9`](https://github.com/genlayerlabs/genlayer-py/commit/31412c9fc44f9cda6b20b7df12285154fd08fb31))

### Testing

- Add smoke test for tx_execution_result on bradbury
  ([`31412c9`](https://github.com/genlayerlabs/genlayer-py/commit/31412c9fc44f9cda6b20b7df12285154fd08fb31))


## v0.12.1 (2026-03-19)

### Bug Fixes

- Use HTTPS domain RPC URLs for testnets
  ([#71](https://github.com/genlayerlabs/genlayer-py/pull/71),
  [`496cd07`](https://github.com/genlayerlabs/genlayer-py/commit/496cd0730cd5c1a96c27c4cb257a90f9bc230ee8))


## v0.12.0 (2026-03-17)

### Bug Fixes

- Bradbury V06 ABI transaction decoding ([#70](https://github.com/genlayerlabs/genlayer-py/pull/70),
  [`ffb5df9`](https://github.com/genlayerlabs/genlayer-py/commit/ffb5df92daa2b428a49d083f8d511017095ec476))

- Handle Bradbury V06 ABI struct in transaction decoding
  ([#70](https://github.com/genlayerlabs/genlayer-py/pull/70),
  [`ffb5df9`](https://github.com/genlayerlabs/genlayer-py/commit/ffb5df92daa2b428a49d083f8d511017095ec476))

### Features

- Add testnet-bradbury chain configuration
  ([#70](https://github.com/genlayerlabs/genlayer-py/pull/70),
  [`ffb5df9`](https://github.com/genlayerlabs/genlayer-py/commit/ffb5df92daa2b428a49d083f8d511017095ec476))


## v0.11.0 (2026-03-11)

### Features

- Add testnet-bradbury chain configuration
  ([#69](https://github.com/genlayerlabs/genlayer-py/pull/69),
  [`28d8cc4`](https://github.com/genlayerlabs/genlayer-py/commit/28d8cc4c47cc327cfe59d900c7c4b01e12a816b2))


## v0.10.1 (2026-03-01)

### Bug Fixes

- Replace broken Discord badge with shields.io badge
  ([#67](https://github.com/genlayerlabs/genlayer-py/pull/67),
  [`928126b`](https://github.com/genlayerlabs/genlayer-py/commit/928126bd2cf1b6ed641a9f8be72cfaf89bc779c7))


## v0.10.0 (2026-03-01)

### Features

- **ci**: Migrate build, test, and publish pipelines to uv
  ([#66](https://github.com/genlayerlabs/genlayer-py/pull/66),
  [`3c09b90`](https://github.com/genlayerlabs/genlayer-py/commit/3c09b90d792d58ed8654a245762a77346c9e475a))


## v0.9.5 (2026-02-19)

### Bug Fixes

- Support addTransaction ABI v5/v6 compatibility
  ([`cfdd5c3`](https://github.com/genlayerlabs/genlayer-py/commit/cfdd5c35a7328691fea73bff2989dd7fda63f1a7))


## v0.9.4 (2026-02-07)

### Bug Fixes

- Update testnet to phase4 RPC endpoints and contract addresses
  ([`c66406e`](https://github.com/genlayerlabs/genlayer-py/commit/c66406e5c4525e5f62940acb68cf69e56e61e53d))

### Documentation

- Replace yeagerai references with genlayerlabs
  ([#61](https://github.com/genlayerlabs/genlayer-py/pull/61),
  [`5913daa`](https://github.com/genlayerlabs/genlayer-py/commit/5913daa986af558f6feb875e571f756b8be2ca0a))

- Update Discord invite links to current working link
  ([#61](https://github.com/genlayerlabs/genlayer-py/pull/61),
  [`5913daa`](https://github.com/genlayerlabs/genlayer-py/commit/5913daa986af558f6feb875e571f756b8be2ca0a))

### Revert

- Keep original Discord link in CONTRIBUTING.md
  ([#61](https://github.com/genlayerlabs/genlayer-py/pull/61),
  [`5913daa`](https://github.com/genlayerlabs/genlayer-py/commit/5913daa986af558f6feb875e571f756b8be2ca0a))


## v0.9.3 (2025-09-25)

### Bug Fixes

- Enhance JSON parsing error messages with response content
  ([#58](https://github.com/genlayerlabs/genlayer-py/pull/58),
  [`3af48cf`](https://github.com/genlayerlabs/genlayer-py/commit/3af48cf3de27f8a42e19598cecc6f258c9af3399))


## v0.9.2 (2025-09-18)

### Bug Fixes

- **transactions**: Handle all DECIDED states in waitForTransactionReceipt
  ([#56](https://github.com/genlayerlabs/genlayer-py/pull/56),
  [`ed53509`](https://github.com/genlayerlabs/genlayer-py/commit/ed53509cc09cdb7ed2617732fee10ed1687ae96f))

### Testing

- Add comprehensive tests for DECIDED_STATES functionality
  ([#56](https://github.com/genlayerlabs/genlayer-py/pull/56),
  [`ed53509`](https://github.com/genlayerlabs/genlayer-py/commit/ed53509cc09cdb7ed2617732fee10ed1687ae96f))


## v0.9.1 (2025-09-10)

### Bug Fixes

- Exclude tests and scripts directories from package build
  ([`51986f0`](https://github.com/genlayerlabs/genlayer-py/commit/51986f0b45f87bf81546a820c31ac48ace366e6a))


## v0.9.0 (2025-09-09)

### Bug Fixes

- Add stake param
  ([`4693045`](https://github.com/genlayerlabs/genlayer-py/commit/4693045c184e1cc13a67aa4b6a1141d88ce52255))

### Chores

- Prevent major version changes
  ([`06abe8d`](https://github.com/genlayerlabs/genlayer-py/commit/06abe8d007699d7407a7f96dde3dd44037ac5449))

### Documentation

- Apply black and fix README bold formatting
  ([#52](https://github.com/genlayerlabs/genlayer-py/pull/52),
  [`05fb54f`](https://github.com/genlayerlabs/genlayer-py/commit/05fb54f2c038e7a3c0829b4c576c40ea06a7a32e))

- Fix bold formatting for Gas Estimation in README
  ([#52](https://github.com/genlayerlabs/genlayer-py/pull/52),
  [`05fb54f`](https://github.com/genlayerlabs/genlayer-py/commit/05fb54f2c038e7a3c0829b4c576c40ea06a7a32e))

- Update Python version requirement to >=3.12
  ([#53](https://github.com/genlayerlabs/genlayer-py/pull/53),
  [`fc92af2`](https://github.com/genlayerlabs/genlayer-py/commit/fc92af24d106ef94ecdeec357549b2b015912e0e))

### Features

- Integrate sim_config for contract actions
  ([`437c33e`](https://github.com/genlayerlabs/genlayer-py/commit/437c33e123526721ba6608c23661c23c50c32ae0))

### Testing

- Add custom validators
  ([`db3a031`](https://github.com/genlayerlabs/genlayer-py/commit/db3a031b9c33b765cad171df45c997ebf918fdb7))


## v0.8.1 (2025-07-24)

### Bug Fixes

- Return simplified transaction object on error
  ([#50](https://github.com/genlayerlabs/genlayer-py/pull/50),
  [`3b8ed07`](https://github.com/genlayerlabs/genlayer-py/commit/3b8ed070c49e511bf062db5d40ea29250413490b))


## v0.8.0 (2025-07-23)

### Documentation

- Full transaction param
  ([`b55f45c`](https://github.com/genlayerlabs/genlayer-py/commit/b55f45c33e428cfa1615e1e0ba8626edca8f738d))

### Features

- Add full transaction param
  ([`0640683`](https://github.com/genlayerlabs/genlayer-py/commit/06406838fc93fa006a44e021d2fa405430dfc4b2))

### Refactoring

- Improve maintainability
  ([`a095976`](https://github.com/genlayerlabs/genlayer-py/commit/a0959766e714eb057450f6ac69cd346d0be317d6))

### Testing

- Wait for transaction receipt with real sample data
  ([`ec63e77`](https://github.com/genlayerlabs/genlayer-py/commit/ec63e77245fb2a12d992b0af7e26136a4bc4d8f2))


## v0.7.3 (2025-07-21)

### Bug Fixes

- Default transaction hash variant ([#47](https://github.com/genlayerlabs/genlayer-py/pull/47),
  [`d73f1bd`](https://github.com/genlayerlabs/genlayer-py/commit/d73f1bd1b6c62e1f635cc08ef9d70ae941b0e5fd))

### Chores

- Add ci bot to bypass branch protection
  ([`a112f41`](https://github.com/genlayerlabs/genlayer-py/commit/a112f412e81599dab236f34e8adad202fa344e8a))

### Documentation

- Update readme docs link ([#46](https://github.com/genlayerlabs/genlayer-py/pull/46),
  [`0d4c7a0`](https://github.com/genlayerlabs/genlayer-py/commit/0d4c7a065181f2057451a64b7ac27f3348feae23))


## v0.7.2 (2025-07-16)

### Bug Fixes

- Disable log messages by default
  ([`711b1e2`](https://github.com/genlayerlabs/genlayer-py/commit/711b1e23c3a8400d8761305401256ba95e1abb71))

### Documentation

- **CONTRIBUTING**: Added log configuration
  ([`d2ca2c5`](https://github.com/genlayerlabs/genlayer-py/commit/d2ca2c56ccdb614e1454d713fb768fa13889752b))


## v0.7.1 (2025-07-14)

### Bug Fixes

- Error decoding eq output
  ([`0258e7b`](https://github.com/genlayerlabs/genlayer-py/commit/0258e7b566023e845a58b782746278d5fabfbaad))


## v0.7.0 (2025-07-04)

### Bug Fixes

- Typo
  ([`037f4b1`](https://github.com/genlayerlabs/genlayer-py/commit/037f4b113de2cc1b485a469568724f5f8c1620ae))

### Features

- Add simulate write contract action
  ([`0c0503f`](https://github.com/genlayerlabs/genlayer-py/commit/0c0503f7031a51631825e8f748606a955b32e5b5))

### Testing

- Merge and add e2e tests by contract
  ([`b15be35`](https://github.com/genlayerlabs/genlayer-py/commit/b15be35c5c9162266f1a42ac1ab0d51adc351ce9))


## v0.6.1 (2025-06-27)

### Bug Fixes

- Improve error message
  ([`9a0bd96`](https://github.com/genlayerlabs/genlayer-py/commit/9a0bd96eec879b7461e57aa1214cca3437287500))


## v0.6.0 (2025-06-26)

### Bug Fixes

- Improve reliability
  ([`3206154`](https://github.com/genlayerlabs/genlayer-py/commit/32061544214ac3f9af59720dd4197adcc06ce8aa))

### Features

- Implement consensus module
  ([`9cfa9db`](https://github.com/genlayerlabs/genlayer-py/commit/9cfa9dba22d5d2a8615c7caa57ce89f55676413e))

### Refactoring

- Move files to consensus and utils
  ([`12e7caf`](https://github.com/genlayerlabs/genlayer-py/commit/12e7caf953c0868e2a3c59fa733cb8963182cc18))

- Use decoding functions
  ([`feb7a51`](https://github.com/genlayerlabs/genlayer-py/commit/feb7a51a01b8e8c2130d60ce562af8eb456acdcd))

### Testing

- Organize and test consensus main functions
  ([`4fff277`](https://github.com/genlayerlabs/genlayer-py/commit/4fff277c427d676ebabf926de5a6500aa8abe692))


## v0.5.0 (2025-06-17)

### Features

- **testnet**: Decode leader receipt
  ([`deff097`](https://github.com/genlayerlabs/genlayer-py/commit/deff09794ede3449aabe0d41d17007b66fed189b))

- **testnet**: Decode triggered transactions
  ([`5d74293`](https://github.com/genlayerlabs/genlayer-py/commit/5d742932b418c6b025d84329be99fc5550acfc4b))

### Refactoring

- Raise error on genlayer provider and simplify logic
  ([`d86cb7c`](https://github.com/genlayerlabs/genlayer-py/commit/d86cb7cd227ee0411d55c2602b07bc8fb847d592))


## v0.4.1 (2025-06-17)

### Bug Fixes

- Update testnet chain data
  ([`e852c94`](https://github.com/genlayerlabs/genlayer-py/commit/e852c941dfbdbabe36700f607bee267a778f6630))


## v0.4.0 (2025-06-10)

### Chores

- Add release setup
  ([`654e30f`](https://github.com/genlayerlabs/genlayer-py/commit/654e30f161f0e704cfd15d10684bf0fd7ed9e3b4))

- Update to 0.3.1
  ([`f3a6efe`](https://github.com/genlayerlabs/genlayer-py/commit/f3a6efe63379c636f719ce8b8f5b43d1d6cc0b7d))

### Documentation

- Add changelog
  ([`2b65915`](https://github.com/genlayerlabs/genlayer-py/commit/2b6591556a99416cbc00ad0838425ba37ca0e654))

- **contributing**: Added commit standards and versioning
  ([`a4c0495`](https://github.com/genlayerlabs/genlayer-py/commit/a4c0495199f289682c2ee68a22bd2d3e697c48bf))

### Features

- Add assertions for tx receipt
  ([`8bccce2`](https://github.com/genlayerlabs/genlayer-py/commit/8bccce247b856c264340853449f27a652903c5d6))

### Testing

- Tx receipt assertions
  ([`7f054eb`](https://github.com/genlayerlabs/genlayer-py/commit/7f054eb7e449c21e823a61d1b9c47c5caf8c3e42))


## v0.3.0 (2025-06-04)

- feat: decode new leader receipt data

## v0.2.1 (2025-05-30)

- Initial Release
