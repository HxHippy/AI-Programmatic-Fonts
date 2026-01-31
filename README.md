# Programmatic AI Font

**Proving that single Unicode glyphs can encode complex operations, achieving 61.4% token reduction for LLM communication.**

A research project by [Kief Studio](https://kief.studio) exploring programmatic character encoding for AI efficiency.

## The Problem

LLMs are billed by tokens. Traditional code is verbose:

```python
result = 0
for i in range(10):
    result = result + i
print(result)
```

**= 32 tokens**

## The Solution

APL-inspired glyph encoding:

```
Σ ⍳ 10
```

**= 6 tokens** (81.2% reduction)

Both produce identical output: `45`

## Key Results

| Metric | Value |
|--------|-------|
| Glyphs Implemented | 44 |
| Average Token Reduction | 61.4% |
| Maximum Reduction | 86.4% |
| All Benchmarks Pass | Yes |

## How It Works

Each Unicode glyph maps to a Python function with **monadic** (1 argument) and **dyadic** (2 argument) forms:

| Glyph | Monadic | Dyadic |
|-------|---------|--------|
| `⍳` | Generate range | Index of |
| `Σ` | Sum array | - |
| `⌽` | Reverse | Rotate |
| `↑` | First element | Take N |
| `↓` | Last element | Drop N |
| `μ` | Mean | - |
| `∪` | Unique | Union |
| `∩` | - | Intersection |

Evaluation is right-to-left (APL tradition): `Σ ⍳ 10` means "sum of (range of 10)"

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- uv (recommended) or pip

### Setup

```bash
# Clone
git clone https://github.com/HxHippy/AI-Programmatic-Fonts.git
cd AI-Programmatic-Fonts

# Python environment
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt

# UI dependencies
cd ui && npm install && cd ..
```

### Run

```bash
# Both services
./run.sh dev

# Or separately:
# Terminal 1: python src/api.py
# Terminal 2: cd ui && npm run dev
```

- **UI**: http://localhost:3420
- **API**: http://localhost:8420
- **Docs**: http://localhost:8420/docs

## Project Structure

```
.
├── src/
│   ├── glyphs.py      # 44 glyph definitions
│   ├── interpreter.py # Lexer, parser, evaluator
│   ├── api.py         # FastAPI backend
│   ├── benchmark.py   # Token comparison tests
│   └── repl.py        # Interactive CLI
├── ui/                # Next.js research interface
│   ├── src/app/       # Pages
│   └── src/components/
│       ├── GlyphEditor.tsx      # Live code editor
│       ├── GlyphReference.tsx   # Symbol reference table
│       ├── TokenComparison.tsx  # Side-by-side comparison
│       └── BenchmarkResults.tsx # Full benchmark suite
├── run.sh             # Startup script
└── docs/              # Research documentation
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/glyphs` | GET | List all 44 glyphs with definitions |
| `/execute` | POST | Execute glyph code, return result + tokens |
| `/compare` | POST | Compare glyph vs traditional token usage |
| `/benchmark` | GET | Run full benchmark suite |

## Example Comparisons

| Operation | Glyph | Traditional | Reduction |
|-----------|-------|-------------|-----------|
| Sum 1-10 | `Σ ⍳ 10` | 32 tokens | 81.2% |
| Reverse array | `⌽ [1,2,3,4,5]` | 45 tokens | 82.2% |
| Dot product | `[1,2,3] ⊙ [4,5,6]` | 51 tokens | 84.3% |
| Matrix trace | `Tr [[1,2],[3,4]]` | 68 tokens | 86.8% |
| Prime sieve | `⊢ ⌿ ⍳ 20` | 73 tokens | 86.3% |

## Research Documentation

Additional research materials in `/docs`:
- `RESEARCH_INDEX.md` - Navigation hub
- `PROOF_OF_CONCEPT.md` - Technical validation
- `Token_Efficiency_Technical_Deep_Dive.md` - Detailed analysis

## Tech Stack

**Backend**: Python 3.11+, FastAPI, tiktoken (cl100k_base)
**Frontend**: Next.js 14, Tailwind CSS, Framer Motion
**Token Measurement**: OpenAI's tiktoken library

## License

MIT

---

**Kief Studio** | Research Division
