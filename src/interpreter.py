"""
Glyph Interpreter - Executes glyph-based code.

Parses and executes programs written in glyph notation.
Follows APL-style right-to-left evaluation with
monadic/dyadic function resolution.
"""

import re
from typing import Any, List, Tuple, Optional
from glyphs import GLYPHS, get_glyph, Glyph

# Token types
TOKEN_NUMBER = 'NUMBER'
TOKEN_ARRAY = 'ARRAY'
TOKEN_GLYPH = 'GLYPH'
TOKEN_NAME = 'NAME'
TOKEN_ASSIGN = 'ASSIGN'
TOKEN_LPAREN = 'LPAREN'
TOKEN_RPAREN = 'RPAREN'
TOKEN_STRING = 'STRING'
TOKEN_SEP = 'SEP'


class Token:
    def __init__(self, type_: str, value: Any, pos: int = 0):
        self.type = type_
        self.value = value
        self.pos = pos

    def __repr__(self):
        return f"Token({self.type}, {self.value!r})"


class Lexer:
    """Tokenizes glyph code."""

    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.glyph_chars = set(GLYPHS.keys())

    def peek(self) -> Optional[str]:
        if self.pos < len(self.text):
            return self.text[self.pos]
        return None

    def advance(self) -> str:
        char = self.text[self.pos]
        self.pos += 1
        return char

    def skip_whitespace(self):
        while self.pos < len(self.text) and self.text[self.pos] in ' \t':
            self.pos += 1

    def tokenize(self) -> List[Token]:
        tokens = []
        while self.pos < len(self.text):
            self.skip_whitespace()
            if self.pos >= len(self.text):
                break

            char = self.peek()
            start_pos = self.pos

            # Statement separator (newline or ⋄)
            if char in '\n⋄':
                self.advance()
                tokens.append(Token(TOKEN_SEP, char, start_pos))

            # Number (including negative)
            elif char.isdigit() or (char == '¯' or (char == '-' and self.pos + 1 < len(self.text) and self.text[self.pos + 1].isdigit())):
                tokens.append(self._read_number(start_pos))

            # String literal
            elif char in '"\'':
                tokens.append(self._read_string(start_pos))

            # Array literal [...]
            elif char == '[':
                tokens.append(self._read_array(start_pos))

            # Assignment
            elif char == '←':
                self.advance()
                tokens.append(Token(TOKEN_ASSIGN, '←', start_pos))

            # Parentheses
            elif char == '(':
                self.advance()
                tokens.append(Token(TOKEN_LPAREN, '(', start_pos))
            elif char == ')':
                self.advance()
                tokens.append(Token(TOKEN_RPAREN, ')', start_pos))

            # Glyph (check before name since some glyphs are unicode letters)
            elif char in self.glyph_chars:
                self.advance()
                tokens.append(Token(TOKEN_GLYPH, char, start_pos))

            # Name/identifier
            elif char.isalpha() or char == '_':
                tokens.append(self._read_name(start_pos))

            # Comment
            elif char == '#':
                while self.pos < len(self.text) and self.text[self.pos] != '\n':
                    self.pos += 1

            else:
                raise SyntaxError(f"Unexpected character: {char!r} at position {self.pos}")

        return tokens

    def _read_number(self, start_pos: int) -> Token:
        result = ''
        # Handle APL-style negative (¯) or standard minus
        if self.peek() == '¯':
            result = '-'
            self.advance()
        elif self.peek() == '-':
            result = '-'
            self.advance()

        while self.pos < len(self.text) and (self.text[self.pos].isdigit() or self.text[self.pos] == '.'):
            result += self.advance()

        value = float(result) if '.' in result else int(result)
        return Token(TOKEN_NUMBER, value, start_pos)

    def _read_string(self, start_pos: int) -> Token:
        quote = self.advance()
        result = ''
        while self.pos < len(self.text) and self.peek() != quote:
            result += self.advance()
        if self.pos < len(self.text):
            self.advance()  # closing quote
        return Token(TOKEN_STRING, result, start_pos)

    def _read_array(self, start_pos: int) -> Token:
        self.advance()  # [
        elements = []
        while self.pos < len(self.text) and self.peek() != ']':
            self.skip_whitespace()
            if self.peek() == ',':
                self.advance()
                continue
            if self.peek() == ']':
                break

            # Read element (number or nested)
            if self.peek() and (self.peek().isdigit() or self.peek() in '¯-'):
                tok = self._read_number(self.pos)
                elements.append(tok.value)
            elif self.peek() == '[':
                tok = self._read_array(self.pos)
                elements.append(tok.value)
            elif self.peek() in '"\'':
                tok = self._read_string(self.pos)
                elements.append(tok.value)
            else:
                self.advance()  # skip unknown

        if self.pos < len(self.text):
            self.advance()  # ]
        return Token(TOKEN_ARRAY, elements, start_pos)

    def _read_name(self, start_pos: int) -> Token:
        result = ''
        while self.pos < len(self.text) and (self.text[self.pos].isalnum() or self.text[self.pos] == '_'):
            result += self.advance()
        return Token(TOKEN_NAME, result, start_pos)


class Interpreter:
    """Executes glyph code."""

    def __init__(self):
        self.variables = {}
        self.debug = False

    def execute(self, code: str) -> Any:
        """Execute glyph code and return result."""
        lexer = Lexer(code)
        tokens = lexer.tokenize()

        if self.debug:
            print(f"Tokens: {tokens}")

        # Split by statement separators
        statements = self._split_statements(tokens)
        result = None

        for stmt in statements:
            if stmt:
                result = self._eval_statement(stmt)

        return result

    def _split_statements(self, tokens: List[Token]) -> List[List[Token]]:
        """Split tokens into statements."""
        statements = []
        current = []
        for tok in tokens:
            if tok.type == TOKEN_SEP:
                if current:
                    statements.append(current)
                    current = []
            else:
                current.append(tok)
        if current:
            statements.append(current)
        return statements

    def _eval_statement(self, tokens: List[Token]) -> Any:
        """Evaluate a single statement."""
        # Check for assignment
        assign_idx = None
        for i, tok in enumerate(tokens):
            if tok.type == TOKEN_ASSIGN:
                assign_idx = i
                break

        if assign_idx is not None:
            # Assignment: name ← expression
            if assign_idx == 0 or tokens[assign_idx - 1].type != TOKEN_NAME:
                raise SyntaxError("Invalid assignment")
            name = tokens[assign_idx - 1].value
            expr_tokens = tokens[assign_idx + 1:]
            value = self._eval_expr(expr_tokens)
            self.variables[name] = value
            return value

        return self._eval_expr(tokens)

    def _eval_expr(self, tokens: List[Token]) -> Any:
        """
        Evaluate expression using right-to-left evaluation.

        APL-style: functions have long right scope.
        Example: 2 + 3 * 4 evaluates as 2 + (3 * 4) = 14
        """
        if not tokens:
            return None

        # Handle parentheses
        tokens = self._resolve_parens(tokens)

        # Right-to-left evaluation
        values = []  # Stack of values
        pos = len(tokens) - 1

        while pos >= 0:
            tok = tokens[pos]

            if tok.type in (TOKEN_NUMBER, TOKEN_ARRAY, TOKEN_STRING):
                values.append(tok.value)
                pos -= 1

            elif tok.type == TOKEN_NAME:
                if tok.value in self.variables:
                    values.append(self.variables[tok.value])
                else:
                    raise NameError(f"Undefined variable: {tok.value}")
                pos -= 1

            elif tok.type == TOKEN_GLYPH:
                glyph = get_glyph(tok.value)

                if not values:
                    raise SyntaxError(f"Glyph {tok.value} requires at least one argument")

                # Check if there's a left argument
                has_left = pos > 0 and tokens[pos - 1].type in (TOKEN_NUMBER, TOKEN_ARRAY, TOKEN_NAME, TOKEN_STRING, TOKEN_RPAREN)

                if has_left and glyph.dyadic:
                    # Dyadic: left glyph right
                    right = values.pop()
                    pos -= 1
                    # Get left value
                    left_tok = tokens[pos]
                    if left_tok.type in (TOKEN_NUMBER, TOKEN_ARRAY, TOKEN_STRING):
                        left = left_tok.value
                    elif left_tok.type == TOKEN_NAME:
                        left = self.variables.get(left_tok.value)
                        if left is None:
                            raise NameError(f"Undefined: {left_tok.value}")
                    else:
                        left = values.pop() if values else None
                    pos -= 1
                    result = glyph(left, right)
                    values.append(result)
                elif glyph.monadic:
                    # Monadic: glyph right
                    right = values.pop()
                    result = glyph(right)
                    values.append(result)
                    pos -= 1
                else:
                    raise SyntaxError(f"Cannot apply glyph {tok.value} with available arguments")

            else:
                pos -= 1

        return values[0] if values else None

    def _resolve_parens(self, tokens: List[Token]) -> List[Token]:
        """Resolve parenthesized sub-expressions."""
        result = []
        i = 0
        while i < len(tokens):
            if tokens[i].type == TOKEN_LPAREN:
                # Find matching close paren
                depth = 1
                start = i + 1
                j = start
                while j < len(tokens) and depth > 0:
                    if tokens[j].type == TOKEN_LPAREN:
                        depth += 1
                    elif tokens[j].type == TOKEN_RPAREN:
                        depth -= 1
                    j += 1
                # Evaluate sub-expression
                sub_tokens = tokens[start:j-1]
                sub_value = self._eval_expr(sub_tokens)
                result.append(Token(TOKEN_NUMBER if isinstance(sub_value, (int, float)) else TOKEN_ARRAY, sub_value, tokens[i].pos))
                i = j
            elif tokens[i].type == TOKEN_RPAREN:
                i += 1  # skip stray rparen
            else:
                result.append(tokens[i])
                i += 1
        return result


def run(code: str, debug: bool = False) -> Any:
    """Convenience function to run glyph code."""
    interp = Interpreter()
    interp.debug = debug
    return interp.execute(code)


if __name__ == "__main__":
    # Test examples
    tests = [
        ("⍳ 5", [0, 1, 2, 3, 4]),
        ("Σ [1, 2, 3, 4, 5]", 15),
        ("⌽ [1, 2, 3]", [3, 2, 1]),
        ("3 ↑ [1, 2, 3, 4, 5]", [1, 2, 3]),
        ("2 ↓ [1, 2, 3, 4, 5]", [3, 4, 5]),
        ("μ [1, 2, 3, 4, 5]", 3.0),
        ("2 + 3", 5),
        ("2 * 3 + 1", 8),  # right-to-left: 2 * (3 + 1) = 8
        ("∪ [1, 2, 2, 3, 3, 3]", [1, 2, 3]),
        ("5 ∈ [1, 2, 3, 4, 5]", 1),
        ("x ← 10\nx * 2", 20),
    ]

    print("Running interpreter tests:\n")
    for code, expected in tests:
        result = run(code)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {status}: {code!r}")
        print(f"         Expected: {expected}, Got: {result}")
        if result != expected:
            print(f"         MISMATCH!")
        print()
