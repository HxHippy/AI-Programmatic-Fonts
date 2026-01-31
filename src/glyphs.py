"""
Glyph Registry - The "Font File" equivalent.

Maps single Unicode characters to complex functions.
Each glyph encodes a complete operation that would otherwise
require multiple lines of traditional code.

Design principle: Use symbols LLMs already understand from training
(mathematical notation, logical operators, APL-inspired glyphs).
"""

from typing import Any, Callable, List, Union
from functools import reduce
import operator
import math

# Type alias for our data - arrays/scalars
Array = Union[List[Any], int, float, str]


def _ensure_list(x: Any) -> List:
    """Coerce scalar to list for uniform array operations."""
    return x if isinstance(x, list) else [x]


def _scalar_or_list(result: List) -> Any:
    """Return scalar if single element, else list."""
    return result[0] if len(result) == 1 else result


# =============================================================================
# GLYPH DEFINITIONS
# Each glyph maps to a function with monadic (1 arg) and/or dyadic (2 arg) forms
# =============================================================================

class Glyph:
    """A single glyph with optional monadic and dyadic implementations."""

    def __init__(self, symbol: str, name: str,
                 monadic: Callable = None,
                 dyadic: Callable = None,
                 description: str = ""):
        self.symbol = symbol
        self.name = name
        self.monadic = monadic  # f(x) - one argument
        self.dyadic = dyadic    # f(x, y) - two arguments
        self.description = description

    def __call__(self, *args):
        if len(args) == 1 and self.monadic:
            return self.monadic(args[0])
        elif len(args) == 2 and self.dyadic:
            return self.dyadic(args[0], args[1])
        else:
            forms = []
            if self.monadic: forms.append("monadic")
            if self.dyadic: forms.append("dyadic")
            raise ValueError(f"Glyph {self.symbol} ({self.name}) supports: {forms}, got {len(args)} args")

    def __repr__(self):
        return f"Glyph({self.symbol}, {self.name})"


# =============================================================================
# PRIMITIVE OPERATIONS - Mathematical & Array
# =============================================================================

# Arithmetic
GLYPHS = {}

def register(symbol: str, name: str, monadic=None, dyadic=None, desc=""):
    """Register a glyph in the global registry."""
    GLYPHS[symbol] = Glyph(symbol, name, monadic, dyadic, desc)
    return GLYPHS[symbol]


# --- Basic Arithmetic ---

register('+', 'plus',
    monadic=lambda x: _scalar_or_list([abs(v) for v in _ensure_list(x)]),  # monadic + = absolute value
    dyadic=lambda x, y: _scalar_or_list([a + b for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Monadic: absolute value | Dyadic: addition"
)

register('-', 'minus',
    monadic=lambda x: _scalar_or_list([-v for v in _ensure_list(x)]),  # monadic - = negate
    dyadic=lambda x, y: _scalar_or_list([a - b for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Monadic: negate | Dyadic: subtraction"
)

register('*', 'times',
    monadic=lambda x: _scalar_or_list([1 if v > 0 else -1 if v < 0 else 0 for v in _ensure_list(x)]),  # signum
    dyadic=lambda x, y: _scalar_or_list([a * b for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Monadic: signum | Dyadic: multiplication"
)

register('/', 'divide',
    monadic=lambda x: _scalar_or_list([1/v for v in _ensure_list(x)]),  # reciprocal
    dyadic=lambda x, y: _scalar_or_list([a / b for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Monadic: reciprocal | Dyadic: division"
)

register('%', 'modulo',
    dyadic=lambda x, y: _scalar_or_list([a % b for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Dyadic: modulo"
)

register('^', 'power',
    monadic=lambda x: _scalar_or_list([math.exp(v) for v in _ensure_list(x)]),  # e^x
    dyadic=lambda x, y: _scalar_or_list([a ** b for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Monadic: e^x | Dyadic: power"
)

# --- Comparison ---

register('=', 'equals',
    dyadic=lambda x, y: _scalar_or_list([int(a == b) for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Dyadic: equality (returns 0/1)"
)

register('<', 'less',
    dyadic=lambda x, y: _scalar_or_list([int(a < b) for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Dyadic: less than"
)

register('>', 'greater',
    dyadic=lambda x, y: _scalar_or_list([int(a > b) for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Dyadic: greater than"
)

# --- Array Operations (APL-inspired) ---

register('⍳', 'iota',
    monadic=lambda x: list(range(int(x))),  # generate 0..n-1
    dyadic=lambda x, y: _ensure_list(x).index(y) if y in _ensure_list(x) else -1,  # index of
    desc="Monadic: range 0..n-1 | Dyadic: index of element"
)

register('⍴', 'rho/shape',
    monadic=lambda x: len(_ensure_list(x)),  # shape/length
    dyadic=lambda x, y: (_ensure_list(y) * (int(x) // len(_ensure_list(y)) + 1))[:int(x)],  # reshape
    desc="Monadic: length | Dyadic: reshape to length"
)

register('⌽', 'reverse',
    monadic=lambda x: _ensure_list(x)[::-1],  # reverse
    dyadic=lambda x, y: _ensure_list(y)[int(x):] + _ensure_list(y)[:int(x)],  # rotate left
    desc="Monadic: reverse | Dyadic: rotate left by n"
)

register('⊂', 'enclose',
    monadic=lambda x: [x],  # enclose in list
    desc="Monadic: enclose (wrap in list)"
)

register('⊃', 'disclose',
    monadic=lambda x: x[0] if isinstance(x, list) and len(x) > 0 else x,  # first/disclose
    desc="Monadic: first element / disclose"
)

register('↑', 'take',
    dyadic=lambda x, y: _ensure_list(y)[:int(x)],
    desc="Dyadic: take first n elements"
)

register('↓', 'drop',
    dyadic=lambda x, y: _ensure_list(y)[int(x):],
    desc="Dyadic: drop first n elements"
)

register(',', 'concat',
    dyadic=lambda x, y: _ensure_list(x) + _ensure_list(y),
    desc="Dyadic: concatenate"
)

# --- Reduction Operations ---

register('Σ', 'sum',
    monadic=lambda x: sum(_ensure_list(x)),
    desc="Monadic: sum of array"
)

register('Π', 'product',
    monadic=lambda x: reduce(operator.mul, _ensure_list(x), 1),
    desc="Monadic: product of array"
)

register('⌈', 'ceiling/max',
    monadic=lambda x: _scalar_or_list([math.ceil(v) for v in _ensure_list(x)]),
    dyadic=lambda x, y: max(_ensure_list(x) + _ensure_list(y)),
    desc="Monadic: ceiling | Dyadic: maximum"
)

register('⌊', 'floor/min',
    monadic=lambda x: _scalar_or_list([math.floor(v) for v in _ensure_list(x)]),
    dyadic=lambda x, y: min(_ensure_list(x) + _ensure_list(y)),
    desc="Monadic: floor | Dyadic: minimum"
)

# --- Logical Operations ---

register('∧', 'and',
    dyadic=lambda x, y: _scalar_or_list([int(a and b) for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Dyadic: logical AND"
)

register('∨', 'or',
    dyadic=lambda x, y: _scalar_or_list([int(a or b) for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Dyadic: logical OR"
)

register('¬', 'not',
    monadic=lambda x: _scalar_or_list([int(not v) for v in _ensure_list(x)]),
    desc="Monadic: logical NOT"
)

# --- Mathematical Functions ---

register('√', 'sqrt',
    monadic=lambda x: _scalar_or_list([math.sqrt(v) for v in _ensure_list(x)]),
    desc="Monadic: square root"
)

register('∣', 'abs/divisible',
    monadic=lambda x: _scalar_or_list([abs(v) for v in _ensure_list(x)]),
    dyadic=lambda x, y: _scalar_or_list([int(a % b == 0) for a, b in zip(_ensure_list(x), _ensure_list(y))]),
    desc="Monadic: absolute value | Dyadic: divisibility check"
)

# --- Set Operations ---

register('∈', 'member',
    dyadic=lambda x, y: int(x in _ensure_list(y)),
    desc="Dyadic: membership test (x in y)"
)

register('∪', 'union',
    monadic=lambda x: list(dict.fromkeys(_ensure_list(x))),  # unique
    dyadic=lambda x, y: list(dict.fromkeys(_ensure_list(x) + _ensure_list(y))),
    desc="Monadic: unique | Dyadic: union"
)

register('∩', 'intersection',
    dyadic=lambda x, y: [v for v in _ensure_list(x) if v in _ensure_list(y)],
    desc="Dyadic: intersection"
)

# --- Higher-Order / Functional ---

register('¨', 'each',
    # This is special - it's an operator that modifies functions
    # Will be handled specially in the interpreter
    desc="Modifier: apply function to each element"
)

register('/', 'reduce',
    # Another operator - reduces with a function
    desc="Modifier: reduce array with function"
)

register('⍀', 'scan',
    # Scan operator - like reduce but keeps intermediates
    desc="Modifier: scan (reduce keeping intermediates)"
)

# --- Control Flow (MetaGlyph-inspired) ---

register('⇒', 'implies/then',
    dyadic=lambda x, y: y if x else None,
    desc="Dyadic: conditional - if x then y"
)

register('→', 'pipe',
    # Pipeline operator - chains operations
    desc="Modifier: pipe/chain operations"
)

register('λ', 'lambda',
    # Lambda marker for inline functions
    desc="Marker: inline function definition"
)

# --- Special ---

register('⍬', 'empty',
    monadic=lambda x: [],
    desc="Monadic: empty array"
)

register('⋄', 'statement_sep',
    desc="Statement separator"
)


# =============================================================================
# COMPOSITE OPERATIONS - Common patterns as single glyphs
# =============================================================================

register('⊕', 'sum_sq',
    monadic=lambda x: sum(v**2 for v in _ensure_list(x)),
    desc="Monadic: sum of squares"
)

register('μ', 'mean',
    monadic=lambda x: sum(_ensure_list(x)) / len(_ensure_list(x)),
    desc="Monadic: arithmetic mean"
)

register('σ', 'stddev',
    monadic=lambda x: (sum((v - sum(_ensure_list(x))/len(_ensure_list(x)))**2 for v in _ensure_list(x)) / len(_ensure_list(x))) ** 0.5,
    desc="Monadic: standard deviation"
)

register('∆', 'diff',
    monadic=lambda x: [b - a for a, b in zip(_ensure_list(x)[:-1], _ensure_list(x)[1:])],
    desc="Monadic: successive differences"
)

register('⊗', 'outer_product',
    dyadic=lambda x, y: [[a * b for b in _ensure_list(y)] for a in _ensure_list(x)],
    desc="Dyadic: outer product"
)

register('⊙', 'dot_product',
    dyadic=lambda x, y: sum(a * b for a, b in zip(_ensure_list(x), _ensure_list(y))),
    desc="Dyadic: dot product"
)

# --- String Operations ---

register('⊔', 'split',
    dyadic=lambda x, y: str(y).split(str(x)),
    desc="Dyadic: split string y by delimiter x"
)

register('⊓', 'join',
    dyadic=lambda x, y: str(x).join(str(v) for v in _ensure_list(y)),
    desc="Dyadic: join array y with delimiter x"
)


# =============================================================================
# REGISTRY ACCESS
# =============================================================================

def get_glyph(symbol: str) -> Glyph:
    """Get a glyph by its symbol."""
    if symbol not in GLYPHS:
        raise KeyError(f"Unknown glyph: {symbol}")
    return GLYPHS[symbol]


def list_glyphs() -> List[dict]:
    """List all registered glyphs with their info."""
    return [
        {
            'symbol': g.symbol,
            'name': g.name,
            'monadic': g.monadic is not None,
            'dyadic': g.dyadic is not None,
            'description': g.description
        }
        for g in GLYPHS.values()
    ]


def glyph_count() -> int:
    """Return total number of registered glyphs."""
    return len(GLYPHS)


if __name__ == "__main__":
    # Demo
    print(f"Registered {glyph_count()} glyphs\n")
    print("Sample operations:")
    print(f"  ⍳ 5      = {get_glyph('⍳')(5)}")  # [0,1,2,3,4]
    print(f"  Σ [1,2,3] = {get_glyph('Σ')([1,2,3])}")  # 6
    print(f"  ⌽ [1,2,3] = {get_glyph('⌽')([1,2,3])}")  # [3,2,1]
    print(f"  3 ↑ [1,2,3,4,5] = {get_glyph('↑')(3, [1,2,3,4,5])}")  # [1,2,3]
    print(f"  μ [1,2,3,4,5] = {get_glyph('μ')([1,2,3,4,5])}")  # 3.0
