import React, { useState } from 'react';
import {
  Check,
  Copy,
  Download,
  FileJson,
  Link2,
  Sparkles,
  Upload,
  X,
} from 'lucide-react';
import {
  AI_SET_GENERATOR_PROMPT,
  SAMPLE_SET_TEMPLATE,
  validateAndNormalizeSet,
} from '../setLoader';
import { QuestionSet } from '../types';

interface ImportSetModalProps {
  onClose: () => void;
  onImportSuccess: (set: QuestionSet) => void;
}

type Tab = 'file' | 'paste' | 'url';

export function ImportSetModal({ onClose, onImportSuccess }: ImportSetModalProps) {
  const [tab, setTab] = useState<Tab>('file');
  const [pasteText, setPasteText] = useState('');
  const [urlText, setUrlText] = useState('');
  const [customTitle, setCustomTitle] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [copiedPrompt, setCopiedPrompt] = useState(false);

  const handleParsed = (raw: unknown, fallbackTitle?: string) => {
    const normalized = validateAndNormalizeSet(raw, customTitle.trim() || fallbackTitle);
    if (customTitle.trim()) {
      normalized.title = customTitle.trim();
    }
    onImportSuccess(normalized);
    onClose();
  };

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setError(null);
    try {
      const text = await file.text();
      const parsed = JSON.parse(text);
      const baseName = file.name.replace(/\.json$/i, '');
      handleParsed(parsed, baseName);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Invalid JSON file.');
    }
  };

  const handlePasteImport = () => {
    setError(null);
    try {
      const cleaned = pasteText
        .trim()
        .replace(/^```json\s*/i, '')
        .replace(/^```\s*/i, '')
        .replace(/```$/i, '')
        .trim();
      const parsed = JSON.parse(cleaned);
      handleParsed(parsed);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not parse JSON.');
    }
  };

  const handleUrlImport = async () => {
    if (!urlText.trim()) return;
    setError(null);
    setLoading(true);
    try {
      const res = await fetch(urlText.trim());
      if (!res.ok) throw new Error(`HTTP ${res.status}: Could not fetch URL.`);
      const parsed = await res.json();
      handleParsed(parsed);
    } catch (err) {
      setError(
        err instanceof Error
          ? `${err.message} (Make sure the URL returns raw JSON with CORS enabled, e.g. raw.githubusercontent.com)`
          : 'Failed to fetch URL.'
      );
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadSample = () => {
    const blob = new Blob([JSON.stringify(SAMPLE_SET_TEMPLATE, null, 2)], {
      type: 'application/json',
    });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'set-11-template.json';
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleCopyPrompt = async () => {
    try {
      await navigator.clipboard.writeText(AI_SET_GENERATOR_PROMPT);
      setCopiedPrompt(true);
      setTimeout(() => setCopiedPrompt(false), 2500);
    } catch {
      setError('Could not access clipboard.');
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 backdrop-blur-sm p-4">
      <div className="bg-[var(--bg-surface)] border border-[var(--border-hairline)] rounded-xl shadow-2xl w-full max-w-xl max-h-[90vh] overflow-y-auto">
        <div className="flex items-center justify-between p-5 border-b border-[var(--border-hairline)]">
          <div>
            <h2 className="font-display text-lg font-bold text-[var(--ink-primary)]">
              Add Custom Practice Set
            </h2>
            <p className="text-xs text-[var(--ink-muted)] mt-0.5">
              Upload, paste, or link a JSON question set to practice on this device.
            </p>
          </div>
          <button
            onClick={onClose}
            className="p-1.5 rounded-lg text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-5 space-y-4">
          {/* Quick helper bar */}
          <div className="flex flex-wrap gap-2 p-3 rounded-lg bg-[var(--bg-subtle)] border border-[var(--border-hairline)]">
            <button
              onClick={handleCopyPrompt}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-90 transition-opacity cursor-pointer"
            >
              {copiedPrompt ? <Check className="w-3.5 h-3.5" /> : <Sparkles className="w-3.5 h-3.5" />}
              {copiedPrompt ? 'Copied AI Prompt!' : 'Copy AI Prompt for Set 11+'}
            </button>
            <button
              onClick={handleDownloadSample}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-medium bg-[var(--bg-surface)] border border-[var(--border-hairline)] text-[var(--ink-primary)] hover:bg-[var(--bg-canvas)] transition-colors cursor-pointer"
            >
              <Download className="w-3.5 h-3.5" />
              Download JSON Template
            </button>
          </div>

          {/* Optional title override */}
          <div>
            <label className="block text-xs font-medium text-[var(--ink-muted)] mb-1">
              Set Title (optional — overrides JSON title)
            </label>
            <input
              type="text"
              value={customTitle}
              onChange={(e) => setCustomTitle(e.target.value)}
              placeholder="e.g., Practice Set 11"
              className="w-full px-3 py-2 rounded-lg text-sm bg-[var(--bg-canvas)] text-[var(--ink-primary)] border border-[var(--border-hairline)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-primary)]"
            />
          </div>

          {/* Tabs */}
          <div className="grid grid-cols-3 gap-1 p-1 rounded-lg bg-[var(--bg-subtle)] border border-[var(--border-hairline)]">
            {(
              [
                { id: 'file', label: 'Upload File', icon: Upload },
                { id: 'paste', label: 'Paste JSON', icon: FileJson },
                { id: 'url', label: 'From URL', icon: Link2 },
              ] as const
            ).map(({ id, label, icon: Icon }) => (
              <button
                key={id}
                onClick={() => {
                  setTab(id);
                  setError(null);
                }}
                className={`flex items-center justify-center gap-1.5 py-2 rounded-md text-xs sm:text-sm font-medium transition-all cursor-pointer ${
                  tab === id
                    ? 'bg-[var(--bg-surface)] text-[var(--accent-primary)] border border-[var(--border-hairline)]'
                    : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)] border border-transparent'
                }`}
              >
                <Icon className="w-4 h-4" />
                {label}
              </button>
            ))}
          </div>

          {tab === 'file' && (
            <label className="flex flex-col items-center justify-center gap-2 p-8 border-2 border-dashed border-[var(--border-hairline)] rounded-lg hover:border-[var(--accent-primary)] transition-colors cursor-pointer bg-[var(--bg-subtle)]/40">
              <Upload className="w-8 h-8 text-[var(--accent-primary)]" />
              <span className="text-sm font-medium text-[var(--ink-primary)]">
                Click to choose a .json file
              </span>
              <span className="text-xs text-[var(--ink-muted)]">
                Supports full set object or plain array of questions
              </span>
              <input
                type="file"
                accept=".json,application/json"
                onChange={handleFileChange}
                className="hidden"
              />
            </label>
          )}

          {tab === 'paste' && (
            <div className="space-y-3">
              <textarea
                rows={8}
                value={pasteText}
                onChange={(e) => setPasteText(e.target.value)}
                placeholder='Paste JSON here... e.g. { "id": "set-11", "title": "Practice Set 11", "questions": [...] }'
                className="w-full p-3 rounded-lg text-xs font-mono-tech bg-[var(--bg-canvas)] text-[var(--ink-primary)] border border-[var(--border-hairline)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-primary)]"
              />
              <button
                onClick={handlePasteImport}
                disabled={!pasteText.trim()}
                className="w-full py-2.5 rounded-lg text-sm font-semibold bg-[var(--accent-primary)] text-white hover:opacity-90 disabled:opacity-50 transition-opacity cursor-pointer"
              >
                Import Pasted JSON
              </button>
            </div>
          )}

          {tab === 'url' && (
            <div className="space-y-3">
              <input
                type="url"
                value={urlText}
                onChange={(e) => setUrlText(e.target.value)}
                placeholder="https://raw.githubusercontent.com/.../set-11.json"
                className="w-full px-3 py-2.5 rounded-lg text-sm bg-[var(--bg-canvas)] text-[var(--ink-primary)] border border-[var(--border-hairline)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-primary)]"
              />
              <button
                onClick={handleUrlImport}
                disabled={!urlText.trim() || loading}
                className="w-full py-2.5 rounded-lg text-sm font-semibold bg-[var(--accent-primary)] text-white hover:opacity-90 disabled:opacity-50 transition-opacity cursor-pointer"
              >
                {loading ? 'Fetching JSON...' : 'Fetch & Import Set'}
              </button>
            </div>
          )}

          {error && (
            <div className="p-3 rounded-lg bg-[var(--accent-warn)]/10 border border-[var(--accent-warn)]/30 text-xs text-[var(--accent-warn)]">
              {error}
            </div>
          )}

          <div className="text-[11px] text-[var(--ink-muted)] pt-2 border-t border-[var(--border-hairline)] flex items-start gap-2">
            <Copy className="w-3.5 h-3.5 mt-0.5 shrink-0" />
            <span>
              Each question needs text, 4 options, the correct option index (0–3), and a short explanation. Download the template above for an example.
            </span>
          </div>
        </div>
      </div>
    </div>
  );
}
