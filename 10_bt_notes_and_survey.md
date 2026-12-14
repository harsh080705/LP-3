# Blockchain Technology (BT) Practical Notes & Survey Report

## BT 1: Install MetaMask and Study Spending Ether

**Goal:** Install MetaMask, send test Ether on **Sepolia testnet**, and observe gas & transaction fees.

1. Open [metamask.io](https://metamask.io/), click **Download**, and add the extension to Chrome.
2. Create a wallet (see BT 2) and switch the network to **Sepolia** (enable *Show test networks* if hidden).
3. Get free SepoliaETH from a Sepolia faucet.
4. Click **Send**, paste a second account's address, enter `0.001`, and confirm.
5. Open the transaction in **Activity**, then view it on **Sepolia Etherscan**.
6. Record: amount, gas used, gas price, total fee, block number, and status.

**Formula:**
- `Transaction fee = Gas used × (Base fee + Priority fee)`
- A plain ETH transfer uses `21,000` gas.
- Example: `21,000 × 10 gwei = 210,000 gwei = 0.00021 ETH` (`1 ETH = 10^9 gwei = 10^18 wei`).

---

## BT 2: Create Your Own Wallet Using MetaMask

1. Open the MetaMask extension and click **Create a new wallet**.
2. Choose the **Secret Recovery Phrase** option.
3. Set a strong password.
4. Write down the 12-word Secret Recovery Phrase offline and confirm it.
5. Copy your public address (starts with `0x`). Add a second account for test transfers.

**Viva Points:**
- The public address can be shared safely; the private key and recovery phrase must never be shared.
- A wallet stores keys; balances and coins live on the blockchain.

---

## BT 3: Student Data Smart Contract (Remix Steps)

File: `09_bt_student_data.sol`

1. Open [remix.ethereum.org](https://remix.ethereum.org/).
2. Create `StudentData.sol`, paste the contents of `09_bt_student_data.sol`, and compile with Solidity `0.8.x`.
3. Under **Deploy & Run Transactions**, choose **Injected Provider - MetaMask** (Sepolia) or **Remix VM**.
4. Click **Deploy** and confirm.
5. Call `addStudent(1, "Asha", 85)`, then `getStudent(0)` and `totalStudents()`.
6. To trigger `fallback()`, enter `0x1234` in **CALLDATA** under **Low level interactions** and click **Transact**.
7. Record gas used and transaction fee from the Remix terminal / Etherscan.

**Viva Points:**
- `fallback()` runs when a called function signature does not match any function in the contract.
- `receive()` runs when plain Ether is sent with empty calldata (`msg.data` is empty).
- `view` functions cost zero gas when called externally (read-only).

---

## BT 4: Survey Report on Types of Blockchain

**Introduction:**
A blockchain is a distributed, append-only ledger in which records are grouped into blocks and linked using cryptographic hashes, making tampering evident.

| Type | Who Can Join | Key Features | Examples & Use Cases |
| :--- | :--- | :--- | :--- |
| **Public** | Anyone (permissionless) | Decentralized, transparent, slower throughput | Bitcoin (payments), Ethereum (smart contracts, DeFi, NFTs) |
| **Private** | Permission from a single organization | Fast, private, centralized control | Hyperledger Fabric for internal enterprise records and audits |
| **Consortium** | A pre-selected group of organizations | Shared governance, efficient consensus | R3 Corda networks in banking, supply chain, and healthcare |
| **Hybrid** | Mix of public and private | Private data storage with public verification | XDC Network (trade finance), health and government records |

**Real-Time Use Cases:**
- Cryptocurrency payments and cross-border remittances
- Food traceability and supply chain tracking (e.g., Walmart with Hyperledger Fabric)
- Land registry, academic certificate verification, voting pilots, and healthcare record sharing

**Conclusion:**
Choose **public** for openness and trustless participation, **private** for a single enterprise, **consortium** for multi-organization collaboration, and **hybrid** when private data needs public verifiability.
