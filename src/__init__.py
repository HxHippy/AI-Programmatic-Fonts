"""
Programmatic Glyph-Based Programming System

A proof-of-concept demonstrating how single Unicode glyphs
can encode complex programming operations, dramatically
reducing token usage for LLM communication.
"""

from .glyphs import GLYPHS, get_glyph, list_glyphs, glyph_count
from .interpreter import run, Interpreter
from .tokenizer import TokenCounter

__version__ = "0.1.0"
__all__ = ['run', 'Interpreter', 'GLYPHS', 'get_glyph', 'list_glyphs', 'glyph_count', 'TokenCounter']
