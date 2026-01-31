'use client';

import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';

const API_BASE = 'http://localhost:8420';

interface Glyph {
  symbol: string;
  name: string;
  monadic: string | null;
  dyadic: string | null;
  category: string;
  has_monadic: boolean;
  has_dyadic: boolean;
}

export default function GlyphReference() {
  const [glyphs, setGlyphs] = useState<Glyph[]>([]);
  const [categories, setCategories] = useState<string[]>([]);
  const [filter, setFilter] = useState<string | null>(null);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${API_BASE}/glyphs`)
      .then(res => res.json())
      .then(data => {
        setGlyphs(data.glyphs);
        const cats = [...new Set(data.glyphs.map((g: Glyph) => g.category))] as string[];
        setCategories(cats.sort());
        setLoading(false);
      })
      .catch(() => {
        setLoading(false);
      });
  }, []);

  const filteredGlyphs = glyphs.filter(g => {
    if (filter && g.category !== filter) return false;
    if (search) {
      const s = search.toLowerCase();
      return (
        g.symbol.includes(s) ||
        g.name.toLowerCase().includes(s) ||
        g.monadic?.toLowerCase().includes(s) ||
        g.dyadic?.toLowerCase().includes(s)
      );
    }
    return true;
  });

  if (loading) {
    return (
      <div className="text-center py-12">
        <div className="animate-spin text-4xl mb-4">&#x21bb;</div>
        <p className="text-text-secondary">Loading glyphs from API...</p>
      </div>
    );
  }

  if (glyphs.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-text-secondary mb-4">Could not load glyphs from API.</p>
        <p className="text-sm text-text-muted">Make sure the backend is running: <code>python src/api.py</code></p>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Filters */}
      <div className="flex flex-wrap items-center gap-4">
        <div className="flex-1 min-w-[200px]">
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search glyphs..."
            className="w-full px-4 py-2 rounded-lg bg-bg-elevated border border-white/10 text-text-primary placeholder-text-muted focus:outline-none focus:border-brand-magenta/50"
          />
        </div>
        <div className="flex flex-wrap gap-2">
          <button
            onClick={() => setFilter(null)}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
              filter === null
                ? 'bg-brand-magenta/20 text-brand-magenta'
                : 'bg-bg-elevated text-text-secondary hover:text-text-primary'
            }`}
          >
            All ({glyphs.length})
          </button>
          {categories.map((cat) => {
            const count = glyphs.filter(g => g.category === cat).length;
            return (
              <button
                key={cat}
                onClick={() => setFilter(cat)}
                className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
                  filter === cat
                    ? 'bg-brand-magenta/20 text-brand-magenta'
                    : 'bg-bg-elevated text-text-secondary hover:text-text-primary'
                }`}
              >
                {cat} ({count})
              </button>
            );
          })}
        </div>
      </div>

      {/* Count */}
      <div className="text-sm text-text-secondary">
        Showing {filteredGlyphs.length} of {glyphs.length} glyphs
      </div>

      {/* Table */}
      <div className="glass rounded-xl overflow-hidden">
        <table className="glyph-table">
          <thead>
            <tr className="bg-bg-elevated">
              <th className="w-20">Symbol</th>
              <th className="w-32">Name</th>
              <th>Monadic (1 arg)</th>
              <th>Dyadic (2 args)</th>
              <th className="w-32">Category</th>
            </tr>
          </thead>
          <tbody>
            {filteredGlyphs.map((glyph, i) => (
              <motion.tr
                key={glyph.symbol}
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: i * 0.02 }}
              >
                <td>
                  <span className="symbol">{glyph.symbol}</span>
                </td>
                <td className="font-mono text-text-primary">{glyph.name}</td>
                <td className="text-text-secondary">
                  {glyph.monadic || <span className="text-text-muted">-</span>}
                </td>
                <td className="text-text-secondary">
                  {glyph.dyadic || <span className="text-text-muted">-</span>}
                </td>
                <td>
                  <span className="text-xs px-2 py-1 rounded bg-bg-elevated text-text-secondary">
                    {glyph.category}
                  </span>
                </td>
              </motion.tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Live Examples */}
      <LiveExamples />
    </div>
  );
}

function LiveExamples() {
  const [examples, setExamples] = useState<Array<{ code: string; result: string; desc: string }>>([]);

  useEffect(() => {
    const codes = [
      { code: '⍳ 5', desc: 'Generate range' },
      { code: 'Σ ⍳ 10', desc: 'Sum of range' },
      { code: '⌽ [1,2,3]', desc: 'Reverse array' },
      { code: '3 ↑ [1,2,3,4,5]', desc: 'Take first 3' },
      { code: 'μ [1,2,3,4,5]', desc: 'Calculate mean' },
      { code: '∪ [1,2,2,3,3]', desc: 'Unique elements' },
      { code: '5 ∈ [1,2,3,4,5]', desc: 'Membership test' },
      { code: '[1,2,3] ⊙ [4,5,6]', desc: 'Dot product' },
    ];

    // Execute each example
    Promise.all(
      codes.map(async ({ code, desc }) => {
        try {
          const res = await fetch(`${API_BASE}/execute`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code }),
          });
          const data = await res.json();
          return {
            code,
            desc,
            result: data.status === 'success' ? JSON.stringify(data.result) : 'error',
          };
        } catch {
          return { code, desc, result: '?' };
        }
      })
    ).then(setExamples);
  }, []);

  if (examples.length === 0) return null;

  return (
    <div className="glass rounded-xl p-6">
      <h4 className="font-mono text-lg font-semibold mb-4">Live Examples (from API)</h4>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {examples.map(({ code, result, desc }) => (
          <div key={code} className="bg-bg-elevated rounded-lg p-4">
            <code className="font-mono text-lg text-brand-magenta">{code}</code>
            <div className="flex items-center gap-2 mt-2">
              <span className="text-text-muted">=</span>
              <span className="font-mono text-brand-green">{result}</span>
            </div>
            <div className="text-sm text-text-secondary mt-1">{desc}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
