import { useState } from 'react';
import {
  ArrowLeft,
  Bookmark,
  CheckCircle2,
  Clock,
  RotateCcw,
  XCircle,
} from 'lucide-react';
import {
  ActiveSession,
  BookmarkedQuestionRecord,
  ChapterMeta,
  ExamAttempt,
} from '../types';
import { ChapterMasteryChart } from './ChapterMasteryChart';

interface ExamResultProps {
  session: ActiveSession;
  attempt: ExamAttempt;
  chapters: ChapterMeta[];
  bookmarks: Record<string, BookmarkedQuestionRecord>;
  onToggleBookmark: (qIndex: number) => void;
  onRetryWrong: () => void;
  onPracticeChapter: (chapterId: number) => void;
  onGoHome: () => void;
}

type Filter = 'all' | 'wrong' | 'correct' | 'unanswered' | 'flagged';
const OPTION_LABELS = ['A', 'B', 'C', 'D'];

function formatDuration(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${m}m ${s}s`;
}

export function ExamResult({
  session,
  attempt,
  chapters,
  bookmarks,
  onToggleBookmark,
  onRetryWrong,
  onPracticeChapter,
  onGoHome,
}: ExamResultProps) {
  const [filter, setFilter] = useState<Filter>('wrong');
  const pct = attempt.total > 0 ? Math.round((attempt.score / attempt.total) * 100) : 0;

  const wrongIndices = session.questions
    .map((q, idx) => ({ q, idx, ans: session.answers[idx] }))
    .filter(({ q, ans }) => ans !== undefined && ans !== q.answer);

  const unansweredIndices = session.questions
    .map((_, idx) => idx)
    .filter((idx) => session.answers[idx] === undefined);

  const filteredQuestions = session.questions
    .map((q, idx) => ({ q, idx, ans: session.answers[idx] }))
    .filter(({ q, idx, ans }) => {
      if (filter === 'wrong') return ans !== q.answer;
      if (filter === 'correct') return ans === q.answer;
      if (filter === 'unanswered') return ans === undefined;
      if (filter === 'flagged') return session.flagged.includes(idx);
      return true;
    });

  const hasChapterBreakdown =
    attempt.chapterBreakdown && Object.keys(attempt.chapterBreakdown).length > 0;

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 py-6 sm:py-8 space-y-7">
      <button
        onClick={onGoHome}
        className="inline-flex items-center gap-1.5 text-sm font-medium text-[var(--ink-muted)] hover:text-[var(--ink-primary)] cursor-pointer"
      >
        <ArrowLeft className="w-4 h-4" />
        Back to overview
      </button>

      {/* Score Summary Panel */}
      <section
        className={`surface-panel rounded-lg p-6 sm:p-7 border-l-4 ${
          attempt.passed
            ? 'border-l-[var(--accent-signal)]'
            : 'border-l-[var(--accent-warn)]'
        }`}
      >
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-6">
          <div className="space-y-1">
            <div
              className={`text-xs font-semibold ${
                attempt.passed
                  ? 'text-[var(--accent-signal)]'
                  : 'text-[var(--accent-warn)]'
              }`}
            >
              {attempt.passed
                ? 'Passed NEC threshold (50% or higher)'
                : 'Below NEC pass mark (50% required)'}
            </div>
            <h1 className="font-display text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
              {attempt.setTitle}
            </h1>
            <p className="text-xs text-[var(--ink-muted)] flex items-center gap-2">
              <span>{attempt.mode === 'exam' ? 'Timed mock exam' : 'Practice session'}</span>
              <span className="inline-flex items-center gap-1 font-mono-tech">
                <Clock className="w-3.5 h-3.5" /> {formatDuration(attempt.timeTakenSeconds)}
              </span>
            </p>
          </div>

          <div className="sm:text-right">
            <div
              className={`font-mono-tech text-4xl sm:text-5xl font-bold ${
                attempt.passed
                  ? 'text-[var(--accent-signal)]'
                  : 'text-[var(--accent-warn)]'
              }`}
            >
              {pct}%
            </div>
            <div className="font-mono-tech text-xs text-[var(--ink-muted)] mt-0.5">
              {attempt.score} / {attempt.total} marks
            </div>
          </div>
        </div>

        <div className="grid grid-cols-3 border-t border-[var(--border-hairline)] mt-5 pt-4 text-center">
          <div>
            <div className="font-mono-tech text-lg font-bold text-[var(--accent-signal)]">
              {attempt.score}
            </div>
            <div className="text-xs text-[var(--ink-muted)]">Correct</div>
          </div>
          <div>
            <div className="font-mono-tech text-lg font-bold text-[var(--accent-warn)]">
              {wrongIndices.length}
            </div>
            <div className="text-xs text-[var(--ink-muted)]">Wrong</div>
          </div>
          <div>
            <div className="font-mono-tech text-lg font-bold text-[var(--ink-muted)]">
              {unansweredIndices.length}
            </div>
            <div className="text-xs text-[var(--ink-muted)]">Unanswered</div>
          </div>
        </div>
      </section>

      {/* Per-Chapter Breakdown (revealed ONLY after submitting!) */}
      {hasChapterBreakdown && attempt.chapterBreakdown && (
        <section className="surface-panel rounded-lg p-5 space-y-2">
          <div>
            <h2 className="font-display text-base font-bold text-[var(--ink-primary)]">
              Chapter breakdown for this session
            </h2>
            <p className="text-xs text-[var(--ink-muted)]">
              See which syllabus chapters cost you marks and drill them directly.
            </p>
          </div>
          <ChapterMasteryChart
            chapters={chapters.filter((c) => attempt.chapterBreakdown?.[c.id])}
            stats={attempt.chapterBreakdown}
            onPracticeChapter={onPracticeChapter}
            compact
          />
        </section>
      )}

      {/* Review Filter Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap gap-1.5">
          {(
            [
              { id: 'wrong', label: `Wrong & missed (${attempt.total - attempt.score})` },
              { id: 'all', label: `All (${attempt.total})` },
              { id: 'correct', label: `Correct (${attempt.score})` },
              { id: 'unanswered', label: `Unanswered (${unansweredIndices.length})` },
              { id: 'flagged', label: `Flagged (${session.flagged.length})` },
            ] as const
          ).map((tab) => (
            <button
              key={tab.id}
              onClick={() => setFilter(tab.id)}
              className={`px-3 py-1.5 rounded-md text-xs font-semibold transition-colors cursor-pointer ${
                filter === tab.id
                  ? 'bg-[var(--accent-primary)] text-white'
                  : 'surface-panel text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>

        {attempt.total - attempt.score > 0 && (
          <button
            onClick={onRetryWrong}
            className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-[var(--accent-warn)] text-white hover:opacity-95 cursor-pointer"
          >
            <RotateCcw className="w-3.5 h-3.5" />
            Retry missed questions
          </button>
        )}
      </div>

      {/* Answer Review List */}
      <section className="space-y-3.5">
        {filteredQuestions.length === 0 ? (
          <div className="surface-panel rounded-lg p-8 text-center text-sm text-[var(--ink-muted)]">
            No questions match this filter.
          </div>
        ) : (
          filteredQuestions.map(({ q, idx, ans }) => {
            const isCorrect = ans === q.answer;
            const sourceInfo = session.sourceSetIds?.[idx] ?? {
              setId: session.setId,
              setTitle: session.setTitle,
            };
            const isBookmarked = Boolean(bookmarks[`${sourceInfo.setId}:${q.id}`]);

            return (
              <div key={idx} className="surface-panel rounded-lg p-5 space-y-3">
                <div className="flex items-center justify-between gap-2">
                  <div className="flex items-center gap-2.5">
                    <span className="font-mono-tech text-xs font-bold text-[var(--ink-muted)]">
                      Q{idx + 1}
                    </span>
                    {isCorrect ? (
                      <span className="inline-flex items-center gap-1 text-xs font-semibold text-[var(--accent-signal)]">
                        <CheckCircle2 className="w-3.5 h-3.5" /> Correct
                      </span>
                    ) : ans === undefined ? (
                      <span className="text-xs font-semibold text-[var(--ink-muted)]">
                        Unanswered
                      </span>
                    ) : (
                      <span className="inline-flex items-center gap-1 text-xs font-semibold text-[var(--accent-warn)]">
                        <XCircle className="w-3.5 h-3.5" /> Wrong
                      </span>
                    )}
                    {q.chapter && (
                      <span className="font-mono-tech text-[11px] text-[var(--ink-muted)]">
                        Ch {q.chapter}
                      </span>
                    )}
                  </div>
                  <button
                    onClick={() => onToggleBookmark(idx)}
                    className={`p-1.5 rounded cursor-pointer ${
                      isBookmarked
                        ? 'text-[var(--accent-primary)] bg-[var(--accent-primary)]/10'
                        : 'text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)]'
                    }`}
                  >
                    <Bookmark className={`w-4 h-4 ${isBookmarked ? 'fill-current' : ''}`} />
                  </button>
                </div>

                <p className="font-semibold text-sm sm:text-base text-[var(--ink-primary)] leading-snug">
                  {q.q}
                </p>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                  {q.options.map((opt, oIdx) => {
                    const isRight = oIdx === q.answer;
                    const isPicked = oIdx === ans;
                    let cls = 'border-[var(--border-hairline)] text-[var(--ink-muted)]';
                    if (isRight) {
                      cls =
                        'border-[var(--accent-signal)] bg-[var(--accent-signal)]/10 text-[var(--ink-primary)] font-medium';
                    } else if (isPicked) {
                      cls =
                        'border-[var(--accent-warn)] bg-[var(--accent-warn)]/10 text-[var(--ink-primary)]';
                    }
                    return (
                      <div
                        key={oIdx}
                        className={`px-3 py-2 rounded-md border text-xs sm:text-sm flex items-start gap-2 ${cls}`}
                      >
                        <span className="font-mono-tech font-bold">{OPTION_LABELS[oIdx]}.</span>
                        <span>{opt}</span>
                      </div>
                    );
                  })}
                </div>

                <p className="text-xs sm:text-sm text-[var(--ink-muted)] leading-relaxed pt-1">
                  <strong className="text-[var(--ink-primary)]">Explanation: </strong>
                  {q.explanation}
                </p>
              </div>
            );
          })
        )}
      </section>
    </div>
  );
}
