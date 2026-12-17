import {
  Activity,
  BookOpen,
  Compass,
  Contrast,
  Download,
  Layers,
  Moon,
  Plus,
  Sun,
  Timer,
  Upload,
} from 'lucide-react';
import React from 'react';
import { NavTab, ThemeMode } from '../types';

interface TopNavProps {
  activeTab: NavTab;
  onSelectTab: (tab: NavTab) => void;
  theme: ThemeMode;
  onSelectTheme: (theme: ThemeMode) => void;
  onOpenImport: () => void;
  onExportBackup: () => void;
  onImportBackup: (file: File) => void;
  studiedCount: number;
  wrongCount: number;
}

const NAV_ITEMS: Array<{
  id: NavTab;
  label: string;
  icon: React.ComponentType<{ className?: string }>;
}> = [
  { id: 'overview', label: 'Overview', icon: Compass },
  { id: 'mock', label: 'Mock exam', icon: Timer },
  { id: 'sets', label: 'Practice sets', icon: Layers },
  { id: 'study', label: 'Study book', icon: BookOpen },
  { id: 'analytics', label: 'Performance', icon: Activity },
];

const THEME_OPTIONS: Array<{
  id: ThemeMode;
  label: string;
  icon: React.ComponentType<{ className?: string }>;
}> = [
  { id: 'carbon', label: 'Carbon', icon: Moon },
  { id: 'pitch', label: 'Pitch', icon: Contrast },
  { id: 'paper', label: 'Paper', icon: Sun },
];

export function TopNav({
  activeTab,
  onSelectTab,
  theme,
  onSelectTheme,
  onOpenImport,
  onExportBackup,
  onImportBackup,
  studiedCount,
  wrongCount,
}: TopNavProps) {
  const handleFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const f = e.target.files?.[0];
    if (f) onImportBackup(f);
    e.target.value = '';
  };

  return (
    <header className="sticky top-0 z-30 border-b border-[var(--border-hairline)] bg-[var(--bg-surface)]/95 backdrop-blur-md">
      <div className="max-w-[1440px] mx-auto px-4 sm:px-6 lg:px-8">
        <div className="h-14 flex items-center justify-between gap-3">
          {/* Brand */}
          <button
            onClick={() => onSelectTab('overview')}
            className="flex items-center gap-2.5 shrink-0 cursor-pointer group"
          >
            <span className="w-2.5 h-2.5 rounded-full bg-[var(--accent-primary)] shrink-0" />
            <span className="font-display font-bold text-base sm:text-[17px] text-[var(--ink-primary)] tracking-tight">
              NEC AEiE Desk
            </span>
          </button>

          {/* Desktop Center Nav */}
          <nav className="hidden lg:flex items-center gap-1">
            {NAV_ITEMS.map(({ id, label, icon: Icon }) => {
              const active = activeTab === id;
              return (
                <button
                  key={id}
                  onClick={() => onSelectTab(id)}
                  className={`flex items-center gap-2 px-3 py-1.5 rounded-lg text-sm font-medium transition-colors cursor-pointer ${
                    active
                      ? 'bg-[var(--accent-primary)]/14 text-[var(--accent-primary)] font-semibold'
                      : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)]'
                  }`}
                >
                  <Icon className="w-4 h-4 shrink-0" />
                  <span>{label}</span>
                  {id === 'study' && (
                    <span className="font-mono-tech text-[11px] opacity-80">
                      {studiedCount}/60
                    </span>
                  )}
                  {id === 'analytics' && wrongCount > 0 && (
                    <span className="font-mono-tech text-[11px] text-[var(--accent-warn)]">
                      {wrongCount}
                    </span>
                  )}
                </button>
              );
            })}
          </nav>

          {/* Right Utilities: Add Set, Backup/Restore, Theme Changer */}
          <div className="flex items-center gap-1.5 sm:gap-2 shrink-0">
            <button
              onClick={onOpenImport}
              className="inline-flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-semibold text-[var(--accent-primary)] bg-[var(--accent-primary)]/10 hover:bg-[var(--accent-primary)]/18 transition-colors cursor-pointer"
            >
              <Plus className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">Add set</span>
            </button>

            <div className="hidden md:flex items-center border-l border-[var(--border-hairline)] pl-2 gap-0.5">
              <button
                onClick={onExportBackup}
                title="Export progress backup (.json)"
                className="p-1.5 rounded-md text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] transition-colors cursor-pointer"
              >
                <Download className="w-4 h-4" />
              </button>
              <label
                title="Restore progress backup (.json)"
                className="p-1.5 rounded-md text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] transition-colors cursor-pointer"
              >
                <Upload className="w-4 h-4" />
                <input
                  type="file"
                  accept=".json,application/json"
                  onChange={handleFile}
                  className="hidden"
                />
              </label>
            </div>

            {/* Theme Changer */}
            <div
              role="group"
              aria-label="Theme selector"
              className="inline-flex items-center p-0.5 rounded-lg bg-[var(--bg-subtle)] border border-[var(--border-hairline)]"
            >
              {THEME_OPTIONS.map(({ id, label, icon: Icon }) => {
                const active = theme === id;
                return (
                  <button
                    key={id}
                    onClick={() => onSelectTheme(id)}
                    title={`${label} theme`}
                    className={`inline-flex items-center gap-1 px-2 py-1 rounded-md text-[11px] font-medium transition-colors cursor-pointer ${
                      active
                        ? 'bg-[var(--bg-surface)] text-[var(--ink-primary)] shadow-xs border border-[var(--border-hairline)]'
                        : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)] border border-transparent'
                    }`}
                  >
                    <Icon className="w-3.5 h-3.5" />
                    <span className="hidden xl:inline">{label}</span>
                  </button>
                );
              })}
            </div>
          </div>
        </div>

        {/* Mobile / Tablet Scrollable Nav Row */}
        <nav className="lg:hidden flex overflow-x-auto pb-2.5 gap-1 no-scrollbar -mx-1 px-1">
          {NAV_ITEMS.map(({ id, label, icon: Icon }) => {
            const active = activeTab === id;
            return (
              <button
                key={id}
                onClick={() => onSelectTab(id)}
                className={`shrink-0 flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-medium cursor-pointer ${
                  active
                    ? 'bg-[var(--accent-primary)] text-white'
                    : 'text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)]'
                }`}
              >
                <Icon className="w-3.5 h-3.5" />
                {label}
                {id === 'study' && (
                  <span className="font-mono-tech text-[10px] opacity-80">
                    {studiedCount}/60
                  </span>
                )}
              </button>
            );
          })}
        </nav>
      </div>
    </header>
  );
}
