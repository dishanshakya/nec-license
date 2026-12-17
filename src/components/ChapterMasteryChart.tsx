import { ChapterMeta, ChapterPerformance } from '../types';

interface ChapterMasteryChartProps {
  chapters: ChapterMeta[];
  stats: Record<number, ChapterPerformance>;
  onPracticeChapter?: (chapterId: number) => void;
  compact?: boolean;
}

export function ChapterMasteryChart({
  chapters,
  stats,
  onPracticeChapter,
  compact = false,
}: ChapterMasteryChartProps) {
  return (
    <div className="divide-y divide-[var(--border-hairline)]">
      {chapters.map((ch) => {
        const s = stats[ch.id];
        const attempted = s?.attempted ?? 0;
        const correct = s?.correct ?? 0;
        const pct = attempted > 0 ? Math.round((correct / attempted) * 100) : null;

        let barColor = 'bg-[var(--border-hairline)]';
        let pctColor = 'text-[var(--ink-muted)]';
        if (pct !== null) {
          if (pct >= 75) {
            barColor = 'bg-[var(--accent-signal)]';
            pctColor = 'text-[var(--accent-signal)]';
          } else if (pct >= 50) {
            barColor = 'bg-[var(--accent-primary)]';
            pctColor = 'text-[var(--accent-primary)]';
          } else {
            barColor = 'bg-[var(--accent-warn)]';
            pctColor = 'text-[var(--accent-warn)]';
          }
        }

        return (
          <div
            key={ch.id}
            className={`${compact ? 'py-2.5' : 'py-3'} flex flex-col sm:flex-row sm:items-center gap-2 sm:gap-4`}
          >
            <div className="sm:w-56 shrink-0 flex items-baseline gap-2 min-w-0">
              <span className="font-mono-tech text-xs text-[var(--ink-muted)] w-6 shrink-0">
                {String(ch.id).padStart(2, '0')}
              </span>
              <span className="text-sm font-medium text-[var(--ink-primary)] truncate">
                {ch.shortTitle}
              </span>
            </div>

            <div className="flex-1 flex items-center gap-3">
              <div className="flex-1 h-2 rounded-full bg-[var(--bg-subtle)] overflow-hidden relative">
                {/* 50% pass marker */}
                <div
                  className="absolute top-0 bottom-0 left-1/2 w-px bg-[var(--ink-muted)]/30 z-10"
                  title="50% pass threshold"
                />
                <div
                  className={`h-full rounded-full transition-all duration-300 ${barColor}`}
                  style={{ width: `${pct ?? 0}%` }}
                />
              </div>

              <div className="w-24 text-right font-mono-tech text-xs shrink-0">
                {pct !== null ? (
                  <>
                    <span className={`font-semibold ${pctColor}`}>{pct}%</span>
                    <span className="text-[var(--ink-muted)] ml-1">
                      ({correct}/{attempted})
                    </span>
                  </>
                ) : (
                  <span className="text-[var(--ink-muted)]">—</span>
                )}
              </div>

              {onPracticeChapter && (
                <button
                  onClick={() => onPracticeChapter(ch.id)}
                  className="px-2.5 py-1 rounded-md text-xs font-medium text-[var(--accent-primary)] hover:bg-[var(--accent-primary)]/10 transition-colors cursor-pointer shrink-0"
                >
                  Drill
                </button>
              )}
            </div>
          </div>
        );
      })}
    </div>
  );
}
