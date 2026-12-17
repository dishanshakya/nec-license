import {
  ArrowRight,
  Bookmark,
  BookOpen,
  Clock,
  RotateCcw,
  Timer,
} from 'lucide-react';
import {
  ActiveSession,
  BookmarkedQuestionRecord,
  ChapterMeta,
  ChapterPerformance,
  ExamAttempt,
  NavTab,
  WrongQuestionRecord,
} from '../types';
import { ScoreCurveChart } from './ScoreCurveChart';

interface OverviewViewProps {
  totalQuestions: number;
  seenCount: number;
  studiedCount: number;
  attempts: ExamAttempt[];
  chapters: ChapterMeta[];
  chapterStats: Record<number, ChapterPerformance>;
  wrongQuestions: Record<string, WrongQuestionRecord>;
  bookmarks: Record<string, BookmarkedQuestionRecord>;
  activeSession: ActiveSession | null;
  loadingAction: string | null;
  onStartStratifiedMock: () => void;
  onPracticeChapter: (chapterId: number) => void;
  onStartWrongBank: () => void;
  onStartBookmarks: () => void;
  onResumeSession: () => void;
  onDiscardSession: () => void;
  onNavigate: (tab: NavTab) => void;
}

export function OverviewView({
  totalQuestions,
  seenCount,
  studiedCount,
  attempts,
  chapters,
  chapterStats,
  wrongQuestions,
  bookmarks,
  activeSession,
  loadingAction,
  onStartStratifiedMock,
  onPracticeChapter,
  onStartWrongBank,
  onStartBookmarks,
  onResumeSession,
  onDiscardSession,
  onNavigate,
}: OverviewViewProps) {
  const wrongCount = Object.keys(wrongQuestions).length;
  const bookmarkCount = Object.keys(bookmarks).length;

  const mockAttempts = attempts.filter((a) => a.mode === 'exam');
  const recentAttempts = attempts.slice(0, 5);
  const recentAvg =
    recentAttempts.length > 0
      ? Math.round(
          recentAttempts.reduce(
            (s, a) => s + (a.total > 0 ? (a.score / a.total) * 100 : 0),
            0
          ) / recentAttempts.length
        )
      : null;

  // Identify weakest attempted chapters (or first 3 unattempted if fresh)
  const rankedChapters = chapters
    .map((ch) => {
      const s = chapterStats[ch.id];
      const attempted = s?.attempted ?? 0;
      const pct = attempted > 0 ? Math.round((s.correct / attempted) * 100) : null;
      return { ch, attempted, pct };
    })
    .filter((item) => item.attempted > 0)
    .sort((a, b) => (a.pct ?? 100) - (b.pct ?? 100))
    .slice(0, 3);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8 space-y-8">
      {/* Unfinished session strip */}
      {activeSession && (
        <div className="surface-panel rounded-lg px-4 py-3.5 border-l-4 border-l-[var(--accent-warn)] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div className="flex items-start gap-3">
            <Clock className="w-4 h-4 text-[var(--accent-warn)] mt-0.5 shrink-0" />
            <div>
              <p className="text-sm font-semibold text-[var(--ink-primary)]">
                Unfinished {activeSession.mode === 'exam' ? 'mock exam' : 'practice'}:{' '}
                {activeSession.setTitle}
              </p>
              <p className="text-xs text-[var(--ink-muted)] mt-0.5">
                {Object.keys(activeSession.answers).length} of {activeSession.questions.length}{' '}
                questions answered.
              </p>
            </div>
          </div>
          <div className="flex items-center gap-2 shrink-0">
            <button
              onClick={onResumeSession}
              className="px-3.5 py-1.5 rounded-lg text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer"
            >
              Resume session
            </button>
            <button
              onClick={onDiscardSession}
              className="px-3 py-1.5 rounded-lg text-xs font-medium text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)] cursor-pointer"
            >
              Discard
            </button>
          </div>
        </div>
      )}

      {/* Editorial Technical Header & Primary Action */}
      <section className="flex flex-col lg:flex-row lg:items-end justify-between gap-6 pb-6 border-b border-[var(--border-hairline)]">
        <div className="space-y-2 max-w-2xl">
          <h1 className="font-display text-2xl sm:text-3xl font-bold text-[var(--ink-primary)] leading-tight">
            NEC Registration Exam Preparation
          </h1>
          <p className="text-sm text-[var(--ink-muted)] leading-relaxed max-w-[62ch]">
            Take full 100-question NEC mock exams, study the AEiE syllabus with worked examples,
            and track your weak chapters over time.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2.5 shrink-0">
          <button
            onClick={onStartStratifiedMock}
            disabled={loadingAction === 'stratified-mock'}
            className="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg text-sm font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 transition-opacity cursor-pointer disabled:opacity-50"
          >
            <Timer className="w-4 h-4" />
            {loadingAction === 'stratified-mock'
              ? 'Preparing mock...'
              : 'Start 100-Q mock exam'}
          </button>
          <button
            onClick={() => onNavigate('study')}
            className="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg text-sm font-semibold surface-panel text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] transition-colors cursor-pointer"
          >
            <BookOpen className="w-4 h-4 text-[var(--accent-primary)]" />
            Open study book
          </button>
        </div>
      </section>

      {/* Precision Telemetry Strip (No boxy cards, clean hairline dividers) */}
      <section className="grid grid-cols-2 md:grid-cols-4 border border-[var(--border-hairline)] rounded-lg bg-[var(--bg-surface)] divide-y md:divide-y-0 divide-x divide-[var(--border-hairline)]">
        <div className="p-4 sm:p-5">
          <div className="text-xs text-[var(--ink-muted)]">Recent 5-test average</div>
          <div className="font-mono-tech text-2xl font-bold mt-1 text-[var(--ink-primary)]">
            {recentAvg !== null ? (
              <span
                className={
                  recentAvg >= 50
                    ? 'text-[var(--accent-signal)]'
                    : 'text-[var(--accent-warn)]'
                }
              >
                {recentAvg}%
              </span>
            ) : (
              '—'
            )}
          </div>
          <div className="text-[11px] text-[var(--ink-muted)] mt-0.5">Pass mark is 50%</div>
        </div>

        <div className="p-4 sm:p-5">
          <div className="text-xs text-[var(--ink-muted)]">Question bank covered</div>
          <div className="font-mono-tech text-2xl font-bold mt-1 text-[var(--ink-primary)]">
            {seenCount}
            <span className="text-sm font-normal text-[var(--ink-muted)]">
              /{totalQuestions}
            </span>
          </div>
          <div className="text-[11px] text-[var(--ink-muted)] mt-0.5">
            {totalQuestions > 0 ? Math.round((seenCount / totalQuestions) * 100) : 0}% unique seen
          </div>
        </div>

        <div className="p-4 sm:p-5">
          <div className="text-xs text-[var(--ink-muted)]">Syllabus handbook</div>
          <div className="font-mono-tech text-2xl font-bold mt-1 text-[var(--ink-primary)]">
            {studiedCount}
            <span className="text-sm font-normal text-[var(--ink-muted)]">/60</span>
          </div>
          <div className="text-[11px] text-[var(--ink-muted)] mt-0.5">Subtopics marked studied</div>
        </div>

        <div className="p-4 sm:p-5">
          <div className="text-xs text-[var(--ink-muted)]">Mock exams completed</div>
          <div className="font-mono-tech text-2xl font-bold mt-1 text-[var(--ink-primary)]">
            {mockAttempts.length}
          </div>
          <div className="text-[11px] text-[var(--ink-muted)] mt-0.5">
            {mockAttempts.filter((a) => a.passed).length} passed
          </div>
        </div>
      </section>

      {/* Main Split Workspace: Score Curve + Focus Queue */}
      <section className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
        <div className="lg:col-span-7 surface-panel rounded-lg p-5 space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="font-display text-base font-semibold text-[var(--ink-primary)]">
                Score trajectory
              </h2>
              <p className="text-xs text-[var(--ink-muted)]">
                Accuracy across your recent mock exams and practice sessions
              </p>
            </div>
            <button
              onClick={() => onNavigate('analytics')}
              className="text-xs font-semibold text-[var(--accent-primary)] hover:underline cursor-pointer"
            >
              Full analytics
            </button>
          </div>
          <ScoreCurveChart attempts={attempts} height={225} />
        </div>

        <div className="lg:col-span-5 space-y-5">
          {/* Focus Drills */}
          <div className="surface-panel rounded-lg divide-y divide-[var(--border-hairline)]">
            <div className="px-5 py-3.5">
              <h2 className="font-display text-base font-semibold text-[var(--ink-primary)]">
                Focused review
              </h2>
            </div>

            <button
              onClick={onStartWrongBank}
              disabled={wrongCount === 0}
              className="w-full px-5 py-3.5 flex items-center justify-between text-left hover:bg-[var(--bg-subtle)]/70 transition-colors disabled:opacity-50 cursor-pointer disabled:cursor-not-allowed"
            >
              <div className="flex items-center gap-3">
                <RotateCcw className="w-4 h-4 text-[var(--accent-warn)] shrink-0" />
                <div>
                  <div className="text-sm font-medium text-[var(--ink-primary)]">
                    Retry missed questions
                  </div>
                  <div className="text-xs text-[var(--ink-muted)]">
                    {wrongCount === 0
                      ? 'None missed yet'
                      : `${wrongCount} questions waiting for correction`}
                  </div>
                </div>
              </div>
              <ArrowRight className="w-4 h-4 text-[var(--ink-muted)]" />
            </button>

            <button
              onClick={onStartBookmarks}
              disabled={bookmarkCount === 0}
              className="w-full px-5 py-3.5 flex items-center justify-between text-left hover:bg-[var(--bg-subtle)]/70 transition-colors disabled:opacity-50 cursor-pointer disabled:cursor-not-allowed"
            >
              <div className="flex items-center gap-3">
                <Bookmark className="w-4 h-4 text-[var(--accent-primary)] shrink-0" />
                <div>
                  <div className="text-sm font-medium text-[var(--ink-primary)]">
                    Saved bookmarks
                  </div>
                  <div className="text-xs text-[var(--ink-muted)]">
                    {bookmarkCount === 0
                      ? 'Save tricky questions while practicing'
                      : `${bookmarkCount} saved for quick revision`}
                  </div>
                </div>
              </div>
              <ArrowRight className="w-4 h-4 text-[var(--ink-muted)]" />
            </button>
          </div>

          {/* Weakest Chapters */}
          <div className="surface-panel rounded-lg p-5 space-y-3">
            <div className="flex items-center justify-between">
              <h2 className="font-display text-base font-semibold text-[var(--ink-primary)]">
                Chapters needing work
              </h2>
              <button
                onClick={() => onNavigate('mock')}
                className="text-xs font-semibold text-[var(--accent-primary)] hover:underline cursor-pointer"
              >
                All chapters
              </button>
            </div>

            {rankedChapters.length === 0 ? (
              <p className="text-xs text-[var(--ink-muted)] leading-relaxed">
                Complete your first mock exam or practice set to see which of the 10 AEiE chapters
                need extra attention.
              </p>
            ) : (
              <div className="space-y-2.5">
                {rankedChapters.map(({ ch, pct, attempted }) => (
                  <div
                    key={ch.id}
                    className="flex items-center justify-between gap-3 py-1.5"
                  >
                    <div className="min-w-0">
                      <div className="text-sm font-medium text-[var(--ink-primary)] truncate">
                        Ch {ch.id}: {ch.shortTitle}
                      </div>
                      <div className="text-xs text-[var(--ink-muted)] font-mono-tech">
                        {pct}% accuracy ({attempted} answered)
                      </div>
                    </div>
                    <button
                      onClick={() => onPracticeChapter(ch.id)}
                      className="px-3 py-1.5 rounded-md text-xs font-semibold bg-[var(--bg-subtle)] text-[var(--ink-primary)] hover:bg-[var(--accent-primary)] hover:text-white transition-colors cursor-pointer shrink-0"
                    >
                      Practice
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </section>
    </div>
  );
}
