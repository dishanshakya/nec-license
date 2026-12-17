import React from 'react';
import { Download, Upload } from 'lucide-react';
import { ChapterMeta, ChapterPerformance, ExamAttempt } from '../types';
import { ChapterMasteryChart } from './ChapterMasteryChart';
import { ScoreCurveChart } from './ScoreCurveChart';

interface AnalyticsViewProps {
  attempts: ExamAttempt[];
  chapters: ChapterMeta[];
  chapterStats: Record<number, ChapterPerformance>;
  seenCount: number;
  totalQuestions: number;
  studiedCount: number;
  onPracticeChapter: (chapterId: number) => void;
  onExportBackup: () => void;
  onImportBackup: (file: File) => void;
}

export function AnalyticsView({
  attempts,
  chapters,
  chapterStats,
  seenCount,
  totalQuestions,
  studiedCount,
  onPracticeChapter,
  onExportBackup,
  onImportBackup,
}: AnalyticsViewProps) {
  const totalAttemptedAnswers = Object.values(chapterStats).reduce(
    (s, c) => s + c.attempted,
    0
  );
  const totalCorrectAnswers = Object.values(chapterStats).reduce(
    (s, c) => s + c.correct,
    0
  );
  const overallAccuracy =
    totalAttemptedAnswers > 0
      ? Math.round((totalCorrectAnswers / totalAttemptedAnswers) * 100)
      : null;

  const handleFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const f = e.target.files?.[0];
    if (f) onImportBackup(f);
    e.target.value = '';
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8 space-y-7">
      <header className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-5 border-b border-[var(--border-hairline)]">
        <div>
          <h1 className="font-display text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
            Performance &amp; Progress
          </h1>
          <p className="text-sm text-[var(--ink-muted)] mt-1">
            Track your score progression, chapter accuracy, and exam readiness.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <button
            onClick={onExportBackup}
            className="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg text-xs font-semibold surface-panel text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
          >
            <Download className="w-3.5 h-3.5" />
            Export backup
          </button>
          <label className="inline-flex items-center gap-1.5 px-3 py-2 rounded-lg text-xs font-semibold surface-panel text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer">
            <Upload className="w-3.5 h-3.5" />
            Restore backup
            <input type="file" accept=".json,application/json" onChange={handleFile} className="hidden" />
          </label>
        </div>
      </header>

      {/* Summary Strip */}
      <section className="grid grid-cols-2 md:grid-cols-4 border border-[var(--border-hairline)] rounded-lg bg-[var(--bg-surface)] divide-y md:divide-y-0 divide-x divide-[var(--border-hairline)]">
        <div className="p-4">
          <div className="text-xs text-[var(--ink-muted)]">Overall accuracy</div>
          <div className="font-mono-tech text-2xl font-bold mt-1 text-[var(--ink-primary)]">
            {overallAccuracy !== null ? `${overallAccuracy}%` : '—'}
          </div>
          <div className="text-[11px] text-[var(--ink-muted)]">
            {totalCorrectAnswers}/{totalAttemptedAnswers} answers
          </div>
        </div>
        <div className="p-4">
          <div className="text-xs text-[var(--ink-muted)]">Unique questions seen</div>
          <div className="font-mono-tech text-2xl font-bold mt-1 text-[var(--ink-primary)]">
            {seenCount}
            <span className="text-sm font-normal text-[var(--ink-muted)]">/{totalQuestions}</span>
          </div>
          <div className="text-[11px] text-[var(--ink-muted)]">Across all sets &amp; mocks</div>
        </div>
        <div className="p-4">
          <div className="text-xs text-[var(--ink-muted)]">Sessions completed</div>
          <div className="font-mono-tech text-2xl font-bold mt-1 text-[var(--ink-primary)]">
            {attempts.length}
          </div>
          <div className="text-[11px] text-[var(--ink-muted)]">
            {attempts.filter((a) => a.passed).length} passed (≥50%)
          </div>
        </div>
        <div className="p-4">
          <div className="text-xs text-[var(--ink-muted)]">Syllabus studied</div>
          <div className="font-mono-tech text-2xl font-bold mt-1 text-[var(--ink-primary)]">
            {Math.round((studiedCount / 60) * 100)}%
          </div>
          <div className="text-[11px] text-[var(--ink-muted)]">{studiedCount} of 60 subtopics</div>
        </div>
      </section>

      {/* Score Progression Curve */}
      <section className="surface-panel rounded-lg p-5 space-y-3">
        <div>
          <h2 className="font-display text-base font-bold text-[var(--ink-primary)]">
            Score curve over time
          </h2>
          <p className="text-xs text-[var(--ink-muted)]">
            Hover any point to inspect session score against the 50% NEC passing line.
          </p>
        </div>
        <ScoreCurveChart attempts={attempts} height={240} />
      </section>

      {/* 10-Chapter Mastery */}
      <section className="surface-panel rounded-lg p-5 space-y-2">
        <div className="pb-2">
          <h2 className="font-display text-base font-bold text-[var(--ink-primary)]">
            Chapter-by-chapter mastery
          </h2>
          <p className="text-xs text-[var(--ink-muted)]">
            Click Drill on any chapter below 50% to practice more questions from that topic.
          </p>
        </div>
        <ChapterMasteryChart
          chapters={chapters}
          stats={chapterStats}
          onPracticeChapter={onPracticeChapter}
        />
      </section>

      {/* Session History Table */}
      {attempts.length > 0 && (
        <section className="surface-panel rounded-lg overflow-hidden">
          <div className="px-5 py-3.5 border-b border-[var(--border-hairline)]">
            <h2 className="font-display text-base font-bold text-[var(--ink-primary)]">
              Session history
            </h2>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs sm:text-sm">
              <thead className="bg-[var(--bg-subtle)]/60 text-[var(--ink-muted)]">
                <tr>
                  <th className="px-5 py-2.5 font-semibold">Session</th>
                  <th className="px-5 py-2.5 font-semibold">Mode</th>
                  <th className="px-5 py-2.5 font-semibold">Score</th>
                  <th className="px-5 py-2.5 font-semibold">Outcome</th>
                  <th className="px-5 py-2.5 font-semibold">Date</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[var(--border-hairline)]">
                {attempts.slice(0, 25).map((a) => {
                  const pct = a.total > 0 ? Math.round((a.score / a.total) * 100) : 0;
                  return (
                    <tr key={a.id} className="hover:bg-[var(--bg-subtle)]/40">
                      <td className="px-5 py-3 font-medium text-[var(--ink-primary)]">
                        {a.setTitle}
                      </td>
                      <td className="px-5 py-3 text-[var(--ink-muted)]">
                        {a.mode === 'exam' ? 'Timed mock' : 'Practice'}
                      </td>
                      <td className="px-5 py-3 font-mono-tech font-semibold text-[var(--ink-primary)]">
                        {a.score}/{a.total} ({pct}%)
                      </td>
                      <td className="px-5 py-3">
                        <span
                          className={`font-semibold text-xs ${
                            a.passed
                              ? 'text-[var(--accent-signal)]'
                              : 'text-[var(--accent-warn)]'
                          }`}
                        >
                          {a.passed ? 'Pass' : 'Below 50%'}
                        </span>
                      </td>
                      <td className="px-5 py-3 text-[var(--ink-muted)]">
                        {new Date(a.completedAt).toLocaleDateString()}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </section>
      )}
    </div>
  );
}
