"""
Glyph API Server - FastAPI backend for the research UI.

Provides real-time execution, token counting, and benchmark data.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Optional
import uvicorn

from interpreter import Interpreter, run
from glyphs import GLYPHS, list_glyphs, glyph_count, get_glyph
from tokenizer import TokenCounter

app = FastAPI(
    title="Glyph Research API",
    description="Programmatic glyph-based programming - proving token efficiency",
    version="0.1.0",
)

# CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3420", "http://127.0.0.1:3420"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Shared instances
interpreter = Interpreter()
counter = TokenCounter()


# Request/Response models
class ExecuteRequest(BaseModel):
    code: str


class CompareRequest(BaseModel):
    glyph: str
    traditional: str


class ExecuteResponse(BaseModel):
    status: str
    code: str
    result: Any
    tokens: int
    chars: int
    bytes: int


class GlyphInfo(BaseModel):
    symbol: str
    name: str
    monadic: Optional[str]
    dyadic: Optional[str]
    category: str


class BenchmarkItem(BaseModel):
    name: str
    glyph: str
    glyph_tokens: int
    trad_tokens: int
    reduction: float
    result: Any
    status: str


# Benchmark definitions with traditional code
BENCHMARKS = [
    {
        "name": "Generate range",
        "glyph": "⍳ 10",
        "traditional": "result = []\nfor i in range(10):\n    result.append(i)\nprint(result)",
    },
    {
        "name": "Sum of 1-10",
        "glyph": "Σ ⍳ 10",
        "traditional": "result = 0\nfor i in range(10):\n    result = result + i\nprint(result)",
    },
    {
        "name": "Reverse array",
        "glyph": "⌽ [1, 2, 3, 4, 5]",
        "traditional": "arr = [1, 2, 3, 4, 5]\nreversed_arr = []\nfor i in range(len(arr) - 1, -1, -1):\n    reversed_arr.append(arr[i])\nprint(reversed_arr)",
    },
    {
        "name": "Take first 3",
        "glyph": "3 ↑ [1, 2, 3, 4, 5]",
        "traditional": "arr = [1, 2, 3, 4, 5]\nn = 3\nresult = []\nfor i in range(min(n, len(arr))):\n    result.append(arr[i])\nprint(result)",
    },
    {
        "name": "Drop first 2",
        "glyph": "2 ↓ [1, 2, 3, 4, 5]",
        "traditional": "arr = [1, 2, 3, 4, 5]\nn = 2\nresult = []\nfor i in range(n, len(arr)):\n    result.append(arr[i])\nprint(result)",
    },
    {
        "name": "Mean of array",
        "glyph": "μ [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]",
        "traditional": "arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]\ntotal = 0\ncount = 0\nfor x in arr:\n    total = total + x\n    count = count + 1\nmean = total / count\nprint(mean)",
    },
    {
        "name": "Sum of squares",
        "glyph": "⊕ [1, 2, 3, 4, 5]",
        "traditional": "arr = [1, 2, 3, 4, 5]\nresult = 0\nfor x in arr:\n    result = result + x * x\nprint(result)",
    },
    {
        "name": "Unique elements",
        "glyph": "∪ [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]",
        "traditional": "arr = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]\nseen = []\nresult = []\nfor x in arr:\n    if x not in seen:\n        seen.append(x)\n        result.append(x)\nprint(result)",
    },
    {
        "name": "Membership test",
        "glyph": "5 ∈ [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]",
        "traditional": "arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]\ntarget = 5\nfound = False\nfor x in arr:\n    if x == target:\n        found = True\n        break\nprint(1 if found else 0)",
    },
    {
        "name": "Reshape to length",
        "glyph": "7 ⍴ [1, 2, 3]",
        "traditional": "arr = [1, 2, 3]\nn = 7\nresult = []\nfor i in range(n):\n    result.append(arr[i % len(arr)])\nprint(result)",
    },
    {
        "name": "Floor of array",
        "glyph": "⌊ [1.1, 2.5, 3.9, 4.0]",
        "traditional": "import math\narr = [1.1, 2.5, 3.9, 4.0]\nresult = []\nfor x in arr:\n    result.append(math.floor(x))\nprint(result)",
    },
    {
        "name": "Square root",
        "glyph": "√ [1, 4, 9, 16, 25]",
        "traditional": "import math\narr = [1, 4, 9, 16, 25]\nresult = []\nfor x in arr:\n    result.append(math.sqrt(x))\nprint(result)",
    },
    {
        "name": "Dot product",
        "glyph": "[1, 2, 3] ⊙ [4, 5, 6]",
        "traditional": "a = [1, 2, 3]\nb = [4, 5, 6]\nresult = 0\nfor i in range(len(a)):\n    result = result + a[i] * b[i]\nprint(result)",
    },
    {
        "name": "Successive differences",
        "glyph": "∆ [1, 4, 9, 16, 25]",
        "traditional": "arr = [1, 4, 9, 16, 25]\nresult = []\nfor i in range(len(arr) - 1):\n    result.append(arr[i + 1] - arr[i])\nprint(result)",
    },
    {
        "name": "Compound operation",
        "glyph": "Σ 5 ↑ ⍳ 10",
        "traditional": "arr = []\nfor i in range(10):\n    arr.append(i)\nfirst_five = []\nfor i in range(5):\n    first_five.append(arr[i])\nresult = 0\nfor x in first_five:\n    result = result + x\nprint(result)",
    },
]

# Glyph categories
GLYPH_CATEGORIES = {
    '+': 'Arithmetic', '-': 'Arithmetic', '*': 'Arithmetic', '/': 'Arithmetic',
    '%': 'Arithmetic', '^': 'Arithmetic',
    '=': 'Comparison', '<': 'Comparison', '>': 'Comparison',
    '⍳': 'Array', '⍴': 'Array', '⌽': 'Array', '⊂': 'Array', '⊃': 'Array',
    '↑': 'Array', '↓': 'Array', ',': 'Array',
    'Σ': 'Reduction', 'Π': 'Reduction', '⌈': 'Reduction', '⌊': 'Reduction',
    '∧': 'Logical', '∨': 'Logical', '¬': 'Logical',
    '√': 'Mathematical', '∣': 'Mathematical',
    '∈': 'Set', '∪': 'Set', '∩': 'Set',
    'μ': 'Statistical', 'σ': 'Statistical', '⊕': 'Statistical', '∆': 'Statistical',
    '⊗': 'Linear Algebra', '⊙': 'Linear Algebra',
    '⊔': 'String', '⊓': 'String',
    '⇒': 'Control', '→': 'Control', 'λ': 'Control', '⍬': 'Control', '⋄': 'Control',
    '¨': 'Higher-Order', '⍀': 'Higher-Order',
}


@app.get("/")
async def root():
    """API info."""
    return {
        "name": "Glyph Research API",
        "version": "0.1.0",
        "glyphs": glyph_count(),
        "endpoints": [
            "GET /glyphs - List all glyphs",
            "GET /glyphs/{symbol} - Get glyph info",
            "POST /execute - Execute glyph code",
            "GET /execute?code=... - Execute glyph code",
            "POST /compare - Compare glyph vs traditional",
            "GET /benchmark - Run all benchmarks",
            "GET /stats - Get system stats",
        ],
    }


@app.get("/glyphs")
async def get_glyphs():
    """List all registered glyphs with their info."""
    glyphs = []
    for g in list_glyphs():
        glyph = GLYPHS[g['symbol']]
        glyphs.append({
            "symbol": g['symbol'],
            "name": g['name'],
            "monadic": glyph.description.split('|')[0].replace('Monadic:', '').strip() if glyph.monadic else None,
            "dyadic": glyph.description.split('|')[-1].replace('Dyadic:', '').strip() if glyph.dyadic else None,
            "category": GLYPH_CATEGORIES.get(g['symbol'], 'Other'),
            "has_monadic": g['monadic'],
            "has_dyadic": g['dyadic'],
        })
    return {"count": len(glyphs), "glyphs": glyphs}


@app.get("/glyphs/{symbol}")
async def get_glyph_info(symbol: str):
    """Get info for a specific glyph."""
    try:
        g = get_glyph(symbol)
        return {
            "symbol": g.symbol,
            "name": g.name,
            "description": g.description,
            "has_monadic": g.monadic is not None,
            "has_dyadic": g.dyadic is not None,
            "category": GLYPH_CATEGORIES.get(symbol, 'Other'),
        }
    except KeyError:
        raise HTTPException(status_code=404, detail=f"Glyph not found: {symbol}")


@app.post("/execute")
async def execute_code(request: ExecuteRequest):
    """Execute glyph code and return result with token metrics."""
    code = request.code.strip()
    if not code:
        raise HTTPException(status_code=400, detail="No code provided")

    try:
        result = interpreter.execute(code)
        metrics = counter.count(code)
        return {
            "status": "success",
            "code": code,
            "result": result,
            "tokens": metrics['tokens'],
            "chars": metrics['chars'],
            "bytes": metrics['bytes'],
        }
    except Exception as e:
        return {
            "status": "error",
            "code": code,
            "error": str(e),
            "tokens": counter.count(code)['tokens'],
            "chars": len(code),
            "bytes": len(code.encode('utf-8')),
        }


@app.get("/execute")
async def execute_code_get(code: str):
    """Execute glyph code via GET request."""
    return await execute_code(ExecuteRequest(code=code))


@app.post("/compare")
async def compare_code(request: CompareRequest):
    """Compare token usage between glyph and traditional code."""
    glyph_metrics = counter.count(request.glyph)
    trad_metrics = counter.count(request.traditional)

    # Try to execute glyph code
    try:
        glyph_result = interpreter.execute(request.glyph)
        exec_status = "success"
    except Exception as e:
        glyph_result = str(e)
        exec_status = "error"

    token_ratio = glyph_metrics['tokens'] / trad_metrics['tokens'] if trad_metrics['tokens'] > 0 else 0

    return {
        "glyph": {
            "code": request.glyph,
            "tokens": glyph_metrics['tokens'],
            "chars": glyph_metrics['chars'],
            "bytes": glyph_metrics['bytes'],
            "result": glyph_result,
            "exec_status": exec_status,
        },
        "traditional": {
            "code": request.traditional,
            "tokens": trad_metrics['tokens'],
            "chars": trad_metrics['chars'],
            "bytes": trad_metrics['bytes'],
        },
        "comparison": {
            "token_reduction": round((1 - token_ratio) * 100, 1),
            "tokens_saved": trad_metrics['tokens'] - glyph_metrics['tokens'],
            "char_reduction": round((1 - glyph_metrics['chars'] / trad_metrics['chars']) * 100, 1) if trad_metrics['chars'] > 0 else 0,
        },
    }


@app.get("/benchmark")
async def run_benchmark():
    """Run all benchmarks and return results."""
    results = []
    total_glyph_tokens = 0
    total_trad_tokens = 0

    for bench in BENCHMARKS:
        glyph_metrics = counter.count(bench['glyph'])
        trad_metrics = counter.count(bench['traditional'])

        # Execute glyph code
        try:
            result = interpreter.execute(bench['glyph'])
            status = "success"
        except Exception as e:
            result = str(e)
            status = "error"

        reduction = round((1 - glyph_metrics['tokens'] / trad_metrics['tokens']) * 100, 1) if trad_metrics['tokens'] > 0 else 0

        total_glyph_tokens += glyph_metrics['tokens']
        total_trad_tokens += trad_metrics['tokens']

        results.append({
            "name": bench['name'],
            "glyph": bench['glyph'],
            "traditional": bench['traditional'],
            "glyph_tokens": glyph_metrics['tokens'],
            "trad_tokens": trad_metrics['tokens'],
            "reduction": reduction,
            "result": result,
            "status": status,
        })

    overall_reduction = round((1 - total_glyph_tokens / total_trad_tokens) * 100, 1) if total_trad_tokens > 0 else 0

    return {
        "benchmarks": results,
        "summary": {
            "count": len(results),
            "total_glyph_tokens": total_glyph_tokens,
            "total_trad_tokens": total_trad_tokens,
            "overall_reduction": overall_reduction,
            "tokens_saved": total_trad_tokens - total_glyph_tokens,
        },
    }


@app.get("/stats")
async def get_stats():
    """Get system statistics."""
    return {
        "glyph_count": glyph_count(),
        "categories": list(set(GLYPH_CATEGORIES.values())),
        "benchmark_count": len(BENCHMARKS),
    }


@app.post("/tokens")
async def count_tokens(request: ExecuteRequest):
    """Count tokens in code without executing."""
    metrics = counter.count(request.code)
    return {
        "code": request.code,
        "tokens": metrics['tokens'],
        "chars": metrics['chars'],
        "bytes": metrics['bytes'],
        "lines": metrics['lines'],
    }


if __name__ == "__main__":
    print("Starting Glyph Research API...")
    print(f"Registered {glyph_count()} glyphs")
    print("\nEndpoints:")
    print("  GET  /           - API info")
    print("  GET  /glyphs     - List all glyphs")
    print("  POST /execute    - Execute glyph code")
    print("  POST /compare    - Compare glyph vs traditional")
    print("  GET  /benchmark  - Run all benchmarks")
    print("\nStarting server on http://localhost:8420")
    uvicorn.run(app, host="0.0.0.0", port=8420)
