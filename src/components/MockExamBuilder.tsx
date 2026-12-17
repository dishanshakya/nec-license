import { useState } from 'react';
import { BookOpen, Shuffle, SlidersHorizontal, Timer } from 'lucide-react';
import { ChapterMeta, ChapterPerformance, QuizMode } from '../types';

interface MockExamBuilderProps {
  chapters: ChapterMeta[];
  chapterStats: Record<number, ChapterPerformance>;
  seenCount: number;
  totalQuestions: number;
  loadingAction: string | null;
  onStartStratified: (count: number, mode: QuizMode, prioritizeUnseen: boolean) => void;
  onStartChapterDrill: (chapterId: number, count: number, mode: QuizMode) => void;
}

export function MockExamBuilder({
  chapters,
  chapterStats,
  seenCount,
  totalQuestions,
  loadingAction,
  onStartStratified,
  onStartChapterDrill,
}: MockExamBuilderProps) {
  const [prioritizeUnseen, setPrioritizeUnseen] = useState(true);
  const [selectedChapter, setSelectedChapter] = useState<number>(1);
  const [drillCount, setDrillCount] = useState<number>(25);

  const unseenRemaining = Math.max(0, totalQuestions - seenCount);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8 space-y-8">
      <header className="pb-5 border-b border-[var(--border-hairline)]">
        <h1 className="font-display text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
          Mock Exams
        </h1>
        <p className="text-sm text-[var(--ink-muted)] mt-1 max-w-[64ch]">
          Test yourself under real NEC Registration Exam conditions — 100 marks, 2 hours, 50% pass
          mark, and no negative marking.
        </p>
      </header>

      {/* Primary Mock Exam Bench */}
      <section className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
        <div className="lg:col-span-7 surface-panel rounded-lg p-6 space-y-5">
          <div className="flex items-start justify-between gap-4">
            <div>
              <h2 className="font-display text-lg font-bold text-[var(--ink-primary)]">
                Full Syllabus Mock Exam
              </h2>
              <p className="text-xs sm:text-sm text-[var(--ink-muted)] mt-1 leading-relaxed">
                Covers all 10 AEiE syllabus chapters in mixed exam order, matching the official NEC
                exam format.
              </p>
            </div>
            <div className="font-mono-tech text-xs px-2.5 py-1 rounded bg-[var(--bg-subtle)] text-[var(--ink-primary)] shrink-0">
              {unseenRemaining} unseen left
            </div>
          </div>

          <label className="flex items-center gap-2.5 text-sm text-[var(--ink-primary)] cursor-pointer select-none">
            <input
              type="checkbox"
              checked={prioritizeUnseen}
              onChange={(e) => setPrioritizeUnseen(e.target.checked)}
              className="w-4 h-4 accent-[var(--accent-primary)] rounded"
            />
            <span>Prioritize questions I have not seen yet</span>
          </label>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
            <div className="p-4 rounded-lg border border-[var(--border-hairline)] bg-[var(--bg-canvas)]/50 space-y-3">
              <div>
                <div className="font-display font-bold text-base text-[var(--ink-primary)]">
                  Full NEC Mock (100 Qs)
                </div>
                <div className="font-mono-tech text-xs text-[var(--ink-muted)] mt-0.5">
                  120 min • 100 marks • Pass 50%
                </div>
              </div>
              <div className="flex gap-2">
                <button
                  onClick={() => onStartStratified(100, 'exam', prioritizeUnseen)}
                  disabled={loadingAction === 'stratified-mock'}
                  className="flex-1 inline-flex items-center justify-center gap-1.5 py-2 rounded-lg text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer disabled:opacity-50"
                >
                  <Timer className="w-3.5 h-3.5" />
                  {loadingAction === 'stratified-mock' ? 'Preparing...' : 'Start timed mock'}
                </button>
                <button
                  onClick={() => onStartStratified(100, 'practice', prioritizeUnseen)}
                  disabled={loadingAction === 'stratified-mock'}
                  className="px-3 py-2 rounded-lg text-xs font-semibold surface-panel text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
                >
                  Practice
                </button>
              </div>
            </div>

            <div className="p-4 rounded-lg border border-[var(--border-hairline)] bg-[var(--bg-canvas)]/50 space-y-3">
              <div>
                <div className="font-display font-bold text-base text-[var(--ink-primary)]">
                  Half Mock (50 Qs)
                </div>
                <div className="font-mono-tech text-xs text-[var(--ink-muted)] mt-0.5">
                  60 min • 50 marks • Pass 50%
                </div>
              </div>
              <div className="flex gap-2">
                <button
                  onClick={() => onStartStratified(50, 'exam', prioritizeUnseen)}
                  disabled={loadingAction === 'stratified-mock'}
                  className="flex-1 inline-flex items-center justify-center gap-1.5 py-2 rounded-lg text-xs font-semibold bg-[var(--ink-primary)] text-[var(--bg-surface)] hover:opacity-90 cursor-pointer disabled:opacity-50"
                >
                  <Shuffle className="w-3.5 h-3.5" />
                  Start 50-Q mock
                </button>
                <button
                  onClick={() => onStartStratified(50, 'practice', prioritizeUnseen)}
                  disabled={loadingAction === 'stratified-mock'}
                  className="px-3 py-2 rounded-lg text-xs font-semibold surface-panel text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
                >
                  Practice
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Single-Chapter Focused Drill */}
        <div className="lg:col-span-5 surface-panel rounded-lg p-6 space-y-4">
          <div className="flex items-center gap-2">
            <SlidersHorizontal className="w-4 h-4 text-[var(--accent-primary)]" />
            <h2 className="font-display text-lg font-bold text-[var(--ink-primary)]">
              Single-chapter drill
            </h2>
          </div>
          <p className="text-xs text-[var(--ink-muted)]">
            Focus on one chapter at a time with instant explanations or a short timer.
          </p>

          <div className="space-y-3">
            <div>
              <label className="block text-xs font-medium text-[var(--ink-muted)] mb-1">
                Select chapter
              </label>
              <select
                value={selectedChapter}
                onChange={(e) => setSelectedChapter(Number(e.target.value))}
                className="w-full px-3 py-2 rounded-lg text-sm bg-[var(--bg-canvas)] border border-[var(--border-hairline)] text-[var(--ink-primary)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-primary)]"
              >
                {chapters.map((ch) => {
                  const s = chapterStats[ch.id];
                  const pct =
                    s && s.attempted > 0 ? ` (${Math.round((s.correct / s.attempted) * 100)}%)` : '';
                  return (
                    <option key={ch.id} value={ch.id}>
                      Ch {ch.id}: {ch.shortTitle}
                      {pct}
                    </option>
                  );
                })}
              </select>
            </div>

            <div>
              <label className="block text-xs font-medium text-[var(--ink-muted)] mb-1">
                Number of questions
              </label>
              <div className="grid grid-cols-3 gap-2">
                {[25, 50, 100].map((n) => (
                  <button
                    key={n}
                    onClick={() => setDrillCount(n)}
                    className={`py-2 rounded-lg text-xs font-mono-tech font-semibold border transition-colors cursor-pointer ${
                      drillCount === n
                        ? 'border-[var(--accent-primary)] bg-[var(--accent-primary)]/10 text-[var(--accent-primary)]'
                        : 'border-[var(--border-hairline)] text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)]'
                    }`}
                  >
                    {n} Qs
                  </button>
                ))}
              </div>
            </div>

            <div className="flex gap-2 pt-1">
              <button
                onClick={() => onStartChapterDrill(selectedChapter, drillCount, 'practice')}
                disabled={loadingAction === 'chapter-drill'}
                className="flex-1 inline-flex items-center justify-center gap-1.5 py-2.5 rounded-lg text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer disabled:opacity-50"
              >
                <BookOpen className="w-3.5 h-3.5" />
                {loadingAction === 'chapter-drill' ? 'Loading...' : 'Practice chapter'}
              </button>
              <button
                onClick={() => onStartChapterDrill(selectedChapter, drillCount, 'exam')}
                disabled={loadingAction === 'chapter-drill'}
                className="px-4 py-2.5 rounded-lg text-xs font-semibold surface-panel text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
              >
                Timed
              </button>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}
