# Font-Based Code Encoding: Quick Reference Cheatsheet

## 1. Five Encoding Methods at a Glance

### Method 1: GSUB Rules (Conditional Logic)
**What**: Text transformations based on context
**How**: Write feature rules, compile to font
**Difficulty**: ★★★ (Medium)
**Use Case**: Ligatures, alternate glyphs, contextual forms
**Execution**: Automatic at render-time

```python
from fontTools.feaLib.builder import Builder
feature_code = """
feature calt {
  sub a' @vowels by a.vowel;
} calt;
"""
builder = Builder(font, feature_code).build()
```

**Pros**: Standards-based, fast, automatic
**Cons**: Limited to glyph transforms, no general computation

---

### Method 2: Custom Binary Tables (Data Storage)
**What**: Embed JSON/binary config in font file
**How**: Add custom table, serialize data
**Difficulty**: ★★ (Easy)
**Use Case**: Configuration distribution, metadata
**Execution**: Application extracts on demand

```python
from fontTools.ttLib import newTable
table = newTable('DATA')
table.data = json.dumps(config).encode('utf-8')
font['DATA'] = table
```

**Pros**: Simple, works with any font, travels with file
**Cons**: Not tied to rendering, requires custom extraction

---

### Method 3: Variable Fonts (Parameterized Functions)
**What**: Interpolate values between font masters
**How**: Define axes, create masters, interpolate
**Difficulty**: ★★★★ (Hard)
**Use Case**: Lookup tables, function approximation
**Execution**: Query font metrics at axis values

```javascript
// Query interpolated value
element.style.fontVariationSettings = `'wght' 550`;
// Interpolates between masters at weight=550
```

**Pros**: Elegant, parameterized, performant
**Cons**: Design-time setup intensive, limited precision

---

### Method 4: FontCode Steganography (Hidden Data)
**What**: Encode data in imperceptible glyph changes
**How**: Perturb glyph metrics/outlines subtly
**Difficulty**: ★★★★★ (Very Hard)
**Use Case**: Document watermarking, covert channels
**Execution**: Detection/recovery algorithm

```python
# Encode bit 1 by making width odd
if bit == 1:
    width = width if width % 2 == 1 else width + 1
font['hmtx'][glyph] = (width, lsb)
```

**Pros**: Imperceptible, robust to printing
**Cons**: Complex, slow recovery, niche use

---

### Method 5: SVG Metadata (Structured Data)
**What**: Store JSON in SVG glyph metadata
**How**: Embed metadata XML in SVG documents
**Difficulty**: ★★★ (Medium)
**Use Case**: Semantic glyph information, rich metadata
**Execution**: Parse SVG metadata

```xml
<svg id="glyph_A">
  <metadata>{"function": "add", "arity": 2}</metadata>
  <path d="M..."/>
</svg>
```

**Pros**: Standards-compliant, semantic
**Cons**: Requires SVG font support, complex parsing

---

## 2. Feature Capabilities Matrix (Quick Lookup)

| Need | Method | Effort | Speed | Notes |
|------|--------|--------|-------|-------|
| If-then-else logic | GSUB | Easy | Fast | Limited to glyphs |
| Store config | Custom table | Easy | Fast | Manual extraction |
| Lookup table | Variable font | Hard | Fast | Design-time setup |
| Hide data | FontCode | Very hard | Slow | Imperceptible |
| Rich metadata | SVG | Medium | Medium | SVG-only fonts |
| Sequential rules | State machine | Hard | Medium | Complex debugging |
| Simple glyph variants | Ligatures | Easy | Fast | GSUB type 4 |

---

## 3. Quick Setup (30 seconds)

```bash
# Install fontTools
pip install fonttools

# Basic Python template
python3 << 'EOF'
from fontTools.ttLib import TTFont
import json

# Load font
font = TTFont('input.otf')

# DO SOMETHING HERE
# - Inspect tables: print(font.keys())
# - Modify GSUB: builder.build()
# - Add custom table: font['DATA'] = ...

# Save
font.save('output.otf')
EOF
```

---

## 4. Common Code Patterns

### Read GSUB Rules
```python
from fontTools.ttLib import TTFont
font = TTFont('font.otf')
gsub = font['GSUB'].table
for feature in gsub.FeatureList.FeatureRecord:
    print(f"{feature.FeatureTag}: {feature.Feature.LookupListIndex}")
```

### Compile Features
```python
from fontTools.feaLib.builder import Builder
feature_code = "feature liga { sub f f by ff; } liga;"
builder = Builder(font, feature_code)
builder.build()
```

### Store/Retrieve JSON
```python
# Store
config = {"key": "value"}
table = newTable('DATA')
table.data = json.dumps(config).encode('utf-8')
font['DATA'] = table

# Retrieve
config = json.loads(font['DATA'].data.decode('utf-8'))
```

### Inspect Variable Font Axes
```python
font = TTFont('variable.otf')
fvar = font['fvar']
for axis in fvar.axes:
    print(f"{axis.axisTag}: {axis.minValue:.1f} - {axis.maxValue:.1f}")
```

### Extract Font Metadata
```python
name_table = font['name']
for record in name_table.names:
    if record.nameID == 1:  # Family name
        print(record.toUnicode())
```

---

## 5. Decision Tree (Choose Your Method)

```
START
  │
  ├─ Need computation?
  │  ├─ YES → Is it a lookup/interpolation?
  │  │       ├─ YES → Variable Fonts
  │  │       └─ NO → Too complex, use programming language
  │  └─ NO → Next
  │
  ├─ Need to hide data?
  │  ├─ YES → Stealth critical?
  │  │       ├─ YES → FontCode
  │  │       └─ NO → Glyph metrics embedding
  │  └─ NO → Next
  │
  ├─ Need text transformations?
  │  ├─ YES → Context-aware?
  │  │       ├─ YES → GSUB contextual
  │  │       └─ NO → Simple substitution
  │  └─ NO → Next
  │
  └─ Just storing data/metadata?
     ├─ Associated with glyphs?
     │  ├─ YES → SVG metadata
     │  └─ NO → Custom binary table
     └─ Done!
```

---

## 6. Performance Cheat Sheet

| Operation | Time | Scale | Notes |
|-----------|------|-------|-------|
| Load font | 1-5ms | N/A | One-time |
| Apply GSUB rules | <1ms | Per text run | Depends on rule count |
| Interpolate variable font | 1-5ms | Per query | Parallel interpolation |
| FontCode recovery | 100-500ms | Per document | Includes error correction |
| SVG metadata parse | 10-50ms | Per glyph | Depends on metadata size |
| Custom table lookup | <1ms | Per access | O(1) with proper structure |

---

## 7. Common Pitfalls & Solutions

### Pitfall 1: Font Doesn't Render Rules
**Problem**: GSUB rules defined but not applied
**Solution**: Ensure font engine supports GSUB (most modern ones do)
```python
# Verify GSUB table exists
assert 'GSUB' in font, "GSUB table missing!"
```

### Pitfall 2: Rules Are Too Complex
**Problem**: Long contextual rules become unmaintainable
**Solution**: Break into smaller lookups
```python
# Instead of: massive chained contextual rule
# Use: multiple simple lookups in sequence
```

### Pitfall 3: Variable Font Interpolation Inaccurate
**Problem**: Interpolated values don't match expected function
**Solution**: Use more masters or piecewise interpolation
```python
# Add more intermediate masters
# between min/max axis values
```

### Pitfall 4: Custom Table Data Lost During Font Conversion
**Problem**: Converting .otf ↔ .ttf drops custom table
**Solution**: Use standard tables or verify tool support
```python
# Check: fontTools preserves custom tables
# TTX format: preserves everything
```

### Pitfall 5: FontCode Fails on Printed/Scanned Documents
**Problem**: Physical printing loses precision
**Solution**: Use error correction (Reed-Solomon)
```python
# FontCode already includes RS codes
# Higher error rate acceptable
```

---

## 8. Debugging Commands

```bash
# Dump font tables as XML
ttx -t GSUB input.otf

# Inspect specific table
ttx -t cmap input.otf

# List all tables
ttx input.otf --list-tables

# Rebuild from XML
ttx -o output.otf font.ttx

# Check font integrity
fontTools.ttTools.ttCompile font.ttx

# Extract glyph outline
ttx -t glyf input.otf
```

---

## 9. API Quick Reference

### fontTools Main Classes

```python
# Font file I/O
from fontTools.ttLib import TTFont
font = TTFont('file.otf')
font.save('output.otf')

# Create tables
from fontTools.ttLib import newTable
table = newTable('NAME')

# Feature compilation
from fontTools.feaLib.builder import Builder
builder = Builder(font, feature_code)

# XML conversion
font.importXML('font.ttx')
font.saveXML('font.ttx')

# Glyph operations
glyph_order = font.getGlyphOrder()
glyph_id = font.getGlyphID('A')
```

---

## 10. Resources & Further Reading

### Essential References
1. [Microsoft OpenType Spec](https://learn.microsoft.com/typography/opentype/)
2. [fontTools Documentation](https://fonttools.readthedocs.io/)
3. [Adobe AFDKO Spec](http://adobe-type-tools.github.io/afdko/)
4. [Simon Cozens Font Design](https://simoncozens.github.io/fonts-and-layout/)

### Advanced Topics
- [Variable Fonts](https://variablefonts.dev/)
- [HarfBuzz Shaping](https://harfbuzz.github.io/)
- [FontCode Research](https://www.cs.columbia.edu/cg/fontcode/)
- [TrueType Hinting](https://www.truetype-typography.com/)

### Tools
```bash
# Core tools
pip install fonttools
brew install harfbuzz fontforge

# Optional enhancements
pip install fonttools[interpolation]
pip install fonttools[woff]
pip install fonttools[ufo]
```

---

## 11. Real-World Examples

### Example 1: Embed Config in Font
```python
config = {"version": "1.0", "features": ["ligatures"]}
table = newTable('conf')
table.data = json.dumps(config).encode()
font['conf'] = table
font.save('configured.otf')

# Later, retrieve:
config = json.loads(TTFont('configured.otf')['conf'].data)
```

### Example 2: Create Ligature
```python
feature_code = """
feature liga {
  sub f f by f_f;
  sub f i by f_i;
  sub f f i by f_f_i;
} liga;
"""
builder = Builder(font, feature_code).build()
```

### Example 3: Add Variable Axis
```python
# Design space: light_master at wght=100, bold_master at wght=900
# Use fontTools.varLib.build() to interpolate
from fontTools.varLib import build
variable_font = build(designspace_path)
```

---

## 12. Comparison Quick Table

```
Method           | Setup | Speed | Reliability | Best For
─────────────────────────────────────────────────────────────
GSUB Rules       | ★★   | ★★★★ | ★★★★★      | Text transforms
Custom Table     | ★    | ★★★★ | ★★★★★      | Data storage
Variable Font    | ★★★★ | ★★★★ | ★★★★       | Lookups
FontCode         | ★★★★★| ★★   | ★★★★★      | Watermarking
SVG Metadata     | ★★★  | ★★   | ★★★        | Rich metadata
```

---

## 13. Checklist: Before Deploying

- [ ] Font parses without errors
- [ ] All tables intact after modifications
- [ ] Tested with target font engines (HarfBuzz, DirectWrite, Core Text)
- [ ] Data format documented
- [ ] Error handling implemented
- [ ] Backwards compatibility checked
- [ ] File size acceptable
- [ ] Security review complete
- [ ] Performance benchmarked
- [ ] Rollback plan in place

---

## 14. Emergency Reference

**Font won't load?**
```python
from fontTools.misc.loggingUtils import configLogger
configLogger(level=logging.DEBUG)
font = TTFont('problem.otf')  # See detailed errors
```

**Need to revert changes?**
```bash
git checkout font.otf  # If using version control
# OR
ttx -o reverted.otf backup.ttx  # From saved XML
```

**Feature rules not applying?**
```python
# Check feature exists
assert 'GSUB' in font
# Check feature is enabled
gsub = font['GSUB'].table
# Recompile feature code
builder = Builder(font, feature_code)
builder.build()
```

---

## Mnemonics

- **GSUB** = Glyph **SUB**stitution (replace glyphs)
- **GPOS** = Glyph **POS**itioning (move glyphs)
- **COLR** = **COL**o**R** table
- **CPAL** = **C**olor **PAL**ette
- **fvar** = **f**ont **var**iations
- **fpgm** = **f**ont **p**ro**g**ra**m**
- **cmap** = **c**haracter **map**

---

## Print This!

This cheatsheet fits on 2-3 pages printed. Laminate for reference at desk.

**Size**: A4 (or Letter)
**Font Size**: 10pt
**Columns**: 2
**Recommended**: Print §1-5, §7-8

---

**Last Updated**: 2026-01-31 | **Version**: 1.0
