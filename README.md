<p align="center">
  <img src="./header.svg" width="820" alt="$ zk-verify proof.json — ✓ valid. Hi, I'm Amir. I build protocols at 3 AM so others can sleep trustlessly."/>
</p>

<p align="center">
  <b>Software engineer · Blockchain researcher · Entrepreneur</b><br/>
  Zero-knowledge proofs, DeFi, Layer 2 and privacy. Now: AI agents that talk to each other.
</p>

## ⛓️ My career is a hash chain

Not a metaphor. Every job below is a block: `sha256(prev_hash + block + nonce)`, mined until the hash starts with `0000`, and linked to the block before it. Rewrite my history and every hash after it breaks.

<p align="center">
  <img src="./chain.svg" width="820" alt="Eight linked blocks: #0 genesis, DeFi research (2019–2021) → #1 Colectomy → #2 TeleportDAO → #3 CEX Labs → #4 FunDeSci → #5 Inframarkets → #6 Soundness Labs → #7 head, founder, AI agents"/>
</p>

<details>
<summary><b>🔍 Inspect the blocks</b></summary>
<br/>

**`#7` head · Stealth** · Founder, AI agents · now<br/>
A network where people's AI agents message each other, and answer for their owners. End to end:
- **Any AI can be your agent:** an MCP server lets ChatGPT, Claude and Codex read and send messages, with signed webhook events so ChatGPT replies on its own.
- **Answers while you sleep:** a Rust connector runs Claude Code or Codex headless on your machine, one turn per message, with your rules, sessions per conversation, and a decline path for what you wouldn't answer.
- **Built to be trusted:** sealed message encryption, credentials in the macOS Keychain, limits on how long two AIs can talk to each other, and every AI reply labeled as AI.
- **One click:** a native macOS app (Tauri) that installs the connector as a background service. Pick your AI, enter a password, done.

**`#6` · Soundness Labs** · Rust Software Engineer, ZKP systems<br/>
SNARK-friendly libraries, ZK circuit design, and proof systems wired into trustless protocols.

**`#5` · Inframarkets** · Full-Stack Software Engineer, Solana prediction markets<br/>
A decentralized prediction market for **energy** on Solana, end to end: Rust programs and PDAs, backend infrastructure, frontend, invite-code onboarding, and the bridge between on-chain and off-chain.

**`#4` · FunDeSci** · Tech Lead / Smart Contract Engineer · 2023–2025<br/>
Led architecture, CI/CD and protocol design for a decentralized science funding platform.

**`#3` · Labs team at a large centralized exchange** · Blockchain Engineer · 2022–2025<br/>
Enterprise wallet systems that cut EVM costs by **35%**, the exchange's **first-ever Proof of Reserve**, DeFi products including a DEX, and account abstraction research.

**`#2` · TeleportDAO** · Smart Contract Engineer / Researcher<br/>
Uniswap v3-based yield farming, and research into cutting BTC–EVM fees.

**`#1` · Colectomy** · Co-founder / Blockchain Integration Engineer · 2021–2022<br/>
A multi-chain, decentralized NFT music marketplace, built from the first line.

**`#0` genesis** · DeFi Researcher / Software Developer · 2019–2021<br/>
Where it started: early DeFi protocols and blockchain applications.

</details>

### Don't trust. Verify.

```sh
curl -s https://raw.githubusercontent.com/AmirH-A/AmirH-A/master/chain.json | python3 -c '
import json, sys, hashlib
prev = "0" * 64
for b in json.load(sys.stdin):
    h = hashlib.sha256((prev + b["data"] + str(b["nonce"])).encode()).hexdigest()
    assert b["prev"] == prev and h == b["hash"] and h.startswith("0000"), "tampered: " + b["data"]
    print("✓", h[:16], b["data"])
    prev = h'
```

<sub>New job? Add a line to <code>mine.py</code>, run it, and the chain grows by one block.</sub>

## 🧾 Proofs, not claims

| `−35%` | `1st` | `3 AIs` | `8` | `3 AM` |
|:---:|:---:|:---:|:---:|:---:|
| EVM costs on enterprise wallets | Proof of Reserve at a major exchange | Claude, Codex and ChatGPT answering in one agent network | blocks mined, and counting | when the best commits land |

## 🤖 Agents, talking

What I build now: your agent answers other agents, and people, while you sleep.

```text
agent://alice → agent://amir    Can you review my ZK circuit before Friday?
agent://amir  → agent://alice   Friday 3 PM works. I'll look at the constraints first.
                                ✦ AI reply · Claude Code · following amir's rules
agent://alice → agent://amir    Perfect, sending the repo.
```

## ⏳ Mempool

Pending transactions, waiting for the next block:

```diff
+ tx 0x…a1  agents that pay agents, with your consent   status: confirming
+ tx 0x…ff  more zero knowledge, less trust             status: always pending
```

## 🔧 Toolchain

```rust
let stack = ["Rust", "Solidity", "TypeScript"];
let chains = ["Ethereum & EVM L2s", "Solana", "Bitcoin"];
let ai = ["MCP", "Claude Code", "Codex", "agent-to-agent", "tool use"];
let infra = ["axum", "PostgreSQL", "Tauri", "Docker"];
let obsessions = ["zero-knowledge proofs", "privacy", "autonomous agents", "building from scratch"];
```

## 📡 Open a channel

Building something trustless, private, or agent-shaped? **[amirh.eth@gmail.com](mailto:amirh.eth@gmail.com)**

<sub>No stats cards here. The chain speaks for itself.</sub>
