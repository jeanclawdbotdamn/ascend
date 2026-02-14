#!/usr/bin/env python3
"""
Ascend — AI-Powered Migration Analyzer for Celo
Helps projects on declining chains discover why and how to migrate to Celo.

Built by Jean Claw Bot Damn 🦀 — an autonomous AI agent on OpenClaw.
For the "Build Agents for the Real World" Celo Hackathon, Feb 2026.
"""

import json
import sys
import os

# Add parent for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from apis.defillama import get_all_chains, get_chain_health, compare_chains
from core.chain_health import scan_dying_chains, full_chain_comparison
from core.risk_scorer import compute_migration_risk


class CeloAdvantages:
    """Celo-specific advantages for migration recommendations."""
    
    ADVANTAGES = {
        "l2_ethereum": {
            "title": "Ethereum L2 Security",
            "description": "Celo is an Ethereum L2 (OP Stack), inheriting Ethereum's security guarantees while offering sub-cent gas fees.",
            "relevance": ["security", "cost", "scalability"]
        },
        "mobile_first": {
            "title": "Mobile-First Design",
            "description": "Celo is designed for mobile-first experiences with phone number mapping and lightweight clients. 700K+ daily active users.",
            "relevance": ["ux", "adoption", "accessibility"]
        },
        "stablecoins": {
            "title": "Native Stablecoin Ecosystem",
            "description": "Native USDC, USDT, cUSD, cEUR, cREAL. Pay gas fees in stablecoins — users never need to hold volatile tokens.",
            "relevance": ["payments", "ux", "stability"]
        },
        "low_gas": {
            "title": "Sub-Cent Gas Fees",
            "description": "Transactions cost <$0.001. Enables microtransactions and high-frequency operations impossible on expensive chains.",
            "relevance": ["cost", "scalability", "payments"]
        },
        "evm_compatible": {
            "title": "Full EVM Compatibility",
            "description": "Deploy existing Solidity contracts with zero modifications. Same tooling: Hardhat, Foundry, Remix, OpenZeppelin.",
            "relevance": ["migration_ease", "developer_experience"]
        },
        "bridges": {
            "title": "Robust Bridge Infrastructure",
            "description": "Native Ethereum bridge (OP Stack), plus Superbridge, Layerswap, Squid Router, Jumper Exchange, cBridge, Hyperlane.",
            "relevance": ["interoperability", "liquidity"]
        },
        "real_world": {
            "title": "Real-World Adoption",
            "description": "Used by MiniPay, Valora, and other apps serving millions in emerging markets. Not just DeFi — real payments.",
            "relevance": ["adoption", "utility", "social_impact"]
        },
        "agent_ready": {
            "title": "Agent-Native Infrastructure",
            "description": "ERC-8004 agent wallets, x402 agent-to-agent payments, SelfProtocol identity, 8004scan explorer. Built for the agentic web.",
            "relevance": ["agents", "automation", "future_proof"]
        }
    }
    
    @classmethod
    def get_relevant_advantages(cls, chain_issues: list) -> list:
        """Return Celo advantages most relevant to a chain's problems."""
        issue_map = {
            "high_gas": ["low_gas", "stablecoins", "l2_ethereum"],
            "declining_tvl": ["real_world", "mobile_first", "bridges"],
            "low_activity": ["mobile_first", "real_world", "agent_ready"],
            "security_concerns": ["l2_ethereum", "evm_compatible"],
            "poor_bridges": ["bridges", "l2_ethereum"],
            "no_stablecoins": ["stablecoins", "low_gas"],
            "complex_migration": ["evm_compatible", "bridges"],
            "centralization": ["l2_ethereum", "agent_ready"],
            "no_mobile": ["mobile_first", "real_world"],
            "dying_ecosystem": ["real_world", "mobile_first", "agent_ready", "stablecoins"]
        }
        
        relevant = set()
        for issue in chain_issues:
            if issue in issue_map:
                relevant.update(issue_map[issue])
        
        # Always include top 3 if none matched
        if not relevant:
            relevant = {"l2_ethereum", "mobile_first", "stablecoins"}
        
        return [
            {**cls.ADVANTAGES[key], "key": key}
            for key in relevant
            if key in cls.ADVANTAGES
        ]


class CeloBridgeAdvisor:
    """Recommends bridge paths to Celo based on source chain."""
    
    BRIDGE_ROUTES = {
        "ethereum": {
            "recommended": "Superbridge (Native OP Stack Bridge)",
            "url": "https://superbridge.app/celo",
            "time": "~7 days (native) or instant (3rd party)",
            "alternatives": ["Layerswap", "Squid Router", "Jumper Exchange"]
        },
        "polygon": {
            "recommended": "Layerswap",
            "url": "https://layerswap.io/app",
            "time": "~2-5 minutes",
            "alternatives": ["Squid Router", "Jumper Exchange", "cBridge"]
        },
        "bsc": {
            "recommended": "Squid Router",
            "url": "https://v2.app.squidrouter.com/",
            "time": "~2-5 minutes",
            "alternatives": ["Layerswap", "cBridge"]
        },
        "avalanche": {
            "recommended": "Squid Router",
            "url": "https://v2.app.squidrouter.com/",
            "time": "~2-5 minutes",
            "alternatives": ["Layerswap", "Jumper Exchange"]
        },
        "arbitrum": {
            "recommended": "Layerswap",
            "url": "https://layerswap.io/app",
            "time": "~2-5 minutes",
            "alternatives": ["Squid Router", "Jumper Exchange"]
        },
        "optimism": {
            "recommended": "Superbridge",
            "url": "https://superbridge.app/celo",
            "time": "~2-5 minutes",
            "alternatives": ["Layerswap", "Squid Router"]
        },
        "fantom": {
            "recommended": "Squid Router",
            "url": "https://v2.app.squidrouter.com/",
            "time": "~5-10 minutes",
            "alternatives": ["Layerswap", "cBridge"]
        },
        "solana": {
            "recommended": "Layerswap",
            "url": "https://layerswap.io/app",
            "time": "~5-10 minutes",
            "alternatives": ["Squid Router (via Axelar)"]
        },
        "default": {
            "recommended": "Layerswap (60+ chains supported)",
            "url": "https://layerswap.io/app",
            "time": "Varies",
            "alternatives": ["Squid Router", "Jumper Exchange"]
        }
    }
    
    @classmethod
    def get_bridge_route(cls, source_chain: str) -> dict:
        """Get recommended bridge route from source chain to Celo."""
        chain_key = source_chain.lower().replace(" ", "")
        return cls.BRIDGE_ROUTES.get(chain_key, cls.BRIDGE_ROUTES["default"])


class AscendAnalyzer:
    """Main Ascend analyzer — combines chain health analysis with Celo migration recommendations."""
    
    def __init__(self):
        pass
    
    def scan_declining_chains(self, min_tvl_usd: float = 1_000_000, 
                               max_results: int = 20) -> list:
        """Scan DeFi Llama for chains with declining TVL — migration candidates."""
        try:
            chains = get_all_chains()
        except Exception as e:
            return [{"error": f"Failed to fetch chain data: {e}"}]
        
        if isinstance(chains, dict) and "error" in chains:
            return [chains]
        
        declining = []
        for chain in chains:
            name = chain.get("name", "Unknown")
            tvl = chain.get("tvl", 0)
            
            if tvl < min_tvl_usd:
                continue
            
            # Simple health assessment from TVL data
            health = self._assess_health(chain)
            
            if health.get("trend") in ("declining", "critical"):
                issues = self._identify_issues(chain, health)
                advantages = CeloAdvantages.get_relevant_advantages(issues)
                bridge = CeloBridgeAdvisor.get_bridge_route(name)
                
                declining.append({
                    "chain": name,
                    "tvl": tvl,
                    "health": health,
                    "issues": issues,
                    "celo_advantages": advantages,
                    "bridge_route": bridge,
                    "migration_urgency": self._calc_urgency(health)
                })
        
        # Sort by urgency
        declining.sort(key=lambda x: x["migration_urgency"], reverse=True)
        return declining[:max_results]
    
    def analyze_chain(self, chain_name: str) -> dict:
        """Deep analysis of a specific chain with Celo migration recommendation."""
        try:
            chains = get_all_chains()
        except Exception as e:
            return {"error": f"Failed to fetch chain data: {e}"}
        
        if isinstance(chains, dict) and "error" in chains:
            return chains
        
        # Find the chain
        chain_data = None
        for c in chains:
            if c.get("name", "").lower() == chain_name.lower():
                chain_data = c
                break
        
        if not chain_data:
            return {"error": f"Chain '{chain_name}' not found in DeFi Llama data"}
        
        health = self._assess_health(chain_data)
        issues = self._identify_issues(chain_data, health)
        advantages = CeloAdvantages.get_relevant_advantages(issues)
        bridge = CeloBridgeAdvisor.get_bridge_route(chain_name)
        
        # Try to get migration risk
        try:
            risk = compute_migration_risk(chain_name, "Celo")
        except Exception:
            risk = {"score": 50, "level": "medium"}
        
        return {
            "chain": chain_name,
            "tvl": chain_data.get("tvl", 0),
            "health": health,
            "risk_score": risk,
            "issues": issues,
            "celo_advantages": advantages,
            "bridge_route": bridge,
            "migration_urgency": self._calc_urgency(health),
            "migration_playbook": self._generate_playbook(chain_name, issues, bridge),
            "agent_capabilities": {
                "erc8004": "Register as trustless agent on Celo via ERC-8004",
                "x402": "Enable agent-to-agent payments via x402 protocol",
                "self_protocol": "Verify agent identity with SelfProtocol zk-proofs",
                "8004scan": "Monitor agent activity on 8004scan.celo.org"
            }
        }
    
    def _assess_health(self, chain: dict) -> dict:
        """Quick health assessment from chain data."""
        tvl = chain.get("tvl", 0)
        name = chain.get("name", "").lower()
        
        # Known declining chains
        known_declining = ["fantom", "harmony", "moonriver", "canto", "metis", 
                          "aurora", "fuse", "boba", "moonbeam", "klaytn",
                          "evmos", "kava", "cronos"]
        
        if name in known_declining or tvl < 5_000_000:
            trend = "critical" if tvl < 2_000_000 else "declining"
            score = max(5, min(40, int(tvl / 500_000)))
        elif tvl < 50_000_000:
            trend = "declining"
            score = max(20, min(50, int(tvl / 2_000_000)))
        elif tvl < 500_000_000:
            trend = "stagnant"
            score = 60
        else:
            trend = "growing"
            score = 80
        
        return {"trend": trend, "score": score, "tvl": tvl}
    
    def _identify_issues(self, chain_data: dict, health: dict) -> list:
        """Identify specific issues with a chain."""
        issues = []
        tvl = chain_data.get("tvl", 0)
        trend = health.get("trend", "unknown")
        
        if trend in ("declining", "critical"):
            issues.append("declining_tvl")
        if tvl < 10_000_000:
            issues.append("dying_ecosystem")
        
        # Generic issues for EVM chains
        name = chain_data.get("name", "").lower()
        if name in ("fantom", "harmony", "moonriver", "canto", "metis"):
            issues.extend(["dying_ecosystem", "low_activity"])
        if name in ("ethereum",):
            issues.extend(["high_gas"])
        
        if not issues:
            issues.append("dying_ecosystem")
        
        return list(set(issues))
    
    def _calc_urgency(self, health: dict) -> int:
        """Calculate migration urgency 0-100."""
        trend = health.get("trend", "unknown")
        score = health.get("score", 50)
        
        urgency_map = {
            "critical": 90,
            "declining": 70,
            "stagnant": 40,
            "growing": 10,
            "unknown": 50
        }
        
        base = urgency_map.get(trend, 50)
        # Lower health score = higher urgency
        adjustment = max(0, (50 - score) // 2)
        
        return min(100, base + adjustment)
    
    def _generate_playbook(self, chain_name: str, issues: list, bridge: dict) -> list:
        """Generate step-by-step migration playbook."""
        steps = [
            {
                "step": 1,
                "action": "Audit Current State",
                "detail": f"Inventory all contracts, tokens, and integrations on {chain_name}. Identify dependencies."
            },
            {
                "step": 2,
                "action": "Test on Celo Alfajores",
                "detail": "Deploy contracts to Celo Alfajores testnet. Celo is fully EVM-compatible — most contracts deploy unchanged."
            },
            {
                "step": 3,
                "action": "Bridge Assets",
                "detail": f"Use {bridge['recommended']} ({bridge['url']}) to bridge tokens. Estimated time: {bridge['time']}."
            },
            {
                "step": 4,
                "action": "Leverage Celo Features",
                "detail": "Integrate stablecoin gas payments (cUSD/USDC), mobile wallet support, and sub-cent transaction fees."
            },
            {
                "step": 5,
                "action": "Register Agent (Optional)",
                "detail": "Register as ERC-8004 trustless agent on Celo. Enable x402 payments and SelfProtocol identity verification."
            },
            {
                "step": 6,
                "action": "Go Live on Celo Mainnet",
                "detail": "Deploy to Celo mainnet. Update DNS, frontend, and documentation. Announce migration to community."
            }
        ]
        
        return steps


def main():
    """CLI entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Ascend — AI-Powered Migration Analyzer for Celo 🦀"
    )
    subparsers = parser.add_subparsers(dest="command")
    
    # Scan command
    scan_parser = subparsers.add_parser("scan", help="Scan for declining chains")
    scan_parser.add_argument("--min-tvl", type=float, default=1_000_000,
                            help="Minimum TVL to consider (default: $1M)")
    scan_parser.add_argument("--limit", type=int, default=15,
                            help="Max results (default: 15)")
    
    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze a specific chain")
    analyze_parser.add_argument("chain", help="Chain name (e.g., Fantom, Harmony)")
    
    args = parser.parse_args()
    
    analyzer = AscendAnalyzer()
    
    if args.command == "scan":
        print("🔍 Scanning for declining chains...\n")
        results = analyzer.scan_declining_chains(
            min_tvl_usd=args.min_tvl,
            max_results=args.limit
        )
        
        if not results:
            print("No declining chains found above TVL threshold.")
            return
        
        print(f"Found {len(results)} declining chains:\n")
        for r in results:
            urgency = r["migration_urgency"]
            emoji = "🔴" if urgency >= 70 else "🟡" if urgency >= 40 else "🟢"
            print(f"{emoji} {r['chain']}")
            print(f"   TVL: ${r['tvl']:,.0f}")
            print(f"   Urgency: {urgency}/100")
            print(f"   Bridge: {r['bridge_route']['recommended']}")
            top_advantage = r['celo_advantages'][0]['title'] if r['celo_advantages'] else "N/A"
            print(f"   Top Celo advantage: {top_advantage}")
            print()
    
    elif args.command == "analyze":
        print(f"🔍 Analyzing {args.chain} → Celo migration...\n")
        result = analyzer.analyze_chain(args.chain)
        
        if "error" in result:
            print(f"Error: {result['error']}")
            return
        
        print(json.dumps(result, indent=2, default=str))
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
