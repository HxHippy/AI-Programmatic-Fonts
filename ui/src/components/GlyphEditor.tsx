'use client';

import { useState, useCallback, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

interface GlyphShortcut {
  symbol: string;
  name: string;
  desc: string;
}

interface ExecutionResult {
  status: 'success' | 'error';
  result?: unknown;
  error?: string;
  tokens?: number;
  chars?: number;
  bytes?: number;
}

const API_BASE = 'http://localhost:8420';

export default function GlyphEditor() {
  const [code, setCode] = useState('Σ ⍳ 10');
  const [result, setResult] = useState<ExecutionResult | null>(null);
  const [isExecuting, setIsExecuting] = useState(false);
  const [shortcuts, setShortcuts] = useState<GlyphShortcut[]>([]);

  // Fetch glyphs for toolbar
  useEffect(() => {
    fetch(`${API_BASE}/glyphs`)
      .then(res => res.json())
      .then(data => {
        // Pick useful glyphs for the toolbar
        const useful = ['⍳', 'Σ', '⌽', '↑', '↓', 'μ', '∪', '∈', '√', '⊕', '⊙', '∆'];
        const filtered = data.glyphs
          .filter((g: any) => useful.includes(g.symbol))
          .map((g: any) => ({
            symbol: g.symbol,
            name: g.name,
            desc: g.monadic || g.dyadic || g.name,
          }));
        setShortcuts(filtered);
      })
      .catch(() => {
        // Fallback shortcuts
        setShortcuts([
          { symbol: '⍳', name: 'iota', desc: 'range' },
          { symbol: 'Σ', name: 'sum', desc: 'sum' },
          { symbol: '⌽', name: 'reverse', desc: 'reverse' },
          { symbol: '↑', name: 'take', desc: 'take n' },
          { symbol: '↓', name: 'drop', desc: 'drop n' },
          { symbol: 'μ', name: 'mean', desc: 'mean' },
        ]);
      });
  }, []);

  const insertGlyph = useCallback((glyph: string) => {
    setCode(prev => prev + glyph);
  }, []);

  const executeCode = useCallback(async () => {
    if (!code.trim()) return;

    setIsExecuting(true);
    setResult(null);

    try {
      const response = await fetch(`${API_BASE}/execute`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code }),
      });
      const data = await response.json();

      if (data.status === 'error') {
        setResult({ status: 'error', error: data.error });
      } else {
        setResult({
          status: 'success',
          result: data.result,
          tokens: data.tokens,
          chars: data.chars,
          bytes: data.bytes,
        });
      }
    } catch (err) {
      setResult({
        status: 'error',
        error: 'API not available. Start the backend with: python src/api.py',
      });
    } finally {
      setIsExecuting(false);
    }
  }, [code]);

  // Execute on Enter (with Shift)
  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && e.shiftKey) {
      e.preventDefault();
      executeCode();
    }
  };

  return (
    <div className="space-y-4">
      {/* Glyph Toolbar */}
      <div className="glass rounded-lg p-3">
        <div className="text-xs text-text-secondary mb-2 uppercase tracking-wider">Quick Insert</div>
        <div className="flex flex-wrap gap-2">
          {shortcuts.map(({ symbol, name, desc }) => (
            <button
              key={symbol}
              onClick={() => insertGlyph(symbol)}
              className="group relative px-3 py-2 rounded-md bg-bg-elevated hover:bg-brand-magenta/20 transition-colors"
              title={`${name}: ${desc}`}
            >
              <span className="font-mono text-xl text-brand-magenta">{symbol}</span>
              <span className="absolute -bottom-6 left-1/2 -translate-x-1/2 text-xs text-text-secondary opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap z-10">
                {desc}
              </span>
            </button>
          ))}
        </div>
      </div>

      {/* Code Input */}
      <div className="editor-container">
        <div className="bg-bg-elevated px-4 py-2 border-b border-white/10 flex items-center justify-between">
          <span className="text-sm text-text-secondary">glyph code</span>
          <span className="text-xs text-text-muted font-mono">{code.length} chars | Shift+Enter to run</span>
        </div>
        <textarea
          value={code}
          onChange={(e) => setCode(e.target.value)}
          onKeyDown={handleKeyDown}
          className="w-full bg-bg-paper p-4 font-mono text-xl text-text-primary resize-none focus:outline-none"
          rows={4}
          placeholder="Enter glyph code..."
          spellCheck={false}
        />
      </div>

      {/* Execute Button */}
      <button
        onClick={executeCode}
        disabled={isExecuting || !code.trim()}
        className="btn-primary w-full flex items-center justify-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {isExecuting ? (
          <>
            <span className="animate-spin">&#x21bb;</span>
            Executing...
          </>
        ) : (
          <>
            <span>&#x25B6;</span>
            Execute
          </>
        )}
      </button>

      {/* Result */}
      <AnimatePresence mode="wait">
        {result && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            className={`result-box ${result.status === 'success' ? 'result-success' : 'result-error'}`}
          >
            <div className="flex items-center justify-between mb-2">
              <span className={`text-sm font-medium ${result.status === 'success' ? 'text-brand-green' : 'text-red-400'}`}>
                {result.status === 'success' ? 'Result' : 'Error'}
              </span>
              {result.tokens !== undefined && (
                <div className="flex gap-2">
                  <span className="token-badge token-badge-glyph">{result.tokens} tokens</span>
                  <span className="token-badge token-badge-trad">{result.chars} chars</span>
                </div>
              )}
            </div>
            <pre className="text-lg whitespace-pre-wrap">
              {result.status === 'success'
                ? JSON.stringify(result.result, null, 2)
                : result.error}
            </pre>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Examples */}
      <div className="glass rounded-lg p-4">
        <div className="text-sm text-text-secondary mb-3">Try these examples:</div>
        <div className="grid grid-cols-2 gap-2">
          {[
            { code: '⍳ 5', desc: 'Generate [0,1,2,3,4]' },
            { code: 'Σ [1,2,3,4,5]', desc: 'Sum = 15' },
            { code: '⌽ [1,2,3]', desc: 'Reverse' },
            { code: 'μ [1,2,3,4,5]', desc: 'Mean = 3' },
            { code: '3 ↑ [1,2,3,4,5]', desc: 'Take first 3' },
            { code: '∪ [1,2,2,3,3]', desc: 'Unique' },
          ].map(({ code: exCode, desc }) => (
            <button
              key={exCode}
              onClick={() => setCode(exCode)}
              className="text-left px-3 py-2 rounded-md bg-bg-elevated hover:bg-bg-hover transition-colors"
            >
              <code className="font-mono text-brand-magenta">{exCode}</code>
              <span className="text-text-secondary text-sm ml-2">{desc}</span>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
