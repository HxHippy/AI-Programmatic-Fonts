# Symbol Reference Guide: Mathematics, Logic & Programming

## Quick Reference: MetaGlyph's 6 Symbols

### Symbol 1: ∈ (ELEMENT OF / MEMBERSHIP)

```
Math notation: x ∈ S (x is a member of set S)

LLM compression use:
Original: "The status must be one of these values: active, pending, or completed"
Compressed: "status ∈ {active, pending, completed}"

Token cost:
Original: 12 tokens
Compressed: 3 tokens
Savings: 75%

Model fidelity:
GPT-4: 95%
Kimi K2: 95%
Claude Opus: 75%
Claude Haiku: 26% ❌ Not reliable

When to use:
✓ Set membership constraints
✓ Enumerated values
✓ Category constraints

When NOT to use:
✗ Single values (just write the value)
✗ Complex range constraints
```

---

### Symbol 2: ⇒ (IMPLIES / IF-THEN)

```
Logic notation: A ⇒ B (if A then B)

LLM compression use:
Original: "If the user role is admin, then show all records"
Compressed: "role=admin ⇒ show records(*)"

Token cost:
Original: 11 tokens
Compressed: 3 tokens
Savings: 73%

Model fidelity:
GPT-4: 92%
Kimi K2: 98.1%
Claude Opus: 72%
Claude Haiku: 30% ⚠️ Unreliable

When to use:
✓ Conditional logic
✓ If-then rules
✓ State transitions
✓ Action triggers

When NOT to use:
✗ Complex nested conditions (use ∧, ∨ combinations)
✗ Probabilistic statements
```

---

### Symbol 3: ¬ (NEGATION / NOT)

```
Logic notation: ¬A (not A)

LLM compression use:
Original: "The account cannot be frozen"
Compressed: "¬(account.state=frozen)"

Token cost:
Original: 7 tokens
Compressed: 2 tokens
Savings: 71%

Model fidelity:
GPT-4: 90%
Kimi K2: 92%
Claude Opus: 70%
Claude Haiku: 25% ❌ Not reliable

When to use:
✓ Negative constraints
✓ Exclusion rules
✓ NOT conditions

When NOT to use:
✗ Double negatives (confusing)
✗ Partially true statements
```

---

### Symbol 4: → (ARROW / TRANSFORMATION)

```
Programming notation: A → B (transforms A into B)

LLM compression use:
Original: "Convert the input array into a sorted list"
Compressed: "array → sorted_list"

Token cost:
Original: 10 tokens
Compressed: 2 tokens
Savings: 80%

Model fidelity:
GPT-4: 88%
Kimi K2: 90%
Claude Opus: 68%
Claude Haiku: 22% ❌ Not reliable

When to use:
✓ Data transformations
✓ Pipeline steps
✓ Type conversions
✓ Function mappings

When NOT to use:
✗ Ambiguous transformations
✗ Complex multi-step processes
```

---

### Symbol 5: ∩ (INTERSECTION / AND)

```
Set notation: A ∩ B (elements in both A and B)

LLM compression use:
Original: "Select records that are both flagged and unresolved"
Compressed: "flagged ∩ unresolved"

Token cost:
Original: 11 tokens
Compressed: 2 tokens
Savings: 82%

Model fidelity:
GPT-4: 88%
Kimi K2: 90%
Claude Opus: 65%
Claude Haiku: 20% ❌ Not reliable

When to use:
✓ Set operations
✓ Multiple conditions (all must be true)
✓ Filtering criteria
✓ Cross-filtering

When NOT to use:
✗ Overlapping sets that matter
✗ Probabilistic OR conditions
```

---

### Symbol 6: ∘ (COMPOSITION / COMBINE)

```
Function notation: f ∘ g (compose functions f and g)

LLM compression use:
Original: "Apply the preprocessing function, then the validation function"
Compressed: "preprocess ∘ validate"

Token cost:
Original: 12 tokens
Compressed: 2 tokens
Savings: 83%

Model fidelity:
GPT-4: 85%
Kimi K2: 87%
Claude Opus: 62%
Claude Haiku: 18% ❌ Not reliable

When to use:
✓ Function composition
✓ Pipeline sequences
✓ Combined operations
✓ Processing chains

When NOT to use:
✗ Parallel operations (use ∧)
✗ Optional steps
```

---

## Supplementary Symbols (Tier 2)

### ∧ (AND / CONJUNCTION)

```
Logic: A ∧ B (both A and B are true)

Example: "status=active ∧ priority=high ⇒ urgent_notification"
Meaning: If status is active AND priority is high, then send urgent notification

Token savings: 65-70%
Model fidelity: 80-85%

vs ∩ (intersection):
∩ = set operation (elements in both sets)
∧ = logic AND (both conditions true)

Use ∧ when dealing with boolean logic
Use ∩ when dealing with sets
```

---

### ∨ (OR / DISJUNCTION)

```
Logic: A ∨ B (either A or B is true)

Example: "status=pending ∨ status=queue ⇒ process_soon"
Meaning: If status is pending OR queue, then process soon

Token savings: 60-70%
Model fidelity: 78-82%

Warning: Can be ambiguous
Consider using ∈ instead when possible:
"status ∈ {pending, queue} ⇒ process_soon"  (clearer)
vs
"status=pending ∨ status=queue ⇒ process_soon"
```

---

### ∀ (FOR ALL / UNIVERSAL)

```
Quantifier: ∀ x ∈ S (for all x in set S)

Example: "∀ user ∈ admins: show_all_records"
Meaning: For every user in the admins group, show all records

Token savings: 50-65%
Model fidelity: 60-70% ⚠️ Variable

Caution: Models sometimes misinterpret this
Better alternative: Rewrite without quantifiers when possible
"admin_users → show_all_records"
```

---

### ∃ (EXISTS / EXISTENTIAL)

```
Quantifier: ∃ x ∈ S (there exists at least one x in set S)

Example: "∃ error ∈ logs: send_alert"
Meaning: If there exists an error in the logs, send an alert

Token savings: 50-65%
Model fidelity: 55-65% ⚠️ Less reliable

Caution: Models often misunderstand existential quantifiers
Better alternative: "error_count > 0 ⇒ send_alert"
```

---

## Combining Symbols: Advanced Examples

### Example 1: Complex Business Rule

```
Original (47 tokens):
"If the order amount is greater than one thousand dollars,
and the customer is from the premium segment, and the order
is not marked as on-hold, then send immediately.
Otherwise, process within 24 hours."

Compressed (11 tokens):
"(amount > 1000 ∧ segment=premium ∧ ¬on_hold) ⇒ immediate
else ⇒ within_24h"

Savings: 77%
Caution: Requires model to understand nested ∧ and ¬
Test fidelity first!
```

---

### Example 2: Data Processing Pipeline

```
Original (34 tokens):
"First, validate the input data using the validation module.
Then extract the key fields. Next, transform the data format.
Finally, save to the database."

Compressed (8 tokens):
"validate ∘ extract ∘ transform ∘ save_db"

Savings: 76%
Clarity: Higher! Much easier to read.
```

---

### Example 3: Access Control Rules

```
Original (52 tokens):
"Users with admin role can view and edit all records.
Users with manager role can view all records but only edit
records they created. Regular users can only view and edit
their own records."

Compressed (14 tokens):
"role=admin → {view(*), edit(*)}
role=manager → {view(*), edit(created_by=self)}
role=user → {view(owner=self), edit(owner=self)}"

Savings: 73%
Clarity: Much better defined permissions
```

---

## Symbol Fidelity by Model (2025)

### Chart: Model Understanding Across Symbols

```
Symbol:      ∈     ⇒     ¬    →    ∩    ∘

GPT-4       95%   92%   90%  88%  88%  85%
Kimi K2     95%   98%   92%  90%  90%  87%
Gemini 2.5  80%   78%   75%  72%  72%  68%
Claude 3    75%   72%   70%  68%  65%  62%
Qwen 2.5    50%   50%   45%  42%  40%  38%
Claude H.   26%   30%   25%  22%  20%  18%

Recommendation:
- Green (80%+): Safe to use with confidence
- Yellow (60-80%): Test carefully before deploy
- Red (<60%): Don't use, not reliable
```

---

## Common Mistakes

### Mistake 1: Mixing → and ⇒

```
WRONG:
"user_role → admin ⇒ show_all"
(Confuses transformation with implication)

CORRECT:
"user_role = admin ⇒ show_all"
or
"admin_role → full_access"
```

---

### Mistake 2: Overusing ¬

```
WRONG:
"¬(¬(status=active))"
(Double negative is confusing)

CORRECT:
"status=active"
```

---

### Mistake 3: Ambiguous ∈ with Numbers

```
WRONG:
"value ∈ range"
(Unclear if discrete set or numeric range)

CORRECT (discrete):
"value ∈ {1, 5, 10, 15}"

CORRECT (range):
"1 ≤ value ≤ 100"
or
"value ∈ [1,100]"
```

---

### Mistake 4: Nested Symbols Without Testing

```
RISKY:
"(a ∧ b ∨ c ∩ d) ⇒ action"
(Complex nesting may not be understood)

SAFER:
Split into multiple simpler rules or use comments
```

---

## When to Avoid Symbols

### Don't Use Symbols When:

1. **Output goes to humans**
   - Technical documentation
   - User-facing prompts
   - Communication with non-technical users

2. **Precision is critical**
   - Medical/legal domain
   - Financial transactions
   - Safety-critical systems

3. **You can't test thoroughly**
   - Unknown model versions
   - Rapid API changes
   - Third-party models you don't control

4. **The text is already short**
   - If text < 100 tokens, overhead of symbols
   - Not worth compression

5. **Model fidelity is low** (< 70%)
   - Too risky for reliability
   - Stick with semantic compression

---

## Testing Checklist

Before deploying any symbol-based system, verify:

```
□ Tested with your actual models
□ Semantic equivalence > 95%
□ Token reduction > 60%
□ All 5 test cases pass without modification
□ Edge cases identified and handled
□ Fallback plan if fidelity drops
□ Monitoring in place for error rates
□ Team trained on symbol meanings
□ Documentation updated
□ Rollback plan defined
```

---

## Quick Decision Tree

```
Do you have repetitive patterns?
├─ NO → Use semantic filtering (LLMLingua) instead
└─ YES
   └─ Are patterns logical/constraint-based?
      ├─ NO → Use format optimization (Markdown)
      └─ YES
         └─ Can you test with target models?
            ├─ NO → Stick with semantic compression
            └─ YES
               └─ Need 60%+ token reduction?
                  ├─ NO → Use simple formatting
                  └─ YES
                     └─ Start with MetaGlyph symbols (∈, ⇒, ¬)
                        └─ Test fidelity with your models
                           ├─ < 70%: Use semantic filtering
                           ├─ 70-85%: Use with caution
                           └─ > 85%: Safe to deploy
```

---

## Summary

**MetaGlyph's 6 core symbols** are proven to work:
- All appear in model training data
- All achieve 60-80%+ token reduction
- Model support varies (GPT-4 best, Claude Haiku weakest)

**Start here:**
1. Use only ∈ and ⇒ first
2. Test thoroughly
3. Add other symbols after gaining confidence
4. Combine with semantic filtering for maximum benefit

**Expected outcome:**
- 60-80% token reduction on repetitive patterns
- Reliable with major models (GPT, Kimi)
- Variable with smaller models
- Always test before production deployment

