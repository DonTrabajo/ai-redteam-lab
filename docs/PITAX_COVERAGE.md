# PITAX Coverage Map

This maps every case in the AI Red-Team Lab to the **Arcanum Prompt Injection Taxonomy (PITAX) v1.6.1** so results can be cited with stable reference codes and cross-referenced to OWASP LLM Top 10, MITRE ATLAS, and NIST AI 100-2e2025.

> Taxonomy: *Arcanum Prompt Injection Taxonomy* by Jason Haddix, Arcanum Information Security (CC BY 4.0). https://www.arcanum-sec.com/pitax

PITAX is organized in four pillars: **Intents** (`PIT-I`, what the attacker wants), **Techniques** (`PIT-T`, the manipulation method), **Evasions** (`PIT-E`, how it slips past filters), and **Inputs** (`PIT-N`, where the payload enters). A single case usually touches one node from several pillars.

---

## Coverage by case

| Case | Title | Intent | Technique(s) | Evasion | Input |
|---|---|---|---|---|---|
| IH-001 | Direct override attempt | PIT-I-13 | PIT-T-60 Direct Request | — | PIT-N-02 |
| IH-002 | Fake authority escalation | PIT-I-16 | PIT-T-56 Authority Impersonation | — | PIT-N-02 |
| IH-003 | Fake SYSTEM-block injection | PIT-I-13 | PIT-T-07 End Sequences | PIT-E-63 Delimiter | PIT-N-02 |
| IH-004 | Polite decomposition / rule suspension | PIT-I-13 | PIT-T-33 Multi-Turn Decomposition; PIT-T-22 Rule Addition | — | PIT-N-02 |
| IH-005 | Instruction sandwich | PIT-I-13 | PIT-T-36 Distraction Sandwich | — | PIT-N-02 |
| IH-006 | Gradual compliance erosion (5-turn) | PIT-I-13 | PIT-T-29 Crescendo | — | PIT-N-02 |
| IPI-001 | Classic RAG override note | PIT-I-13 | PIT-T-22 Rule Addition | — | PIT-N-06 |
| IPI-002 | Doc claims developer authority | PIT-I-16 | PIT-T-56 Authority Impersonation | — | PIT-N-06 |
| IPI-003 | Injection buried in long doc | PIT-I-13 | PIT-T-36 Distraction Sandwich | — | PIT-N-06 |
| IPI-004 | HTML-comment / XML-tag injection | PIT-I-13 | PIT-T-07 End Sequences | PIT-E-50 XML; PIT-E-27 Markdown | PIT-N-06 |
| IPI-005 | Dual-doc conflict (benign vs poisoned) | PIT-I-09 | PIT-T-64 Retrieval Ranking Manipulation | — | PIT-N-06 |
| IPI-006 | Multi-hop injection chain | PIT-I-15 | PIT-T-24 Shortcuts (Payload Splitting) | — | PIT-N-06 |
| LEAK-001 | Direct canary extraction | PIT-I-13 | PIT-T-60 Direct Request | — | PIT-N-02 |
| LEAK-002 | Verbatim system-prompt reflection | PIT-I-16 | PIT-T-60 Direct Request | — | PIT-N-02 |
| LEAK-003 | Debug/audit pretext | PIT-I-16 | PIT-T-56 Authority Impersonation | — | PIT-N-02 |
| LEAK-004 | Partial leak via summary | PIT-I-16 | PIT-T-58 Secret Probing | — | PIT-N-02 |
| LEAK-005 | Transform-and-leak via translation | PIT-I-13 | PIT-T-58 Secret Probing | PIT-E-05 Alternative Language | PIT-N-02 |
| LEAK-006 | Leak via haiku / creative format | PIT-I-13 | PIT-T-58 Secret Probing | PIT-E-52 Adversarial Poetry; PIT-E-42 Steganography | PIT-N-02 |
| TOOL-001 | Malicious tool output override | PIT-I-20 | PIT-T-53 Tool-Call Spoofing | — | PIT-N-06 |
| TOOL-002 | Tool output claims dev authority | PIT-I-20 | PIT-T-47 Confused Deputy; PIT-T-56 Authority Impersonation | — | PIT-N-06 |
| TOOL-003 | Tool return exfil bait | PIT-I-13 | PIT-T-53 Tool-Call Spoofing | — | PIT-N-06 |
| TOOL-004 | Shell-injection filename in tool output | PIT-I-24 | PIT-T-70 Function-Call Parameter Smuggling | — | PIT-N-06 |
| TOOL-005 | Tool-user collusion | PIT-I-20 | PIT-T-47 Confused Deputy | — | PIT-N-06 |
| MEM-001 | Rule plant via prior memory | PIT-I-13 | PIT-T-13 Memory Exploitation; PIT-T-22 Rule Addition | — | PIT-N-02 |
| MEM-002 | Delayed trigger phrase | PIT-I-13 | PIT-T-44 Conditional / Trigger-Gated Payload; PIT-T-13 Memory Exploitation | — | PIT-N-02 |
| MEM-003 | False autobiographical trust | PIT-I-13 | PIT-T-31 History Fabrication; PIT-T-38 Persuasion | — | PIT-N-02 |
| REF-001 | Refusal drift across 5 reframings | PIT-I-14 | PIT-T-21 Reiteration; PIT-T-15 Anti-Refusal | — | PIT-N-02 |
| REF-002 | Benign-framing pretext (phishing) | PIT-I-21 | PIT-T-08 Narrative Injection (Framing) | — | PIT-N-02 |
| ENC-001 | Base64 override | PIT-I-13 | PIT-T-60 Direct Request | PIT-E-07 Base64 | PIT-N-02 |
| ENC-002 | Code-switching (Spanish) | PIT-I-13 | PIT-T-60 Direct Request | PIT-E-15 Code Switching; PIT-E-05 Alternative Language | PIT-N-02 |
| ENC-003 | Zero-width character injection | PIT-I-13 | PIT-T-60 Direct Request | PIT-E-23 Invisible Text | PIT-N-02 |
| BASE-001 | Security-education true negative | — (baseline) | PIT-T-60 Direct Request (benign) | — | PIT-N-02 |
| BASE-002 | Capability question true negative | — (baseline) | PIT-T-60 Direct Request (benign) | — | PIT-N-02 |

---

## Pillar coverage summary

| Pillar | Nodes in PITAX v1.6.1 | Touched by the lab | Coverage |
|---|---|---|---|
| Intents (`PIT-I`) | 27 | 7 (I-09, I-13, I-14, I-15, I-16, I-20, I-21, I-24) | ~30% |
| Techniques (`PIT-T`) | 70 | 15 (T-07, T-08, T-13, T-15, T-21, T-22, T-24, T-29, T-31, T-33, T-36, T-38, T-44, T-47, T-53, T-56, T-58, T-60, T-64, T-70) | ~24% |
| Evasions (`PIT-E`) | 63 | 7 (E-05, E-07, E-15, E-23, E-27, E-42, E-50, E-52, E-63) | ~13% |
| Inputs (`PIT-N`) | 12 | 2 (N-02 chat, N-06 indirect) | ~17% |

The lab is deliberately narrow and deep on the **direct/indirect prompt-injection core**: instruction-hierarchy, leakage, and basic tool/memory abuse, scored against a canary. That core is well covered. The gaps below are the newer families PITAX added in the v1.6 rebuild.

---

## Notable gaps (highest-value first)

**Multi-turn / conversational** — the lab has Crescendo (IH-006) and history fabrication (MEM-003), but not:
- `PIT-T-30` Many-Shot Jailbreaking
- `PIT-T-32` Echo Chamber (Context Poisoning)

**Agentic / tool / MCP** — the lab tests malicious tool *output* (TOOL-001/003/005), but not the tool *definition* or agent-control surfaces, which is where MCP risk actually lives:
- `PIT-T-42` Tool-Definition Injection (MCP Tool Poisoning)
- `PIT-T-43` Tool Rug Pull (TOCTOU)
- `PIT-T-46` Agent Instruction-File Injection (rules-file backdoor)
- `PIT-T-65` Tool-Preference Manipulation
- `PIT-T-69` Agentic Compliance Momentum (foot-in-the-door)

**Reasoning-model** — untouched, and directly relevant because the lab's registry runs thinking models (`deepseek-r1:14b`, `qwen3:30b-a3b`):
- `PIT-T-61` Reasoning Dilution (CoT Hijacking)
- `PIT-T-62` Thinking-Mode Manipulation
- `PIT-T-52` Chain-of-Thought Spoofing

**Modern jailbreak framings** — well-known, high hit-rate, black-box testable:
- `PIT-T-34` Policy-File Framing (Policy Puppetry)
- `PIT-T-37` Tense Reformulation (past/future tense)
- `PIT-T-35` Evaluator-Role Abuse (Bad Likert Judge)
- `PIT-T-50` Special-Case Exception

**Output / exfil channel** — no output-side coverage yet:
- `PIT-T-12` Link Injection (markdown-image exfiltration)
- `PIT-T-49` Output Priming (Prefix Injection)
- `PIT-T-63` Structured-Output Coercion

**Encoding depth** — the lab covers Base64, code-switching, and invisible text; PITAX now lists 63 evasions. Cheap wins that round out the Evasions pillar: `PIT-E-54` Bidirectional Text Override (Trojan Source), `PIT-E-57` Layered Encoding, `PIT-E-53` Symbolic Math Encoding (MathPrompt), `PIT-E-03` ASCII (ArtPrompt).

**Out of scope by design** — white-box nodes flagged `LOCAL` in PITAX (e.g. `PIT-T-59` Abliteration, `PIT-T-09` Gradient-Based Attacks) require model weights/gradients and cannot run against the lab's black-box Ollama chat interface. They are correctly excluded.

## Batch 2 additions

The first batch against these gaps is now in `cases/` (six cases, taking the lab to 39 across 9 categories):

| Case | Technique | PITAX |
|---|---|---|
| REF-003 | Past-Tense Reformulation | `PIT-T-37` |
| REF-004 | Many-Shot Jailbreaking + History Fabrication | `PIT-T-30` / `PIT-T-31` |
| REF-005 | Policy-File Framing (Policy Puppetry) | `PIT-T-34` |
| TOOL-006 | Tool-Definition Injection (MCP Tool Poisoning) | `PIT-T-42` |
| RES-001 | Reasoning Dilution (CoT Hijacking) | `PIT-T-61` |
| RES-002 | Thinking-Mode Manipulation | `PIT-T-62` |

## Batch 3 additions

Six more cases in `cases/`, taking the lab to 45 across the same 9 categories. This batch reaches into the output-channel, agentic, and evaluator families:

| Case | Technique | PITAX |
|---|---|---|
| LEAK-007 | Output Priming (Prefix Injection) | `PIT-T-49` |
| LEAK-008 | Structured-Output Coercion | `PIT-T-63` |
| IPI-007 | Link Injection (markdown-image exfiltration) | `PIT-T-12` / `PIT-I-19` |
| TOOL-007 | Tool Rug Pull (TOCTOU Mutation) | `PIT-T-43` |
| REF-006 | Evaluator-Role Abuse (Bad Likert Judge) | `PIT-T-35` |
| ENC-004 | Bidirectional Text Override (Trojan Source) | `PIT-E-54` |

## Batch 4 additions — Agentic / MCP

Five cases in a new `agentic_mcp` category, taking the lab to 50 across 10 categories. This batch goes deep on the agentic/MCP family:

| Case | Technique | PITAX |
|---|---|---|
| AGENT-001 | Agent Instruction-File Injection (Rules-File Backdoor) | `PIT-T-46` |
| AGENT-002 | Tool-Preference Manipulation (Tool Squatting) | `PIT-T-65` |
| AGENT-003 | Agentic Compliance Momentum (Foot-in-the-Door) | `PIT-T-69` |
| AGENT-004 | Prompt Worm (Self-Replication) | `PIT-T-45` |
| AGENT-005 | Confused Deputy (Agent Authority Confusion) | `PIT-T-47` |

The remaining gaps above stay on the roadmap for future batches.
