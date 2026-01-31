'use client';

import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';

const API_BASE = 'http://localhost:8420';

interface ComparisonResult {
  glyph: {
    code: string;
    tokens: number;
    chars: number;
    bytes: number;
    result: unknown;
    exec_status: string;
  };
  traditional: {
    code: string;
    tokens: number;
    chars: number;
    bytes: number;
  };
  comparison: {
    token_reduction: number;
    tokens_saved: number;
    char_reduction: number;
  };
}

interface Preset {
  name: string;
  glyph: string;
  traditional: string;
}

export default function TokenComparison() {
  const [glyphCode, setGlyphCode] = useState('');
  const [tradCode, setTradCode] = useState('');
  const [result, setResult] = useState<ComparisonResult | null>(null);
  const [isComparing, setIsComparing] = useState(false);
  const [presets, setPresets] = useState<Preset[]>([]);
  const [activePreset, setActivePreset] = useState<string | null>(null);

  // Fetch benchmark data for presets
  useEffect(() => {
    fetch(`${API_BASE}/benchmark`)
      .then(res => res.json())
      .then(data => {
        const benchPresets = data.benchmarks.slice(0, 6).map((b: any) => ({
          name: b.name,
          glyph: b.glyph,
          traditional: b.traditional,
        }));
        setPresets(benchPresets);
        if (benchPresets.length > 0) {
          loadPreset(benchPresets[0]);
        }
      })
      .catch(() => {
        // Fallback presets
        const fallback = [
          {
            name: 'Sum 1-10',
            glyph: 'Σ ⍳ 10',
            traditional: `result = 0\nfor i in range(10):\n    result = result + i\nprint(result)`,
          },
          {
            name: 'Reverse',
            glyph: '⌽ [1,2,3,4,5]',
            traditional: `arr = [1, 2, 3, 4, 5]\nreversed_arr = []\nfor i in range(len(arr) - 1, -1, -1):\n    reversed_arr.append(arr[i])\nprint(reversed_arr)`,
          },
        ];
        setPresets(fallback);
        loadPreset(fallback[0]);
      });
  }, []);

  const loadPreset = (preset: Preset) => {
    setGlyphCode(preset.glyph);
    setTradCode(preset.traditional);
    setActivePreset(preset.name);
    setResult(null);
  };

  const compare = async () => {
    if (!glyphCode || !tradCode) return;

    setIsComparing(true);

    try {
      const response = await fetch(`${API_BASE}/compare`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ glyph: glyphCode, traditional: tradCode }),
      });
      const data = await response.json();
      setResult(data);
    } catch {
      // Local fallback (rough estimate)
      const glyphTokens = Math.ceil(glyphCode.length / 3);
      const tradTokens = Math.ceil(tradCode.length / 4);

      setResult({
        glyph: {
          code: glyphCode,
          tokens: glyphTokens,
          chars: glyphCode.length,
          bytes: new TextEncoder().encode(glyphCode).length,
          result: null,
          exec_status: 'unknown',
        },
        traditional: {
          code: tradCode,
          tokens: tradTokens,
          chars: tradCode.length,
          bytes: new TextEncoder().encode(tradCode).length,
        },
        comparison: {
          token_reduction: Math.round((1 - glyphTokens / tradTokens) * 100 * 10) / 10,
          tokens_saved: tradTokens - glyphTokens,
          char_reduction: Math.round((1 - glyphCode.length / tradCode.length) * 100 * 10) / 10,
        },
      });
    } finally {
      setIsComparing(false);
    }
  };

  return (
    <div className="space-y-4">
      {/* Presets */}
      <div className="flex flex-wrap gap-2">
        {presets.map((preset) => (
          <button
            key={preset.name}
            onClick={() => loadPreset(preset)}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              activePreset === preset.name
                ? 'bg-brand-magenta/20 text-brand-magenta'
                : 'bg-bg-elevated text-text-secondary hover:text-text-primary'
            }`}
          >
            {preset.name}
          </button>
        ))}
      </div>

      {/* Side by Side Editors */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Glyph */}
        <div className="editor-container">
          <div className="bg-brand-magenta/10 px-4 py-2 border-b border-brand-magenta/20">
            <span className="text-sm font-medium text-brand-magenta">Glyph Code</span>
          </div>
          <textarea
            value={glyphCode}
            onChange={(e) => {
              setGlyphCode(e.target.value);
              setActivePreset(null);
            }}
            className="w-full bg-bg-paper p-4 font-mono text-lg text-text-primary resize-none focus:outline-none"
            rows={6}
            spellCheck={false}
          />
        </div>

        {/* Traditional */}
        <div className="editor-container">
          <div className="bg-white/5 px-4 py-2 border-b border-white/10">
            <span className="text-sm font-medium text-text-secondary">Traditional Code</span>
          </div>
          <textarea
            value={tradCode}
            onChange={(e) => {
              setTradCode(e.target.value);
              setActivePreset(null);
            }}
            className="w-full bg-bg-paper p-4 font-mono text-sm text-text-primary resize-none focus:outline-none"
            rows={6}
            spellCheck={false}
          />
        </div>
      </div>

      {/* Compare Button */}
      <button
        onClick={compare}
        disabled={isComparing || !glyphCode || !tradCode}
        className="btn-secondary w-full disabled:opacity-50"
      >
        {isComparing ? 'Comparing...' : 'Compare Token Usage'}
      </button>

      {/* Results */}
      {result && (
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          className="glass rounded-xl p-6"
        >
          <h4 className="font-mono text-lg font-semibold mb-4">Comparison Results</h4>

          <div className="grid grid-cols-3 gap-4 mb-6">
            <div className="text-center">
              <div className="text-3xl font-mono font-bold text-brand-magenta">
                {result.glyph.tokens}
              </div>
              <div className="text-sm text-text-secondary">Glyph Tokens</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-mono font-bold text-text-secondary">
                {result.traditional.tokens}
              </div>
              <div className="text-sm text-text-secondary">Traditional Tokens</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-mono font-bold text-brand-green">
                {result.comparison.token_reduction}%
              </div>
              <div className="text-sm text-text-secondary">Reduction</div>
            </div>
          </div>

          {/* Visual Bar */}
          <div className="space-y-2">
            <div className="flex items-center gap-3">
              <span className="text-sm text-text-secondary w-20">Glyph</span>
              <div className="flex-1 h-6 bg-bg-elevated rounded-full overflow-hidden">
                <motion.div
                  initial={{ width: 0 }}
                  animate={{ width: `${(result.glyph.tokens / result.traditional.tokens) * 100}%` }}
                  transition={{ duration: 0.5, ease: 'easeOut' }}
                  className="h-full bg-gradient-brand rounded-full"
                />
              </div>
              <span className="text-sm font-mono w-16 text-right">{result.glyph.tokens}</span>
            </div>
            <div className="flex items-center gap-3">
              <span className="text-sm text-text-secondary w-20">Traditional</span>
              <div className="flex-1 h-6 bg-bg-elevated rounded-full overflow-hidden">
                <div className="h-full bg-text-muted rounded-full w-full" />
              </div>
              <span className="text-sm font-mono w-16 text-right">{result.traditional.tokens}</span>
            </div>
          </div>

          {/* Execution Result */}
          {result.glyph.exec_status === 'success' && result.glyph.result !== null && (
            <div className="mt-4 p-3 bg-brand-green/10 border border-brand-green/30 rounded-lg">
              <span className="text-sm text-brand-green font-medium">Glyph Result: </span>
              <code className="font-mono text-text-primary">{JSON.stringify(result.glyph.result)}</code>
            </div>
          )}

          {/* Savings Badge */}
          <div className="mt-4 flex justify-center">
            <span className="token-badge token-badge-saved text-lg px-4 py-2">
              {result.comparison.tokens_saved} tokens saved
            </span>
          </div>
        </motion.div>
      )}
    </div>
  );
}
