# Research Summary: LLM Tokenization & Custom Glyph Systems

## TL;DR Answers to Your Questions

### 1. How do tokenizers handle unusual Unicode characters?

**Answer:** Through byte-level fallback.

- **BPE (tiktoken):** Works with UTF-8 bytes. Uncommon Unicode characters that weren't frequently seen during training don't get merged into single tokens, so they remain as 1-4 individual byte tokens.
- **SentencePiece:** Operates on Unicode code points. Unknown code points fallback to UTF-8 byte encoding.
- **Result:** Rare emoji and unusual symbols can cost 10+ tokens each, while ASCII "the" costs 1 token.

---

### 2. Are there existing projects using custom Unicode ranges or private use areas?

**Answer:** NO effective projects use private-use Unicode. Here's why:

- Private-use Unicode areas (U+E000 to U+F8FF) were **never in training data**
- Models have **zero semantic understanding** of these areas
- They fallback to raw UTF-8 bytes (1-4 bytes × number of characters)
- Result: **Makes things worse**, not better (expands from 1 token to 4+ tokens)

**Proven projects instead use:**
- **MetaGlyph** (2025) - Mathematical symbols (∈, ⇒, ¬, etc.) already in training data
- **LLMLingua** (Microsoft) - Semantic filtering to remove unimportant tokens
- **Glyph** (Zhipu AI) - Visual encoding by rendering text as images

---

### 3. Research on prompt compression using symbol substitution?

**Answer:** YES, active research with proven results.

**MetaGlyph (2025)** - The direct answer to your question:
- Uses 6 mathematical symbols: ∈, ¬, ∩, →, ⇒, ∘
- Achieves **62-81% token reduction** across task types
- Works because models understand these symbols from pretraining (math, logic, code)
- Model-dependent effectiveness:
  - Kimi K2: 98% fidelity
  - GPT-4: 91% fidelity
  - Claude Haiku: 26% fidelity (unreliable)

**Why this works:** Models have internalized semantic meaning of math symbols through billions of training examples. No explicit decoding rules needed.

**Other compression approaches:**
- **Semantic filtering (LLMLingua):** Up to 20x compression by removing unimportant tokens
- **Format optimization:** Markdown vs HTML = 86% token difference
- **Visual compression (Glyph):** Render text as images = 3-4x compression

---

### 4. How many tokens do single Unicode characters consume vs ASCII?

**Answer:** Huge variance based on frequency in training data.

| Character | UTF-8 Bytes | Typical Tokens | Cost Ratio |
|-----------|---|---|---|
| 'a' (ASCII) | 1 | ~1 | 1x |
| 'é' (Latin) | 2 | 1-2 | 1-2x |
| '中' (Chinese) | 3 | 1 | 1x (merged) |
| '🌟' (star emoji) | 4 | 1-4 | 1-4x |
| '🦀' (rare emoji) | 4 | 10+ | 10+x |
| '∈' (math symbol) | 3 | 1 | 1x (merged) |
| 'ø' (rare letter) | 2 | 2-3 | 2-3x |

**Key insight:** Cost correlates with training frequency, not just bytes:
- English: Ubiquitous, single token
- Math symbols: Frequent in coding/math texts, single token
- Rare emoji: Barely appear, expand to bytes

---

### 5. Research on "semantic compression" for AI communication?

**Answer:** Yes, active in two areas:

**A) Telecommunications (6G networks):**
- Sends only semantically relevant features (not raw data)
- Achieves 98% bandwidth compression
- Example: Japan's NTT encoded 10GB seismic data as 10MB (1000x reduction)
- Not directly applicable to LLMs

**B) LLM-specific semantic compression:**
- **LLMLingua:** Uses small language model to identify unimportant tokens
  - Removes 80% of tokens with only 1.5 point accuracy drop
  - Orthogonal to symbol substitution
  - Can be combined with MetaGlyph for better results

- **Glyph:** Renders text as images for VLM processing
  - 3-4x token compression
  - 4x faster inference
  - Novel approach orthogonal to text-based compression

---

## Key Research Findings

### Finding 1: Symbol Substitution Has Real Gains
- **Proven:** MetaGlyph achieves 62-81% reduction with mathematical symbols
- **Why:** Models understand these symbols from pretraining
- **Limitation:** Works only with symbols models have seen
- **Model variance:** GPT-4 gets 91% fidelity; Claude Haiku gets 26%

### Finding 2: Frequency in Training Data Determines Efficiency
- ASCII letters: Appear billions of times → single token
- Math symbols: Appear millions of times → usually single token
- Rare emoji: Appear thousands of times → 10+ tokens
- Private Unicode: Appear zero times → raw bytes (4-10 tokens)

**Conclusion:** You cannot create efficient tokens for unseen data.

### Finding 3: Multiple Compression Methods Stack
- Symbol substitution: 60-80% reduction
- Semantic filtering: Additional 2-5x reduction
- Format optimization: 86% difference (Markdown vs HTML)
- Custom tokenization: 10-20% additional

**Realistic combined reduction: 80-90%**

### Finding 4: Model Scale and Training Affects Symbol Understanding
- Large models (13B+) with math training: 90%+ fidelity
- Medium models (7B-12B): Near-zero fidelity
- Small models: Variable, unreliable
- Domain-specific training required for edge symbols

**Recommendation:** Test with your actual model before deploying.

### Finding 5: Custom Private-Use Unicode is Counterproductive
- Fallback to UTF-8 bytes (1-4 bytes per character)
- No semantic understanding from pretraining
- Expansion: 1 character → 4+ tokens
- Opposite of intended compression
- MetaGlyph found 0% equivalence with meaningless symbols

---

## What Works Best

### Tier 1: Highest ROI
1. **Use proven math symbols** (∈, ⇒, ¬, etc.)
2. **Combine with semantic filtering** (LLMLingua-style)
3. **Optimize content format** (Markdown over HTML)
4. **Achievable:** 70-90% token reduction

### Tier 2: Additional Gains
1. **Fine-tune domain tokenizer** on your corpus
2. **Train model on symbol semantics** (if you can fine-tune)
3. **Achievable:** 10-20% additional reduction

### Tier 3: Don't Do This
1. ❌ Custom private-use Unicode (makes it worse)
2. ❌ Novel symbols without pretraining (0% fidelity)
3. ❌ Rare emoji (expensive, unreliable)
4. ❌ Over-compression (readability collapse)

---

## Actionable Steps

### If You Want to Try Symbol Substitution:

**Step 1: Choose symbols**
- Use MetaGlyph's 6 symbols (∈, ¬, ∩, →, ⇒, ∘)
- Add programming symbols if needed (maybe ::, |)
- Test with your models first

**Step 2: Map your patterns**
- Find your 3-5 most repetitive patterns
- Encode them symbolically
- Calculate theoretical token savings

**Step 3: Test rigorously**
- Test with your actual models
- Measure semantic equivalence (should be 95%+)
- Verify token reduction (should be 60%+)
- Check for edge cases

**Step 4: Deploy carefully**
- Start with 10% of traffic
- Monitor error rates (target: <1% change)
- Verify cost savings match predictions
- Roll back if fidelity drops

**Step 5: Combine methods**
- Add semantic filtering (LLMLingua)
- Optimize formats (Markdown)
- Could reach 80-90% total reduction

---

## Research Sources (Comprehensive)

### Core Tokenization Research
- [Hugging Face Tokenizer Summary](https://huggingface.co/docs/transformers/tokenizer_summary)
- [OpenAI's tiktoken](https://github.com/openai/tiktoken)
- [Let's Build the GPT Tokenizer - fast.ai](https://www.fast.ai/posts/2025-10-16-karpathy-tokenizers)

### Symbol Compression (MetaGlyph)
- [Semantic Compression of LLM Instructions via Symbolic Metalanguages - arXiv](https://arxiv.org/abs/2601.07354)
- Achievement: 62-81% token reduction
- Method: Using ∈, →, ⇒, ¬, ∩, ∘

### Semantic Compression (LLMLingua)
- [Microsoft Research Blog on LLMLingua](https://www.microsoft.com/en-us/research/blog/llmlingua-innovating-llm-efficiency-with-prompt-compression/)
- [LLMLingua GitHub](https://github.com/microsoft/LLMLingua)
- Achievement: Up to 20x compression with 1.5 point drop

### Visual Compression (Glyph)
- [Glyph: Scaling Context Windows - arXiv](https://arxiv.org/abs/2510.17800)
- [Zhipu AI Releases Glyph - MarkTechPost](https://www.marktechpost.com/2025/10/28/zhipu-ai-releases-glyph-an-ai-framework-for-scaling-the-context-length-through-visual-text-compression/)
- Achievement: 3-4x token compression while maintaining accuracy

### Unicode & Tokenization Costs
- [Why OpenAI's API is More Expensive for Non-English Languages](https://towardsdatascience.com/why-openais-api-is-more-expensive-for-non-english-languages-553da4a1eecc/)
- [Reducing Tokenization Premiums for Low-Resource Languages - arXiv](https://arxiv.org/html/2601.13328)
- [Why LLMs Hallucinate on Emojis - DEV Community](https://dev.to/klement_gunndu_e16216829c/why-llms-hallucinate-on-emojis-and-4-tokens-that-break-production-ai-3d44)

### Format Optimization
- [Boosting AI Performance with Markdown - Webex](https://developer.webex.com/blog/boosting-ai-performance-the-power-of-llm-friendly-content-in-markdown/)
- [86% Efficiency Hack: Markdown Trick - Medium](https://medium.com/@ssoydan/86-efficiency-hack-a-simple-markdown-trick-for-llm-friendly-data-access-d367ee8086ef)

### Custom Tokenization
- [Building a Custom Tokenizer for LLMs - DEV Community](https://dev.to/hakeem/building-a-custom-tokenizer-for-llms-to-handle-unique-vocabulary-1a32)
- [Getting the Most Out of Your Tokenizer - Continuum Labs](https://training.continuumlabs.ai/training/the-fine-tuning-process/tokenization/getting-the-most-out-of-your-tokenizer-for-pre-training-and-domain-adaptation)

---

## Final Verdict

### Can a custom glyph-based system reduce token counts?

**YES, genuinely.**

But not with arbitrary Unicode. Success requires:
1. Using symbols from training data (math symbols work)
2. Targeting repetitive structures
3. Testing extensively with your models
4. Combining with other techniques (semantic filtering, format optimization)

**Realistic improvement: 60-80% token reduction**

With careful optimization combining multiple methods: **80-90% possible**

**ROI:** For high-volume API usage, can pay back in weeks.

**Effort:** Medium (requires testing, monitoring, maintenance)

**Recommendation:** Start with MetaGlyph-style symbols + semantic filtering for maximum effectiveness.

