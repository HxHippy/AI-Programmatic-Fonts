#!/usr/bin/env python3
"""
Glyph REPL - Interactive glyph programming shell.

Type glyph code and see results immediately.
Use :help for commands.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from interpreter import Interpreter
from tokenizer import TokenCounter
from glyphs import list_glyphs, glyph_count

BANNER = """
╔══════════════════════════════════════════════════════════════╗
║           GLYPH PROGRAMMING LANGUAGE REPL                   ║
║                                                              ║
║  Type glyph code to execute. Commands start with :          ║
║  :help for help, :glyphs for glyph list, :quit to exit     ║
╚══════════════════════════════════════════════════════════════╝
"""

HELP = """
Commands:
  :help          Show this help
  :glyphs        List all available glyphs
  :glyphs <sym>  Show info for specific glyph
  :tokens <code> Count tokens in code
  :vars          Show defined variables
  :clear         Clear all variables
  :quit          Exit the REPL

Examples:
  ⍳ 5                    Generate [0,1,2,3,4]
  Σ [1, 2, 3, 4, 5]      Sum = 15
  μ [1, 2, 3, 4, 5]      Mean = 3.0
  ⌽ [1, 2, 3]            Reverse = [3,2,1]
  3 ↑ [1,2,3,4,5]        Take first 3 = [1,2,3]
  x ← 10                 Assign x = 10
  x * 2                  Use x = 20
"""


class GlyphREPL:
    def __init__(self):
        self.interpreter = Interpreter()
        self.counter = TokenCounter()
        self.running = True

    def run(self):
        print(BANNER)
        print(f"Loaded {glyph_count()} glyphs\n")

        while self.running:
            try:
                line = input("glyph> ").strip()
                if not line:
                    continue
                self.process(line)
            except EOFError:
                print()
                break
            except KeyboardInterrupt:
                print("\nUse :quit to exit")

    def process(self, line: str):
        if line.startswith(':'):
            self.command(line[1:])
        else:
            self.execute(line)

    def command(self, cmd: str):
        parts = cmd.split(maxsplit=1)
        name = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ''

        if name in ('quit', 'exit', 'q'):
            self.running = False
            print("Goodbye!")

        elif name == 'help':
            print(HELP)

        elif name == 'glyphs':
            if arg:
                # Show specific glyph
                for g in list_glyphs():
                    if g['symbol'] == arg or g['name'].startswith(arg):
                        print(f"  {g['symbol']}  {g['name']}")
                        print(f"     Monadic: {'yes' if g['monadic'] else 'no'}")
                        print(f"     Dyadic:  {'yes' if g['dyadic'] else 'no'}")
                        print(f"     {g['description']}")
                        return
                print(f"Glyph not found: {arg}")
            else:
                # List all
                print(f"\n{'Symbol':<6} {'Name':<15} {'M':<3} {'D':<3} Description")
                print("-" * 70)
                for g in list_glyphs():
                    mon = "y" if g['monadic'] else "-"
                    dya = "y" if g['dyadic'] else "-"
                    desc = g['description'][:40] if g['description'] else ''
                    print(f"{g['symbol']:<6} {g['name']:<15} {mon:<3} {dya:<3} {desc}")
                print()

        elif name == 'tokens':
            if arg:
                result = self.counter.count(arg)
                print(f"  Tokens: {result['tokens']}")
                print(f"  Chars:  {result['chars']}")
                print(f"  Bytes:  {result['bytes']}")

        elif name == 'vars':
            if self.interpreter.variables:
                for k, v in self.interpreter.variables.items():
                    print(f"  {k} = {v}")
            else:
                print("  (no variables defined)")

        elif name == 'clear':
            self.interpreter.variables.clear()
            print("Variables cleared")

        else:
            print(f"Unknown command: {name}")
            print("Type :help for help")

    def execute(self, code: str):
        try:
            result = self.interpreter.execute(code)
            tokens = self.counter.count(code)
            print(f"  => {result}")
            print(f"     [{tokens['tokens']} tokens, {tokens['chars']} chars]")
        except Exception as e:
            print(f"  Error: {e}")


def main():
    repl = GlyphREPL()
    repl.run()


if __name__ == "__main__":
    main()
