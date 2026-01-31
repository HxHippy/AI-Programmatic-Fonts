'use client';

import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';

const API_BASE = 'http://localhost:8420';

interface Benchmark {
  name: string;
  glyph: string;
  traditional: string;
  glyph_tokens: number;
  trad_tokens: number;
  reduction: number;
  result: unknown;
  status: string;
}

interface Summary {
  count: number;
  total_glyph_tokens: number;
  total_trad_tokens: number;
  overall_reduction: number;
  tokens_saved: number;
}

export default function BenchmarkResults() {
  const [benchmarks, setBenchmarks] = useState<Benchmark[]>([]);
  const [summary, setSummary] = useState<Summary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const runBenchmarks = () => {
    setLoading(true);
    setError(null);

    fetch(`${API_BASE}/benchmark`)
      .then(res => res.json())
      .then(data => {
        setBenchmarks(data.benchmarks);
        setSummary(data.summary);
        setLoading(false);
      })
      .catch(err => {
        setError('Could not connect to API. Make sure backend is running.');
        setLoading(false);
      });
  };

  useEffect(() => {
    runBenchmarks();
  }, []);

  if (loading) {
    return (
      <div className="text-center py-12">
        <div className="animate-spin text-4xl mb-4">&#x21bb;</div>
        <p className="text-text-secondary">Running benchmarks...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="text-center py-12">
        <p className="text-red-400 mb-4">{error}</p>
        <p className="text-sm text-text-muted mb-4">Start the backend with: <code>python src/api.py</code></p>
        <button onClick={runBenchmarks} className="btn-secondary">
          Retry
        </button>
      </div>
    );
  }

  if (!summary) return null;

  return (
    <div className="space-y-8">
      {/* Summary Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0 }}
          className="glass rounded-xl p-6 text-center"
        >
          <div className="text-4xl font-mono font-bold text-brand-magenta">{summary.count}</div>
          <div className="text-text-secondary mt-1">Benchmarks</div>
        </motion.div>
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="glass rounded-xl p-6 text-center"
        >
          <div className="text-4xl font-mono font-bold text-brand-green">{summary.overall_reduction}%</div>
          <div className="text-text-secondary mt-1">Avg Reduction</div>
        </motion.div>
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="glass rounded-xl p-6 text-center"
        >
          <div className="text-4xl font-mono font-bold text-brand-orange">
            {Math.max(...benchmarks.map(b => b.reduction))}%
          </div>
          <div className="text-text-secondary mt-1">Max Reduction</div>
        </motion.div>
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="glass rounded-xl p-6 text-center"
        >
          <div className="text-4xl font-mono font-bold text-brand-yellow">{summary.tokens_saved}</div>
          <div className="text-text-secondary mt-1">Tokens Saved</div>
        </motion.div>
      </div>

      {/* Refresh Button */}
      <div className="flex justify-end">
        <button onClick={runBenchmarks} className="btn-secondary text-sm">
          Re-run Benchmarks
        </button>
      </div>

      {/* Token Totals Bar */}
      <div className="glass rounded-xl p-6">
        <h4 className="font-mono text-lg font-semibold mb-4">Total Token Usage</h4>
        <div className="space-y-4">
          <div>
            <div className="flex justify-between text-sm mb-2">
              <span className="text-brand-magenta font-medium">Glyph Code</span>
              <span className="font-mono">{summary.total_glyph_tokens} tokens</span>
            </div>
            <div className="h-8 bg-bg-elevated rounded-full overflow-hidden">
              <motion.div
                initial={{ width: 0 }}
                animate={{ width: `${(summary.total_glyph_tokens / summary.total_trad_tokens) * 100}%` }}
                transition={{ duration: 1, ease: 'easeOut' }}
                className="h-full bg-gradient-brand rounded-full"
              />
            </div>
          </div>
          <div>
            <div className="flex justify-between text-sm mb-2">
              <span className="text-text-secondary font-medium">Traditional Code</span>
              <span className="font-mono">{summary.total_trad_tokens} tokens</span>
            </div>
            <div className="h-8 bg-bg-elevated rounded-full overflow-hidden">
              <div className="h-full bg-text-muted rounded-full w-full" />
            </div>
          </div>
        </div>
      </div>

      {/* Results Table */}
      <div className="glass rounded-xl overflow-hidden">
        <table className="glyph-table">
          <thead>
            <tr className="bg-bg-elevated">
              <th>Operation</th>
              <th>Glyph Code</th>
              <th className="text-right">Glyph</th>
              <th className="text-right">Traditional</th>
              <th className="text-right">Reduction</th>
              <th className="text-center">Status</th>
            </tr>
          </thead>
          <tbody>
            {benchmarks.map((bench, i) => (
              <motion.tr
                key={bench.name}
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: i * 0.03 }}
              >
                <td className="font-medium">{bench.name}</td>
                <td>
                  <code className="font-mono text-brand-magenta">{bench.glyph}</code>
                </td>
                <td className="text-right font-mono">{bench.glyph_tokens}</td>
                <td className="text-right font-mono text-text-secondary">{bench.trad_tokens}</td>
                <td className="text-right">
                  <span
                    className={`font-mono font-medium ${
                      bench.reduction >= 70
                        ? 'text-brand-green'
                        : bench.reduction >= 60
                        ? 'text-brand-yellow'
                        : 'text-brand-orange'
                    }`}
                  >
                    {bench.reduction}%
                  </span>
                </td>
                <td className="text-center">
                  {bench.status === 'success' ? (
                    <span className="text-brand-green">&#x2714;</span>
                  ) : (
                    <span className="text-red-400">&#x2718;</span>
                  )}
                </td>
              </motion.tr>
            ))}
          </tbody>
          <tfoot>
            <tr className="bg-bg-elevated font-semibold">
              <td colSpan={2}>Total</td>
              <td className="text-right font-mono text-brand-magenta">{summary.total_glyph_tokens}</td>
              <td className="text-right font-mono text-text-secondary">{summary.total_trad_tokens}</td>
              <td className="text-right font-mono text-brand-green">{summary.overall_reduction}%</td>
              <td></td>
            </tr>
          </tfoot>
        </table>
      </div>

      {/* Best performer */}
      {benchmarks.length > 0 && (
        <div className="glass rounded-xl p-6 border border-brand-green/30">
          <h4 className="font-mono text-lg font-semibold text-brand-green mb-3">Best Performer</h4>
          {(() => {
            const best = benchmarks.reduce((a, b) => (a.reduction > b.reduction ? a : b));
            return (
              <p className="text-text-secondary leading-relaxed">
                <strong className="text-text-primary">{best.name}</strong>:{' '}
                <code className="font-mono text-brand-magenta px-2 py-0.5 bg-brand-magenta/10 rounded">
                  {best.glyph}
                </code>{' '}
                achieves <strong className="text-brand-green">{best.reduction}% token reduction</strong> compared to
                the equivalent {best.trad_tokens}-token Python code.
              </p>
            );
          })()}
        </div>
      )}

      {/* Methodology */}
      <div className="glass rounded-xl p-6">
        <h4 className="font-mono text-lg font-semibold mb-3">Methodology</h4>
        <ul className="space-y-2 text-text-secondary">
          <li className="flex items-start gap-2">
            <span className="text-brand-magenta">1.</span>
            Token counts measured using <code className="font-mono text-xs bg-bg-elevated px-1.5 py-0.5 rounded">tiktoken</code> (cl100k_base encoding)
          </li>
          <li className="flex items-start gap-2">
            <span className="text-brand-magenta">2.</span>
            Traditional code uses explicit loops and variable assignments
          </li>
          <li className="flex items-start gap-2">
            <span className="text-brand-magenta">3.</span>
            Both versions execute and produce identical results
          </li>
          <li className="flex items-start gap-2">
            <span className="text-brand-magenta">4.</span>
            Data fetched live from the Python API at <code className="font-mono text-xs bg-bg-elevated px-1.5 py-0.5 rounded">localhost:8420</code>
          </li>
        </ul>
      </div>
    </div>
  );
}
