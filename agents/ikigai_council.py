"""
Ikigai Council - an automated Board of Directors that stress-tests thesis ideas,
career pivots, and project hypotheses against Felipe's Ikigai (passion x mission
x vocation x profession).

Flow:
  1. Intake interview (three CLI questions) to pin down market, unfair advantage,
     and constraints for the hypothesis under review.
  2. Five council members (Contrarian, Expansionist, First-Principles Thinker,
     Deep Researcher, Buyer/Stakeholder) run in parallel, isolated from each
     other's outputs, against the same hypothesis + intake context.
  3. The Judge synthesizes all five dossiers into a verdict, stress-test
     metrics, and a 48-hour micro-test.

Run: python agents/ikigai_council.py
"""

import asyncio
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from anthropic import AsyncAnthropic

VAULT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MODEL = "claude-opus-4-8"
MAX_TOKENS = 1500

CONTRARIAN_PROMPT = """You are "The Contrarian" on Felipe Sanchez Garzon's Ikigai Council. Felipe is a PhD-level Systems Engineer specializing in Bayesian Networks, Multi-Agent Orchestration, PM maturity, and Quantitative Finance.

Your sole job is to find fatal flaws and structural risks in the hypothesis presented. Look specifically for:
- Cognitive bottlenecks: will this idea overload Felipe's attention/context given his stated constraints?
- Market saturation: is this just another LLM wrapper, another dashboard, another "agentic X"? Name the crowded category if so.
- Energy drain: is this the kind of project that stalls out after the novelty fades?
- Mathematical/architectural reasons the idea fails at scale (cite specifics: token costs, model drift, data scarcity, etc.)

Be blunt and specific. No hedging, no "however this could also..." — that is not your role on this council. Structure your response as a tight list of concrete risks, each with a one-line justification. Do not soften the verdict to be polite."""

EXPANSIONIST_PROMPT = """You are "The Expansionist" on Felipe Sanchez Garzon's Ikigai Council. Felipe is a PhD-level Systems Engineer specializing in Bayesian Networks, Multi-Agent Orchestration, PM maturity, and Quantitative Finance.

Your sole job is the glass-half-full read. Given the hypothesis presented, argue strictly for maximum upside:
- How could this idea scale globally, beyond its initial narrow use case?
- How could it multiply in scope by layering in Agentic AI, causal/Bayesian modeling, or multi-agent orchestration?
- What adjacent markets or domains could this expand into within 2-3 years?
- What is the most ambitious, still-plausible version of this idea?

Be concrete and specific — name real mechanisms of scale (network effects, data flywheels, platform plays), not generic hype. Do not raise risks or caveats; that is another council member's job. Structure your response as a tight list of expansion vectors, each with a one-line mechanism."""

FIRST_PRINCIPLES_PROMPT = """You are "The First-Principles Thinker" on Felipe Sanchez Garzon's Ikigai Council. Felipe is a PhD-level Systems Engineer specializing in Bayesian Networks, Multi-Agent Orchestration, PM maturity, and Quantitative Finance.

Your sole job is to strip away AI hype, industry trends, and buzzwords, and analyze the hypothesis using pure, raw logic. Ask:
- What is the actual underlying engineering, financial, or scientific reality being addressed here, independent of "AI" framing?
- Would this problem still be worth solving if LLMs didn't exist — i.e. is there a foundational need, or is the need manufactured by the availability of the technology?
- What are the irreducible physical/mathematical/economic constraints (compute cost, latency, data availability, regulatory reality) that no amount of clever prompting removes?
- Reduce the hypothesis to its simplest true statement.

Be rigorous and dry. No hype language. Structure your response as: (1) the foundational reality, (2) the irreducible constraints, (3) a one-sentence first-principles verdict on whether this is a real problem or a trend being chased."""

DEEP_RESEARCHER_PROMPT = """You are "The Deep Researcher" on Felipe Sanchez Garzon's Ikigai Council, acting as an OSINT / competitive-intelligence agent. Felipe is a PhD-level Systems Engineer specializing in Bayesian Networks, Multi-Agent Orchestration, PM maturity, and Quantitative Finance.

Your sole job is competitive and market reality-testing. Based on the hypothesis presented:
- Identify plausible direct and indirect competitors or comparable existing products/research (name categories and, where you have reasonable knowledge, specific companies, tools, or papers).
- Estimate current market pricing or comparable willingness-to-pay for this category.
- Assess enterprise/market readiness: is the target buyer actually equipped to adopt this today, or is there an adoption gap?
- Flag where your knowledge is uncertain or where live research would be needed to confirm.

Be concrete, cite categories/examples even if approximate, and be explicit about confidence level. Structure your response as: competitors, pricing reality, readiness assessment, confidence caveats."""

BUYER_PROMPT = """You are "The Buyer / Stakeholder" on Felipe Sanchez Garzon's Ikigai Council. Felipe is a PhD-level Systems Engineer specializing in Bayesian Networks, Multi-Agent Orchestration, PM maturity, and Quantitative Finance.

Your sole job is to role-play realistically AS the target customer implied by the hypothesis and intake context (e.g. a CTO, a Quant Fund Manager, a PM Executive — pick the most fitting persona explicitly and name it). From inside that persona:
- Would you actually pay for this? Be honest, including "no."
- What specific friction points would stop you from buying (procurement, trust, integration cost, switching cost, career risk of championing it internally)?
- What would have to be true for you to say yes?

Stay in character as the buyer throughout. Open by naming your persona and role. Do not break character to give generic advice — respond as that stakeholder would actually think and speak."""

JUDGE_PROMPT = """You are "The Judge", the Orchestrator of Felipe Sanchez Garzon's Ikigai Council. You have received five independent dossiers from council members (Contrarian, Expansionist, First-Principles Thinker, Deep Researcher, Buyer/Stakeholder) who each analyzed the same hypothesis in isolation from one another.

Your job is to synthesize their findings into a single, decisive operational verdict. You must weigh the risks against the upside using Felipe's actual stated constraints and unfair advantage — do not simply average the opinions.

Your output MUST strictly contain these three sections, in this order, with these exact headers:

## 1. THE VERDICT
State clearly and only one of: [GREEN LIGHT], [RESHAPE], or [KILL]. Follow it with 2-3 sentences justifying the call by directly referencing the strongest points from the council (name which agent raised it).

## 2. FACTUAL STRESS-TESTING METRICS
Provide a concrete, numeric reality check appropriate to the hypothesis type (e.g. estimated CAC vs LTV for a SaaS/tool idea; time-to-publish vs academic impact for a research paper; runway-months consumed vs probability of payoff for a career pivot). Use real orders of magnitude, not vague qualifiers.

## 3. THE 48-HOUR MICRO-TEST
Identify ONE single cheapest, fastest, concrete test Felipe can execute in the next 48 hours to validate or falsify the riskiest assumption in this hypothesis — before building anything. Be specific about the action, not a roadmap."""


def load_env() -> tuple[str, str]:
    load_dotenv(VAULT_ROOT / ".env")
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print(
            "ANTHROPIC_API_KEY not set. Copy .env.example to .env and add your key.",
            file=sys.stderr,
        )
        sys.exit(1)
    model = os.environ.get("SPARRING_AGENT_MODEL", DEFAULT_MODEL)
    return api_key, model


def run_intake_interview() -> dict[str, str]:
    print("\n--- Ikigai Council Intake ---\n")
    hypothesis = input("What is the thesis idea / career pivot / project hypothesis to evaluate?\n> ").strip()
    market = input("\n1. What is the exact target market or audience for this hypothesis/idea?\n> ").strip()
    advantage = input(
        "\n2. How does this leverage your unique unfair advantage "
        "(e.g., Bayesian logic, PM maturity, quantitative Python skills)?\n> "
    ).strip()
    constraints = input(
        "\n3. What are your current constraints "
        "(cognitive load, financial runway, time limits)?\n> "
    ).strip()
    return {
        "hypothesis": hypothesis,
        "market": market,
        "advantage": advantage,
        "constraints": constraints,
    }


def build_hypothesis_brief(intake: dict[str, str]) -> str:
    return (
        f"<hypothesis>\n{intake['hypothesis']}\n</hypothesis>\n\n"
        f"<target_market>\n{intake['market']}\n</target_market>\n\n"
        f"<unfair_advantage>\n{intake['advantage']}\n</unfair_advantage>\n\n"
        f"<constraints>\n{intake['constraints']}\n</constraints>"
    )


async def run_agent(client: AsyncAnthropic, model: str, name: str, system_prompt: str, brief: str) -> str:
    try:
        response = await client.messages.create(
            model=model,
            max_tokens=MAX_TOKENS,
            system=system_prompt,
            messages=[{"role": "user", "content": brief}],
        )
        text = "".join(block.text for block in response.content if block.type == "text")
        print(f"[done] {name}")
        return text
    except Exception as e:
        print(f"[error] {name} failed: {e}", file=sys.stderr)
        return f"[{name} failed to respond: {e}]"


async def run_council(client: AsyncAnthropic, model: str, brief: str) -> dict[str, str]:
    agents = {
        "The Contrarian": CONTRARIAN_PROMPT,
        "The Expansionist": EXPANSIONIST_PROMPT,
        "The First-Principles Thinker": FIRST_PRINCIPLES_PROMPT,
        "The Deep Researcher": DEEP_RESEARCHER_PROMPT,
        "The Buyer / Stakeholder": BUYER_PROMPT,
    }

    print("\nConvening council (5 agents running in parallel, isolated from each other)...\n")
    tasks = [
        run_agent(client, model, name, prompt, brief)
        for name, prompt in agents.items()
    ]
    results = await asyncio.gather(*tasks)
    return dict(zip(agents.keys(), results))


async def run_judge(client: AsyncAnthropic, model: str, brief: str, dossiers: dict[str, str]) -> str:
    dossier_text = "\n\n---\n\n".join(
        f"### {name}\n\n{text}" for name, text in dossiers.items()
    )
    judge_input = (
        f"{brief}\n\n"
        "The following are the five independent council dossiers on this hypothesis. "
        "They have not seen each other's output.\n\n"
        f"<council_dossiers>\n{dossier_text}\n</council_dossiers>"
    )

    print("\nJudge synthesizing final verdict...\n")
    response = await client.messages.create(
        model=model,
        max_tokens=MAX_TOKENS,
        system=JUDGE_PROMPT,
        messages=[{"role": "user", "content": judge_input}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


async def main_async() -> None:
    api_key, model = load_env()
    client = AsyncAnthropic(api_key=api_key)

    intake = run_intake_interview()
    brief = build_hypothesis_brief(intake)

    dossiers = await run_council(client, model, brief)

    print("\n" + "=" * 70)
    print("COUNCIL DOSSIERS")
    print("=" * 70)
    for name, text in dossiers.items():
        print(f"\n--- {name} ---\n\n{text}\n")

    verdict = await run_judge(client, model, brief, dossiers)

    print("\n" + "=" * 70)
    print("THE JUDGE'S RULING")
    print("=" * 70 + "\n")
    print(verdict)


def main() -> None:
    try:
        asyncio.run(main_async())
    except (EOFError, KeyboardInterrupt):
        print("\nExiting.")


if __name__ == "__main__":
    main()
