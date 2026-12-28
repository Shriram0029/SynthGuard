<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/hero-light.svg" />
    <img alt="SynthGuard Layer 05 — Blockchain Consortium Intelligence" src="./assets/readme/hero-dark.svg" width="100%" />
  </picture>
</div>

# SynthGuard Layer 5 — Blockchain Consortium Intelligence

> **Key Innovation:** While AI can create convincing fake documents in minutes, it cannot fabricate years of real digital history anchored on an immutable consortium blockchain.

Layer 5 is the **Blockchain Verification & Consortium Intelligence** component of the SynthGuard synthetic identity fraud detection system. It provides a decentralized, privacy-preserving ledger on **Polygon Amoy Testnet** (Chain ID `80002`) for cross-platform fraud prevention, trust-score persistence, and immutable auditability.

---

## 📊 System Architecture

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/consortium-architecture-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/consortium-architecture-light.svg" />
    <img alt="Layer 5 End-to-End Consortium Architecture" src="./assets/readme/consortium-architecture-dark.svg" width="100%" />
  </picture>
</div>

```text
┌─────────────────────────────────────────────────────────────┐
│                    LAYER 5 ARCHITECTURE                      │
├─────────────────────────────────────────────────────────────┤
│  User Data (SSN, Name, DOB)                                  │
│         │                                                    │
│         ▼                                                    │
│  backend/blockchain_service.py  ← Python Web3 Backend        │
│    - hash_identity()            → SHA-256 (bytes32)          │
│    - check_identity()           → Read-only (0 gas)          │
│    - store_verified_identity()  → Gas-backed transaction     │
│    - flag_fraudulent_identity() → Gas-backed fraud flag      │
│         │                                                    │
│         ▼                                                    │
│  Web3 HTTPProvider (Alchemy RPC · Polygon Amoy · 80002)      │
│         │                                                    │
│         ▼                                                    │
│  contracts/SynthGuardConsortium.sol (Solidity ^0.8.20)       │
│    - identityHash (bytes32) | trustScore (uint8, 0-100)      │
│    - isFlagged (bool)       | flagReason (string)            │
│    - verificationCount      | timestamp (uint256)            │
└─────────────────────────────────────────────────────────────┘
```

### Cryptographic Identity Fingerprinting

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/fingerprint-pipeline-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/fingerprint-pipeline-light.svg" />
    <img alt="Cryptographic Identity Fingerprinting Pipeline" src="./assets/readme/fingerprint-pipeline-dark.svg" width="100%" />
  </picture>
</div>

### Smart Contract State & Permissioned Governance

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/contract-governance-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/contract-governance-light.svg" />
    <img alt="Smart Contract State and Governance" src="./assets/readme/contract-governance-dark.svg" width="100%" />
  </picture>
</div>

### Transaction & Baseline Fallback Lifecycle

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/transaction-lifecycle-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/transaction-lifecycle-light.svg" />
    <img alt="Transaction and Baseline Fallback Lifecycle" src="./assets/readme/transaction-lifecycle-dark.svg" width="100%" />
  </picture>
</div>

---

## 📁 File Structure & Explanations

### Root Directory Files

- **`hardhat.config.js`** — Hardhat configuration defining Solidity `0.8.20` (optimizer enabled, `runs: 200`), `polygon_amoy` network (`chainId: 80002`, `POLYGON_RPC_URL`, `PRIVATE_KEY`), and `POLYGONSCAN_API_KEY`.
- **`package.json` & `package-lock.json`** — Node.js dependencies (`hardhat ^2.22.0`, `@nomicfoundation/hardhat-toolbox ^3.0.0`, `@openzeppelin/contracts ^5.4.0`, `dotenv ^16.4.5`).
- **`.env`** *(gitignored)* — Stores `POLYGON_RPC_URL`, `PRIVATE_KEY`, and `POLYGONSCAN_API_KEY`. Never commit `.env` to version control.
- **`.gitignore`** — Excludes `.env`, `node_modules/`, `cache/`, `artifacts/`, and Python `__pycache__/`.
- **`deployment-info.json`** — Records the live Polygon Amoy deployment (`0xC8b2c748CdDF1980f2c75C39860d98a5691bdb81`, deployer `0x91F8c6a57e9363E125f3cbB947095a0F5602235C`, timestamp `2025-12-17T17:37:58.364Z`).

### `contracts/` Directory

- **`contracts/SynthGuardConsortium.sol`** — Solidity `^0.8.20` contract inheriting OpenZeppelin `Ownable`. Stores `IdentityRecord` structs mapped by `bytes32` identity hashes, enforces `onlyAuthorized` for writes (`storeIdentity`, `flagIdentity`), exposes `onlyOwner` verifier management (`authorizeVerifier`, `revokeVerifier`), and provides zero-gas `view` functions (`checkIdentity`, `getIdentityAge`).

### `scripts/` Directory

- **`scripts/deploy.js`** — Hardhat deployment script that deploys `SynthGuardConsortium`, logs the deployer balance, waits for confirmation, and writes `deployment-info.json`.
- **`scripts/generate_layer5_assets.py`** — Deterministic Python SVG generator for the Layer 5 README visual system.

### `backend/` Directory

- **`backend/config.py`** — Loads `POLYGON_RPC_URL` and `PRIVATE_KEY` from `.env`, sets `CONTRACT_ADDRESS` and `WALLET_ADDRESS`, and embeds `CONTRACT_ABI`.
- **`backend/blockchain_service.py`** — Python Web3 integration (`BlockchainService`) with `BASELINE_TRUST_SCORE = 76` for first-time users and RPC fallback:
  - `hash_identity(ssn, name, dob)` → `0x` + 64-char SHA-256 hex digest.
  - `check_identity(ssn, name, dob)` → Read-only `call()` (0 gas).
  - `store_verified_identity(ssn, name, dob, trust_score)` → Signed transaction (`gas: 200000`).
  - `flag_fraudulent_identity(ssn, name, dob, reason)` → Signed fraud-flag transaction.
- **`backend/__init__.py`** — Marks `backend/` as a Python package.

### `test/` & Build Directories

- **`test_layer5_complete.py`** — Comprehensive 7-case Python end-to-end test suite against Polygon Amoy.
- **`test/SynthGuard.test.js`** — Default Hardhat `Lock` sample test file.
- **`artifacts/`, `cache/`, `node_modules/`** — Hardhat compilation outputs and Node.js packages.

---

## 🔄 Complete Workflow

1. **Initial Setup:** `npm install` and `pip install web3 python-dotenv`
2. **Configuration:** Create `.env` with `POLYGON_RPC_URL`, `PRIVATE_KEY`, and `POLYGONSCAN_API_KEY`.
3. **Compile Contract:** `npx hardhat compile` (outputs to `artifacts/contracts/SynthGuardConsortium.sol/SynthGuardConsortium.json`).
4. **Deploy Contract:** `npx hardhat run scripts/deploy.js --network polygon_amoy` (writes `deployment-info.json`).
5. **Configure Backend:** Update `CONTRACT_ADDRESS` and `WALLET_ADDRESS` in `backend/config.py`.
6. **Test:** `python test_layer5_complete.py` (7 test cases).
7. **Hardhat CLI Tasks:**

```shell
npx hardhat help
npx hardhat test
REPORT_GAS=true npx hardhat test
npx hardhat node
npx hardhat ignition deploy ./ignition/modules/Lock.js
```

---

## 🔐 Security Notes

- **Private Key Security:** Never commit `.env` or hardcode `PRIVATE_KEY`. Use a dedicated testnet wallet for Amoy.
- **Data Privacy:** Raw PII (SSN/Aadhaar, name, DOB) is normalized and hashed off-chain via SHA-256 (`bytes32`). Only the irreversible hash is written on-chain.
- **Access Control:** State-mutating functions (`storeIdentity`, `flagIdentity`) are restricted via `onlyAuthorized`; verifier onboarding/revocation is restricted via OpenZeppelin `onlyOwner`.

## 📊 Gas Costs & 🌐 Network Information

- **Read Operations (`checkIdentity`, `getIdentityAge`):** Free (0 gas).
- **Write Operations (`storeIdentity`, `flagIdentity`):** ~50,000–150,000 gas (configured `gas: 200000` in `blockchain_service.py`).
- **Polygon Amoy Testnet (Current):** Chain ID `80002`, Contract `0xC8b2c748CdDF1980f2c75C39860d98a5691bdb81`, Explorer: [amoy.polygonscan.com](https://amoy.polygonscan.com/address/0xC8b2c748CdDF1980f2c75C39860d98a5691bdb81).
- **Polygon Mainnet (Production):** Chain ID `137`, requires POL/MATIC for gas.

## 🐛 Troubleshooting

- **"Failed to connect to Polygon":** Verify `POLYGON_RPC_URL` in `.env` and network connectivity.
- **"Insufficient funds":** Fund the deployer/verifier wallet with Amoy test MATIC/POL.
- **"Contract address not found":** Ensure `CONTRACT_ADDRESS` in `backend/config.py` matches `deployment-info.json`.
- **"Module not found":** Run `python -m test_layer5_complete` or ensure `backend/__init__.py` exists.
- **"rawTransaction attribute error":** Use `signed_tx.raw_transaction` (Web3.py v6+ convention, already implemented in `blockchain_service.py`).

## 📈 Performance & 🎯 Production Deployment

- **Read latency:** ~200–500 ms via Alchemy HTTP RPC.
- **Write confirmation:** ~2–5 seconds on Polygon Amoy.
- **Mainnet Checklist:** Audit `SynthGuardConsortium.sol`, rotate to hardware/KMS-backed keys, fund mainnet wallet, update `hardhat.config.js` & `backend/config.py`, and verify on Polygonscan.

## 📚 Additional Resources & 📜 License

- [Polygon Amoy Faucet](https://faucet.polygon.technology/) · [Amoy Polygonscan](https://amoy.polygonscan.com/) · [Hardhat Docs](https://hardhat.org/docs) · [Web3.py Docs](https://web3py.readthedocs.io/)
- **License:** MIT (aligned with SynthGuard repository).
