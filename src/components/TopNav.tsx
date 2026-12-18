import {
  Activity,
  BookOpen,
  Compass,
  Contrast,
  Download,
  Layers,
  Menu,
  Moon,
  Plus,
  Sun,
  Timer,
  Upload,
  X,
} from 'lucide-react';
import React, { useEffect, useState } from 'react';
import { isPlainLeftClick, TAB_PATHS } from '../router';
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
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const handleFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const f = e.target.files?.[0];
    if (f) {
      onImportBackup(f);
      setMobileMenuOpen(false);
    }
    e.target.value = '';
  };

  // Lock body scroll & close on Escape when mobile drawer is open
  useEffect(() => {
    if (!mobileMenuOpen) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setMobileMenuOpen(false);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener('keydown', onKeyDown);
    };
  }, [mobileMenuOpen]);

  // Swipe right to close mobile menu drawer when open
  useEffect(() => {
    if (!mobileMenuOpen) return;
    let startX = 0;
    let startY = 0;
    let tracking = false;

    const onTouchStart = (e: TouchEvent) => {
      if (e.touches.length !== 1) return;
      startX = e.touches[0].clientX;
      startY = e.touches[0].clientY;
      tracking = true;
    };

    const onTouchEnd = (e: TouchEvent) => {
      if (!tracking || e.changedTouches.length !== 1) return;
      tracking = false;
      const dx = e.changedTouches[0].clientX - startX;
      const dy = e.changedTouches[0].clientY - startY;
      if (dx > 50 && Math.abs(dx) > Math.abs(dy) * 1.4) {
        setMobileMenuOpen(false);
      }
    };

    window.addEventListener('touchstart', onTouchStart, { passive: true });
    window.addEventListener('touchend', onTouchEnd, { passive: true });
    return () => {
      window.removeEventListener('touchstart', onTouchStart);
      window.removeEventListener('touchend', onTouchEnd);
    };
  }, [mobileMenuOpen]);

  return (
    <>
      <header className="sticky top-0 z-30 border-b border-[var(--border-hairline)] bg-[var(--bg-surface)]/95 backdrop-blur-md">
        <div className="max-w-[1440px] mx-auto px-4 sm:px-6 lg:px-8">
          <div className="h-14 flex items-center justify-between gap-3">
            {/* Brand */}
            <a
              href={TAB_PATHS.overview}
              onClick={(e) => {
                if (isPlainLeftClick(e)) {
                  e.preventDefault();
                  onSelectTab('overview');
                  setMobileMenuOpen(false);
                }
              }}
              className="flex items-center gap-2.5 shrink-0 cursor-pointer group"
            >
              <span className="w-2.5 h-2.5 rounded-full bg-[var(--accent-primary)] shrink-0" />
              <span className="font-display font-bold text-base sm:text-[17px] text-[var(--ink-primary)] tracking-tight">
                NEC AEiE Desk
              </span>
            </a>

            {/* Desktop Center Nav */}
            <nav className="hidden lg:flex items-center gap-1">
              {NAV_ITEMS.map(({ id, label, icon: Icon }) => {
                const active = activeTab === id;
                return (
                  <a
                    key={id}
                    href={TAB_PATHS[id]}
                    onClick={(e) => {
                      if (isPlainLeftClick(e)) {
                        e.preventDefault();
                        onSelectTab(id);
                      }
                    }}
                    aria-current={active ? 'page' : undefined}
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
                  </a>
                );
              })}
            </nav>

            {/* Desktop Right Utilities: Add Set, Backup/Restore, Theme Changer */}
            <div className="hidden lg:flex items-center gap-2 shrink-0">
              <button
                onClick={onOpenImport}
                className="inline-flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-semibold text-[var(--accent-primary)] bg-[var(--accent-primary)]/10 hover:bg-[var(--accent-primary)]/18 transition-colors cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>Add set</span>
              </button>

              <div className="flex items-center border-l border-[var(--border-hairline)] pl-2 gap-0.5">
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

            {/* Mobile Hamburger Button (Right) */}
            <button
              type="button"
              onClick={() => setMobileMenuOpen(true)}
              aria-label="Open navigation menu"
              aria-expanded={mobileMenuOpen}
              className="lg:hidden inline-flex items-center justify-center p-2 -mr-1.5 rounded-lg text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] transition-colors cursor-pointer"
            >
              <Menu className="w-5 h-5" />
            </button>
          </div>
        </div>
      </header>

      {/* Mobile Slide-Over Right Navigation Drawer */}
      <div
        aria-hidden={!mobileMenuOpen}
        className={`lg:hidden fixed inset-0 z-50 transition-opacity duration-200 ${
          mobileMenuOpen ? 'opacity-100 pointer-events-auto' : 'opacity-0 pointer-events-none'
        }`}
      >
        <div
          onClick={() => setMobileMenuOpen(false)}
          className="absolute inset-0 bg-black/50 backdrop-blur-[1px]"
        />
        <aside
          role="dialog"
          aria-modal="true"
          aria-label="Navigation menu"
          className={`absolute inset-y-0 right-0 w-[82vw] max-w-xs bg-[var(--bg-surface)] border-l border-[var(--border-hairline)] shadow-2xl flex flex-col transition-transform duration-250 ease-out ${
            mobileMenuOpen ? 'translate-x-0' : 'translate-x-full'
          }`}
        >
          {/* Drawer Header */}
          <div className="h-14 px-4 border-b border-[var(--border-hairline)] flex items-center justify-between shrink-0">
            <div className="flex items-center gap-2">
              <span className="w-2.5 h-2.5 rounded-full bg-[var(--accent-primary)] shrink-0" />
              <span className="font-display font-bold text-sm text-[var(--ink-primary)] tracking-tight">
                NEC AEiE Desk
              </span>
            </div>
            <button
              type="button"
              onClick={() => setMobileMenuOpen(false)}
              aria-label="Close navigation menu"
              className="p-1.5 rounded-md text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
            >
              <X className="w-4 h-4" />
            </button>
          </div>

          {/* Drawer Body */}
          <div className="flex-1 overflow-y-auto p-4 space-y-6">
            {/* Primary Navigation */}
            <nav className="space-y-1">
              <div className="px-2 pb-1 text-[11px] font-semibold uppercase tracking-wider text-[var(--ink-muted)]">
                Navigate
              </div>
              {NAV_ITEMS.map(({ id, label, icon: Icon }) => {
                const active = activeTab === id;
                return (
                  <a
                    key={id}
                    href={TAB_PATHS[id]}
                    onClick={(e) => {
                      if (isPlainLeftClick(e)) {
                        e.preventDefault();
                        onSelectTab(id);
                        setMobileMenuOpen(false);
                      }
                    }}
                    aria-current={active ? 'page' : undefined}
                    className={`flex items-center justify-between gap-2 px-3 py-2.5 rounded-lg text-sm font-medium transition-colors cursor-pointer ${
                      active
                        ? 'bg-[var(--accent-primary)]/14 text-[var(--accent-primary)] font-semibold'
                        : 'text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)]'
                    }`}
                  >
                    <span className="flex items-center gap-2.5">
                      <Icon className="w-4 h-4 shrink-0" />
                      <span>{label}</span>
                    </span>
                    {id === 'study' && (
                      <span className="font-mono-tech text-xs opacity-80">
                        {studiedCount}/60
                      </span>
                    )}
                    {id === 'analytics' && wrongCount > 0 && (
                      <span className="font-mono-tech text-xs text-[var(--accent-warn)]">
                        {wrongCount}
                      </span>
                    )}
                  </a>
                );
              })}
            </nav>

            {/* Quick Actions */}
            <div className="space-y-2 pt-4 border-t border-[var(--border-hairline)]">
              <div className="px-2 pb-1 text-[11px] font-semibold uppercase tracking-wider text-[var(--ink-muted)]">
                Tools &amp; Backup
              </div>
              <button
                type="button"
                onClick={() => {
                  setMobileMenuOpen(false);
                  onOpenImport();
                }}
                className="w-full flex items-center gap-2.5 px-3 py-2.5 rounded-lg text-sm font-semibold text-[var(--accent-primary)] bg-[var(--accent-primary)]/10 hover:bg-[var(--accent-primary)]/18 transition-colors cursor-pointer"
              >
                <Plus className="w-4 h-4 shrink-0" />
                <span>Add custom set</span>
              </button>

              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => {
                    onExportBackup();
                    setMobileMenuOpen(false);
                  }}
                  className="flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg text-xs font-medium text-[var(--ink-primary)] bg-[var(--bg-subtle)] hover:bg-[var(--bg-subtle)]/80 border border-[var(--border-hairline)] transition-colors cursor-pointer"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span>Export</span>
                </button>
                <label className="flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg text-xs font-medium text-[var(--ink-primary)] bg-[var(--bg-subtle)] hover:bg-[var(--bg-subtle)]/80 border border-[var(--border-hairline)] transition-colors cursor-pointer">
                  <Upload className="w-3.5 h-3.5" />
                  <span>Restore</span>
                  <input
                    type="file"
                    accept=".json,application/json"
                    onChange={handleFile}
                    className="hidden"
                  />
                </label>
              </div>
            </div>

            {/* Theme Selector */}
            <div className="space-y-2 pt-4 border-t border-[var(--border-hairline)]">
              <div className="px-2 pb-1 text-[11px] font-semibold uppercase tracking-wider text-[var(--ink-muted)]">
                Theme
              </div>
              <div
                role="group"
                aria-label="Theme selector"
                className="grid grid-cols-3 gap-1 p-1 rounded-lg bg-[var(--bg-subtle)] border border-[var(--border-hairline)]"
              >
                {THEME_OPTIONS.map(({ id, label, icon: Icon }) => {
                  const active = theme === id;
                  return (
                    <button
                      key={id}
                      type="button"
                      onClick={() => onSelectTheme(id)}
                      className={`flex items-center justify-center gap-1.5 py-2 rounded-md text-xs font-medium transition-colors cursor-pointer ${
                        active
                          ? 'bg-[var(--bg-surface)] text-[var(--ink-primary)] shadow-xs border border-[var(--border-hairline)]'
                          : 'text-[var(--ink-muted)] hover:text-[var(--ink-primary)] border border-transparent'
                      }`}
                    >
                      <Icon className="w-3.5 h-3.5" />
                      <span>{label}</span>
                    </button>
                  );
                })}
              </div>
            </div>
          </div>
        </aside>
      </div>
    </>
  );
}
