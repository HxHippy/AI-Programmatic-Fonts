'use client';

import { useState } from 'react';
import { motion } from 'framer-motion';
import Image from 'next/image';
import GlyphEditor from '@/components/GlyphEditor';
import TokenComparison from '@/components/TokenComparison';
import GlyphReference from '@/components/GlyphReference';
import BenchmarkResults from '@/components/BenchmarkResults';

export default function Home() {
  const [activeTab, setActiveTab] = useState<'playground' | 'reference' | 'benchmark'>('playground');

  return (
    <main className="min-h-screen">
      {/* Header */}
      <header className="glass sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-4">
            <Image
              src="/logos/ks-icon.png"
              alt="Kief Studio"
              width={40}
              height={40}
              className="rounded-lg"
            />
            <div>
              <h1 className="font-mono font-semibold text-lg">Glyph Research Lab</h1>
              <p className="text-text-secondary text-sm">Kief Studio Research</p>
            </div>
          </div>

          {/* Tabs */}
          <nav className="flex gap-2">
            {(['playground', 'reference', 'benchmark'] as const).map((tab) => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={`px-4 py-2 rounded-lg font-medium transition-all ${
                  activeTab === tab
                    ? 'bg-brand-magenta/20 text-brand-magenta'
                    : 'text-text-secondary hover:text-text-primary hover:bg-white/5'
                }`}
              >
                {tab.charAt(0).toUpperCase() + tab.slice(1)}
              </button>
            ))}
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <section className="relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-b from-brand-magenta/5 to-transparent pointer-events-none" />
        <div className="max-w-7xl mx-auto px-6 py-16">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="text-center max-w-3xl mx-auto"
          >
            <h2 className="font-mono text-4xl md:text-5xl font-bold mb-4">
              <span className="gradient-text">Programmatic</span> Character Encoding
            </h2>
            <p className="text-text-secondary text-lg mb-8">
              Proving that single Unicode glyphs can encode complex operations,
              achieving <span className="text-brand-green font-semibold">61.4% token reduction</span> for LLM communication.
            </p>

            {/* Stats */}
            <div className="flex justify-center gap-8 flex-wrap">
              <div className="glass rounded-xl px-6 py-4">
                <div className="text-3xl font-mono font-bold text-brand-magenta">44</div>
                <div className="text-text-secondary text-sm">Glyphs</div>
              </div>
              <div className="glass rounded-xl px-6 py-4">
                <div className="text-3xl font-mono font-bold text-brand-green">61.4%</div>
                <div className="text-text-secondary text-sm">Token Reduction</div>
              </div>
              <div className="glass rounded-xl px-6 py-4">
                <div className="text-3xl font-mono font-bold text-brand-orange">86.4%</div>
                <div className="text-text-secondary text-sm">Max Reduction</div>
              </div>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Main Content */}
      <section className="max-w-7xl mx-auto px-6 pb-16">
        <motion.div
          key={activeTab}
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.3 }}
        >
          {activeTab === 'playground' && <PlaygroundSection />}
          {activeTab === 'reference' && <GlyphReference />}
          {activeTab === 'benchmark' && <BenchmarkResults />}
        </motion.div>
      </section>

      {/* Footer */}
      <footer className="border-t border-white/10 py-8">
        <div className="max-w-7xl mx-auto px-6">
          <div className="flex flex-col md:flex-row items-center justify-between gap-6">
            {/* LTFI Branding */}
            <div className="flex items-center gap-3">
              <Image
                src="/logos/ltfi-logo-white.png"
                alt="LTFI"
                width={80}
                height={32}
                className="opacity-80 hover:opacity-100 transition-opacity"
              />
              <span className="text-text-muted text-sm">Research Division</span>
            </div>

            {/* Center text */}
            <div className="text-center text-text-secondary text-sm">
              <p>Glyph Research Lab</p>
              <p className="text-text-muted">Proving programmatic character encoding for AI</p>
            </div>

            {/* Kief Studio */}
            <div className="flex items-center gap-3">
              <span className="text-text-muted text-sm">Built by</span>
              <Image
                src="/logos/ks-icon.png"
                alt="Kief Studio"
                width={28}
                height={28}
                className="rounded opacity-80 hover:opacity-100 transition-opacity"
              />
              <span className="text-text-secondary text-sm font-medium">Kief Studio</span>
            </div>
          </div>
        </div>
      </footer>
    </main>
  );
}

function PlaygroundSection() {
  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <div>
        <h3 className="font-mono text-xl font-semibold mb-4">Glyph Editor</h3>
        <GlyphEditor />
      </div>
      <div>
        <h3 className="font-mono text-xl font-semibold mb-4">Token Comparison</h3>
        <TokenComparison />
      </div>
    </div>
  );
}
