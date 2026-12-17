import { Clock, Play, Plus, Trash2 } from 'lucide-react';
import { ExamAttempt, QuestionSet, QuizMode, SetManifestEntry } from '../types';

interface PracticeSetsViewProps {
  builtInSets: SetManifestEntry[];
  customSets: QuestionSet[];
  attempts: ExamAttempt[];
  loadingSetId: string | null;
  onStartBuiltInSet: (entry: SetManifestEntry, mode: QuizMode) => void;
  onStartCustomSet: (set: QuestionSet, mode: QuizMode) => void;
  onDeleteCustomSet: (setId: string) => void;
  onOpenImport: () => void;
}

export function PracticeSetsView({
  builtInSets,
  customSets,
  attempts,
  loadingSetId,
  onStartBuiltInSet,
  onStartCustomSet,
  onDeleteCustomSet,
  onOpenImport,
}: PracticeSetsViewProps) {
  const getStats = (setId: string) => {
    const list = attempts.filter((a) => a.setId === setId);
    if (list.length === 0) return null;
    const bestPct = Math.max(
      ...list.map((a) => (a.total > 0 ? Math.round((a.score / a.total) * 100) : 0))
    );
    return { count: list.length, bestPct };
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8 space-y-6">
      <header className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-5 border-b border-[var(--border-hairline)]">
        <div>
          <h1 className="font-display text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
            Practice Sets
          </h1>
          <p className="text-sm text-[var(--ink-muted)] mt-1">
            10 complete 100-question AEiE practice papers covering the full NEC syllabus.
          </p>
        </div>
        <button
          onClick={onOpenImport}
          className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer self-start sm:self-auto"
        >
          <Plus className="w-4 h-4" />
          Add set
        </button>
      </header>

      {/* Clean Ledger Table */}
      <div className="surface-panel rounded-lg overflow-hidden">
        <div className="hidden md:grid md:grid-cols-12 px-5 py-3 text-xs font-semibold text-[var(--ink-muted)] bg-[var(--bg-subtle)]/60 border-b border-[var(--border-hairline)]">
          <div className="col-span-4">Set</div>
          <div className="col-span-2">Questions</div>
          <div className="col-span-3">Best score</div>
          <div className="col-span-3 text-right">Actions</div>
        </div>

        <div className="divide-y divide-[var(--border-hairline)]">
          {builtInSets.map((entry, idx) => {
            const stats = getStats(entry.id);
            const isLoading = loadingSetId === entry.id;
            return (
              <div
                key={entry.id}
                className="px-5 py-3.5 grid grid-cols-1 md:grid-cols-12 gap-3 md:items-center hover:bg-[var(--bg-subtle)]/35 transition-colors"
              >
                <div className="md:col-span-4 flex items-baseline gap-3">
                  <span className="font-mono-tech text-xs text-[var(--ink-muted)] w-5 shrink-0">
                    {String(idx + 1).padStart(2, '0')}
                  </span>
                  <div>
                    <div className="text-sm font-semibold text-[var(--ink-primary)]">
                      {entry.title}
                    </div>
                    <div className="text-xs text-[var(--ink-muted)]">
                      {stats
                        ? `${stats.count} attempt${stats.count > 1 ? 's' : ''}`
                        : 'Not attempted yet'}
                    </div>
                  </div>
                </div>

                <div className="md:col-span-2 font-mono-tech text-xs text-[var(--ink-muted)]">
                  {entry.questionCount} Qs
                </div>

                <div className="md:col-span-3 flex items-center gap-3">
                  <div className="flex-1 max-w-[140px] h-1.5 rounded-full bg-[var(--bg-subtle)] overflow-hidden">
                    <div
                      className={`h-full rounded-full ${
                        stats && stats.bestPct >= 50
                          ? 'bg-[var(--accent-signal)]'
                          : 'bg-[var(--accent-warn)]'
                      }`}
                      style={{ width: `${stats?.bestPct ?? 0}%` }}
                    />
                  </div>
                  <span
                    className={`font-mono-tech text-xs font-semibold ${
                      stats === null
                        ? 'text-[var(--ink-muted)]'
                        : stats.bestPct >= 50
                        ? 'text-[var(--accent-signal)]'
                        : 'text-[var(--accent-warn)]'
                    }`}
                  >
                    {stats !== null ? `${stats.bestPct}%` : '—'}
                  </span>
                </div>

                <div className="md:col-span-3 flex items-center md:justify-end gap-2">
                  <button
                    onClick={() => onStartBuiltInSet(entry, 'practice')}
                    disabled={isLoading}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold surface-panel text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer disabled:opacity-50"
                  >
                    <Play className="w-3 h-3" />
                    {isLoading ? 'Loading...' : 'Practice'}
                  </button>
                  <button
                    onClick={() => onStartBuiltInSet(entry, 'exam')}
                    disabled={isLoading}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer disabled:opacity-50"
                  >
                    <Clock className="w-3 h-3" />
                    Mock
                  </button>
                </div>
              </div>
            );
          })}

          {customSets.map((set) => {
            const stats = getStats(set.id);
            return (
              <div
                key={set.id}
                className="px-5 py-3.5 grid grid-cols-1 md:grid-cols-12 gap-3 md:items-center bg-[var(--accent-primary)]/[0.03] hover:bg-[var(--accent-primary)]/[0.06] transition-colors"
              >
                <div className="md:col-span-4 flex items-baseline gap-3">
                  <span className="font-mono-tech text-[10px] px-1.5 py-0.5 rounded bg-[var(--accent-primary)]/15 text-[var(--accent-primary)] shrink-0">
                    Custom
                  </span>
                  <div>
                    <div className="text-sm font-semibold text-[var(--ink-primary)]">
                      {set.title}
                    </div>
                    <div className="text-xs text-[var(--ink-muted)]">
                      {stats
                        ? `${stats.count} attempt${stats.count > 1 ? 's' : ''}`
                        : 'Custom set'}
                    </div>
                  </div>
                </div>

                <div className="md:col-span-2 font-mono-tech text-xs text-[var(--ink-muted)]">
                  {set.questions.length} Qs
                </div>

                <div className="md:col-span-3 font-mono-tech text-xs font-semibold text-[var(--ink-primary)]">
                  {stats !== null ? `${stats.bestPct}%` : '—'}
                </div>

                <div className="md:col-span-3 flex items-center md:justify-end gap-2">
                  <button
                    onClick={() => onStartCustomSet(set, 'practice')}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold surface-panel text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
                  >
                    <Play className="w-3 h-3" />
                    Practice
                  </button>
                  <button
                    onClick={() => onStartCustomSet(set, 'exam')}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer"
                  >
                    <Clock className="w-3 h-3" />
                    Mock
                  </button>
                  <button
                    onClick={() => onDeleteCustomSet(set.id)}
                    title="Delete custom set"
                    className="p-1.5 rounded-md text-[var(--ink-muted)] hover:text-[var(--accent-warn)] hover:bg-[var(--bg-subtle)] cursor-pointer"
                  >
                    <Trash2 className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
