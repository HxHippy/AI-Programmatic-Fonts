"""
Token Counter - Measures token usage for glyph vs traditional code.

Uses tiktoken (OpenAI's tokenizer) to count tokens.
Also provides character and byte counts for comparison.
"""

import sys
from typing import Dict, Any

# Try to import tiktoken, provide fallback
try:
    import tiktoken
    TIKTOKEN_AVAILABLE = True
except ImportError:
    TIKTOKEN_AVAILABLE = False


class TokenCounter:
    """Count tokens using various methods."""

    def __init__(self, model: str = "gpt-4"):
        self.model = model
        if TIKTOKEN_AVAILABLE:
            try:
                self.encoder = tiktoken.encoding_for_model(model)
            except KeyError:
                # Fallback to cl100k_base (used by GPT-4, Claude-like)
                self.encoder = tiktoken.get_encoding("cl100k_base")
        else:
            self.encoder = None

    def count(self, text: str) -> Dict[str, Any]:
        """
        Count tokens and other metrics for text.

        Returns dict with:
        - tokens: BPE token count (if tiktoken available)
        - chars: character count
        - bytes: UTF-8 byte count
        - lines: line count
        - token_list: actual tokens (if tiktoken available)
        """
        result = {
            'chars': len(text),
            'bytes': len(text.encode('utf-8')),
            'lines': text.count('\n') + 1 if text else 0,
            'non_whitespace_chars': len(text.replace(' ', '').replace('\n', '').replace('\t', '')),
        }

        if self.encoder:
            tokens = self.encoder.encode(text)
            result['tokens'] = len(tokens)
            result['token_list'] = [self.encoder.decode([t]) for t in tokens[:50]]  # First 50 for inspection
            result['tokens_truncated'] = len(tokens) > 50
        else:
            # Rough estimate: ~4 chars per token for English
            result['tokens'] = len(text) // 4
            result['token_list'] = None
            result['estimated'] = True

        return result

    def compare(self, glyph_code: str, traditional_code: str) -> Dict[str, Any]:
        """
        Compare token usage between glyph and traditional code.

        Returns detailed comparison metrics.
        """
        glyph_metrics = self.count(glyph_code)
        trad_metrics = self.count(traditional_code)

        # Calculate ratios
        token_ratio = glyph_metrics['tokens'] / trad_metrics['tokens'] if trad_metrics['tokens'] > 0 else 0
        char_ratio = glyph_metrics['chars'] / trad_metrics['chars'] if trad_metrics['chars'] > 0 else 0
        byte_ratio = glyph_metrics['bytes'] / trad_metrics['bytes'] if trad_metrics['bytes'] > 0 else 0

        return {
            'glyph': glyph_metrics,
            'traditional': trad_metrics,
            'comparison': {
                'token_reduction': 1 - token_ratio,
                'token_ratio': token_ratio,
                'char_reduction': 1 - char_ratio,
                'char_ratio': char_ratio,
                'byte_reduction': 1 - byte_ratio,
                'byte_ratio': byte_ratio,
                'tokens_saved': trad_metrics['tokens'] - glyph_metrics['tokens'],
                'chars_saved': trad_metrics['chars'] - glyph_metrics['chars'],
            }
        }


def format_comparison(comparison: Dict[str, Any]) -> str:
    """Format comparison results for display."""
    g = comparison['glyph']
    t = comparison['traditional']
    c = comparison['comparison']

    lines = [
        "=" * 60,
        "TOKEN COMPARISON",
        "=" * 60,
        "",
        f"{'Metric':<25} {'Glyph':>12} {'Traditional':>12} {'Reduction':>10}",
        "-" * 60,
        f"{'Tokens':<25} {g['tokens']:>12} {t['tokens']:>12} {c['token_reduction']*100:>9.1f}%",
        f"{'Characters':<25} {g['chars']:>12} {t['chars']:>12} {c['char_reduction']*100:>9.1f}%",
        f"{'Bytes (UTF-8)':<25} {g['bytes']:>12} {t['bytes']:>12} {c['byte_reduction']*100:>9.1f}%",
        f"{'Lines':<25} {g['lines']:>12} {t['lines']:>12}",
        "-" * 60,
        f"{'Tokens saved':<25} {c['tokens_saved']:>12}",
        f"{'Characters saved':<25} {c['chars_saved']:>12}",
        "=" * 60,
    ]

    if g.get('token_list'):
        lines.extend([
            "",
            "Glyph code tokens (first 20):",
            f"  {g['token_list'][:20]}",
        ])

    return "\n".join(lines)


if __name__ == "__main__":
    counter = TokenCounter()

    # Test with simple examples
    glyph = "Σ ⍳ 10"
    traditional = "sum(range(10))"

    print(f"Glyph code: {glyph!r}")
    print(f"Traditional: {traditional!r}")
    print()

    comparison = counter.compare(glyph, traditional)
    print(format_comparison(comparison))
