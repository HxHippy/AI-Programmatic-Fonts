#!/usr/bin/env python3
"""
Benchmark - Comprehensive comparison of glyph vs traditional code.

Demonstrates token savings across various programming tasks.
Proves the concept that glyph-based encoding minimizes token usage.
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from interpreter import run
from tokenizer import TokenCounter, format_comparison
from glyphs import glyph_count, list_glyphs

# =============================================================================
# BENCHMARK CASES
# Each case has: name, glyph_code, traditional_code, expected_result
# =============================================================================

BENCHMARKS = [
    # --- Basic Operations ---
    {
        "name": "Sum of 1-10",
        "glyph": "Σ ⍳ 10",
        "traditional": """
result = 0
for i in range(10):
    result = result + i
print(result)
""".strip(),
        "python_oneliner": "sum(range(10))",
    },

    {
        "name": "Reverse array",
        "glyph": "⌽ [1, 2, 3, 4, 5]",
        "traditional": """
arr = [1, 2, 3, 4, 5]
reversed_arr = []
for i in range(len(arr) - 1, -1, -1):
    reversed_arr.append(arr[i])
print(reversed_arr)
""".strip(),
        "python_oneliner": "[1,2,3,4,5][::-1]",
    },

    {
        "name": "Take first 3 elements",
        "glyph": "3 ↑ [1, 2, 3, 4, 5]",
        "traditional": """
arr = [1, 2, 3, 4, 5]
n = 3
result = []
for i in range(min(n, len(arr))):
    result.append(arr[i])
print(result)
""".strip(),
        "python_oneliner": "[1,2,3,4,5][:3]",
    },

    {
        "name": "Drop first 2 elements",
        "glyph": "2 ↓ [1, 2, 3, 4, 5]",
        "traditional": """
arr = [1, 2, 3, 4, 5]
n = 2
result = []
for i in range(n, len(arr)):
    result.append(arr[i])
print(result)
""".strip(),
        "python_oneliner": "[1,2,3,4,5][2:]",
    },

    # --- Statistical Operations ---
    {
        "name": "Mean of array",
        "glyph": "μ [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]",
        "traditional": """
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
total = 0
count = 0
for x in arr:
    total = total + x
    count = count + 1
mean = total / count
print(mean)
""".strip(),
        "python_oneliner": "sum([1,2,3,4,5,6,7,8,9,10])/len([1,2,3,4,5,6,7,8,9,10])",
    },

    {
        "name": "Sum of squares",
        "glyph": "⊕ [1, 2, 3, 4, 5]",
        "traditional": """
arr = [1, 2, 3, 4, 5]
result = 0
for x in arr:
    result = result + x * x
print(result)
""".strip(),
        "python_oneliner": "sum(x**2 for x in [1,2,3,4,5])",
    },

    # --- Set Operations ---
    {
        "name": "Unique elements",
        "glyph": "∪ [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]",
        "traditional": """
arr = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
seen = []
result = []
for x in arr:
    if x not in seen:
        seen.append(x)
        result.append(x)
print(result)
""".strip(),
        "python_oneliner": "list(dict.fromkeys([1,2,2,3,3,3,4,4,4,4]))",
    },

    {
        "name": "Membership test",
        "glyph": "5 ∈ [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]",
        "traditional": """
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 5
found = False
for x in arr:
    if x == target:
        found = True
        break
print(1 if found else 0)
""".strip(),
        "python_oneliner": "int(5 in [1,2,3,4,5,6,7,8,9,10])",
    },

    # --- Array Generation ---
    {
        "name": "Generate range 0-9",
        "glyph": "⍳ 10",
        "traditional": """
result = []
for i in range(10):
    result.append(i)
print(result)
""".strip(),
        "python_oneliner": "list(range(10))",
    },

    {
        "name": "Reshape to length",
        "glyph": "7 ⍴ [1, 2, 3]",
        "traditional": """
arr = [1, 2, 3]
n = 7
result = []
for i in range(n):
    result.append(arr[i % len(arr)])
print(result)
""".strip(),
        "python_oneliner": "([1,2,3]*3)[:7]",
    },

    # --- Mathematical ---
    {
        "name": "Floor of array",
        "glyph": "⌊ [1.1, 2.5, 3.9, 4.0]",
        "traditional": """
import math
arr = [1.1, 2.5, 3.9, 4.0]
result = []
for x in arr:
    result.append(math.floor(x))
print(result)
""".strip(),
        "python_oneliner": "[int(x) for x in [1.1,2.5,3.9,4.0]]",
    },

    {
        "name": "Square root of array",
        "glyph": "√ [1, 4, 9, 16, 25]",
        "traditional": """
import math
arr = [1, 4, 9, 16, 25]
result = []
for x in arr:
    result.append(math.sqrt(x))
print(result)
""".strip(),
        "python_oneliner": "[x**0.5 for x in [1,4,9,16,25]]",
    },

    # --- Compound Operations ---
    {
        "name": "Sum of first 5 squares",
        "glyph": "Σ 5 ↑ ⊕ ⍳ 10",  # Actually need to think about this...
        "traditional": """
# Generate 0-9, square each, take first 5, sum
arr = []
for i in range(10):
    arr.append(i)
squared = []
for x in arr:
    squared.append(x * x)
first_five = []
for i in range(5):
    first_five.append(squared[i])
result = 0
for x in first_five:
    result = result + x
print(result)
""".strip(),
        "python_oneliner": "sum(x**2 for x in range(5))",
    },

    {
        "name": "Dot product",
        "glyph": "[1, 2, 3] ⊙ [4, 5, 6]",
        "traditional": """
a = [1, 2, 3]
b = [4, 5, 6]
result = 0
for i in range(len(a)):
    result = result + a[i] * b[i]
print(result)
""".strip(),
        "python_oneliner": "sum(a*b for a,b in zip([1,2,3],[4,5,6]))",
    },

    {
        "name": "Successive differences",
        "glyph": "∆ [1, 4, 9, 16, 25]",
        "traditional": """
arr = [1, 4, 9, 16, 25]
result = []
for i in range(len(arr) - 1):
    result.append(arr[i + 1] - arr[i])
print(result)
""".strip(),
        "python_oneliner": "[b-a for a,b in zip([1,4,9,16,25][:-1],[1,4,9,16,25][1:])]",
    },
]


def run_benchmarks(verbose: bool = True) -> dict:
    """Run all benchmarks and return summary."""
    counter = TokenCounter()
    results = []
    total_glyph_tokens = 0
    total_trad_tokens = 0
    total_oneliner_tokens = 0

    print("=" * 80)
    print("GLYPH-BASED PROGRAMMING: TOKEN EFFICIENCY BENCHMARK")
    print("=" * 80)
    print(f"\nRegistered glyphs: {glyph_count()}")
    print()

    for bench in BENCHMARKS:
        name = bench['name']
        glyph = bench['glyph']
        traditional = bench['traditional']
        oneliner = bench.get('python_oneliner', '')

        # Count tokens
        g_count = counter.count(glyph)
        t_count = counter.count(traditional)

        total_glyph_tokens += g_count['tokens']
        total_trad_tokens += t_count['tokens']

        # Try to execute glyph code
        try:
            glyph_result = run(glyph)
            exec_status = "OK"
        except Exception as e:
            glyph_result = f"Error: {e}"
            exec_status = "ERR"

        reduction = (1 - g_count['tokens'] / t_count['tokens']) * 100 if t_count['tokens'] > 0 else 0

        if verbose:
            print(f"--- {name} ---")
            print(f"  Glyph:       {glyph!r}")
            print(f"  Tokens:      {g_count['tokens']} glyph vs {t_count['tokens']} traditional")
            print(f"  Reduction:   {reduction:.1f}%")
            print(f"  Execution:   {exec_status} -> {glyph_result}")
            print()

        results.append({
            'name': name,
            'glyph_tokens': g_count['tokens'],
            'trad_tokens': t_count['tokens'],
            'reduction': reduction,
            'result': glyph_result,
            'status': exec_status,
        })

        if oneliner:
            o_count = counter.count(oneliner)
            total_oneliner_tokens += o_count['tokens']

    # Summary
    overall_reduction = (1 - total_glyph_tokens / total_trad_tokens) * 100 if total_trad_tokens > 0 else 0

    print("=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"  Total benchmarks:         {len(BENCHMARKS)}")
    print(f"  Total glyph tokens:       {total_glyph_tokens}")
    print(f"  Total traditional tokens: {total_trad_tokens}")
    if total_oneliner_tokens:
        print(f"  Total Python oneliner:    {total_oneliner_tokens}")
    print(f"  Overall token reduction:  {overall_reduction:.1f}%")
    print(f"  Tokens saved:             {total_trad_tokens - total_glyph_tokens}")
    print("=" * 80)

    return {
        'benchmarks': results,
        'summary': {
            'total_glyph_tokens': total_glyph_tokens,
            'total_traditional_tokens': total_trad_tokens,
            'overall_reduction': overall_reduction,
            'tokens_saved': total_trad_tokens - total_glyph_tokens,
        }
    }


def show_glyph_reference():
    """Print reference of all registered glyphs."""
    print("\n" + "=" * 80)
    print("GLYPH REFERENCE")
    print("=" * 80)
    print(f"{'Symbol':<6} {'Name':<15} {'Monadic':<8} {'Dyadic':<8} Description")
    print("-" * 80)

    for g in list_glyphs():
        mon = "yes" if g['monadic'] else "-"
        dya = "yes" if g['dyadic'] else "-"
        print(f"{g['symbol']:<6} {g['name']:<15} {mon:<8} {dya:<8} {g['description'][:40]}")

    print("=" * 80)


def compare_specific(glyph_code: str, traditional_code: str):
    """Compare two specific pieces of code."""
    counter = TokenCounter()
    comparison = counter.compare(glyph_code, traditional_code)
    print(format_comparison(comparison))

    # Also show the actual code
    print("\nGlyph code:")
    print(f"  {glyph_code}")
    print("\nTraditional code:")
    for line in traditional_code.split('\n'):
        print(f"  {line}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Glyph programming benchmark")
    parser.add_argument('--reference', '-r', action='store_true', help="Show glyph reference")
    parser.add_argument('--quiet', '-q', action='store_true', help="Minimal output")
    parser.add_argument('--compare', '-c', nargs=2, metavar=('GLYPH', 'TRAD'), help="Compare two code snippets")

    args = parser.parse_args()

    if args.reference:
        show_glyph_reference()
    elif args.compare:
        compare_specific(args.compare[0], args.compare[1])
    else:
        run_benchmarks(verbose=not args.quiet)
