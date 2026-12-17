import { useState } from 'react';
import { ExamAttempt } from '../types';

interface ScoreCurveChartProps {
  attempts: ExamAttempt[];
  height?: number;
}

export function ScoreCurveChart({ attempts, height = 220 }: ScoreCurveChartProps) {
  const [hoveredIdx, setHoveredIdx] = useState<number | null>(null);

  // Chronological order (oldest -> newest), up to last 20 attempts
  const points = [...attempts]
    .slice(0, 20)
    .reverse()
    .map((a, idx) => ({
      idx,
      pct: a.total > 0 ? Math.round((a.score / a.total) * 100) : 0,
      score: a.score,
      total: a.total,
      title: a.setTitle,
      mode: a.mode,
      date: new Date(a.completedAt).toLocaleDateString(undefined, {
        month: 'short',
        day: 'numeric',
      }),
    }));

  if (points.length === 0) {
    return (
      <div
        style={{ minHeight: height }}
        className="flex flex-col items-center justify-center text-center px-6 py-8 border border-dashed border-[var(--border-hairline)] rounded-lg bg-[var(--bg-canvas)]/50"
      >
        <p className="text-sm font-medium text-[var(--ink-primary)]">
          No completed sessions yet
        </p>
        <p className="text-xs text-[var(--ink-muted)] mt-1 max-w-xs">
          Finish a mock exam or practice set to plot your score curve against the 50% NEC pass mark.
        </p>
      </div>
    );
  }

  const width = 640;
  const padL = 38;
  const padR = 18;
  const padT = 18;
  const padB = 30;
  const plotW = width - padL - padR;
  const plotH = height - padT - padB;

  const getX = (i: number) =>
    points.length === 1 ? padL + plotW / 2 : padL + (i / (points.length - 1)) * plotW;
  const getY = (pct: number) => padT + ((100 - pct) / 100) * plotH;

  const linePath = points
    .map((p, i) => `${i === 0 ? 'M' : 'L'} ${getX(i).toFixed(1)} ${getY(p.pct).toFixed(1)}`)
    .join(' ');

  const areaPath =
    points.length > 1
      ? `${linePath} L ${getX(points.length - 1).toFixed(1)} ${(padT + plotH).toFixed(1)} L ${getX(0).toFixed(1)} ${(padT + plotH).toFixed(1)} Z`
      : '';

  const passY = getY(50);
  const activePoint = hoveredIdx !== null ? points[hoveredIdx] : points[points.length - 1];

  return (
    <div className="space-y-2.5">
      <div className="flex flex-wrap items-baseline justify-between gap-2 text-xs">
        <div className="text-[var(--ink-muted)]">
          {hoveredIdx !== null ? 'Selected session' : 'Latest session'}:{' '}
          <span className="font-semibold text-[var(--ink-primary)]">{activePoint.title}</span>{' '}
          <span className="text-[var(--ink-muted)]">({activePoint.date})</span>
        </div>
        <div className="font-mono-tech font-semibold text-sm">
          <span
            className={
              activePoint.pct >= 50
                ? 'text-[var(--accent-signal)]'
                : 'text-[var(--accent-warn)]'
            }
          >
            {activePoint.pct}%
          </span>{' '}
          <span className="text-xs text-[var(--ink-muted)] font-normal">
            ({activePoint.score}/{activePoint.total})
          </span>
        </div>
      </div>

      <div className="w-full overflow-hidden">
        <svg
          viewBox={`0 0 ${width} ${height}`}
          className="w-full h-auto block select-none"
          role="img"
          aria-label="Score progression curve"
        >
          <defs>
            <linearGradient id="scoreAreaGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="var(--accent-primary)" stopOpacity="0.22" />
              <stop offset="100%" stopColor="var(--accent-primary)" stopOpacity="0.01" />
            </linearGradient>
          </defs>

          {/* Horizontal Grid */}
          {[0, 25, 50, 75, 100].map((val) => {
            const y = getY(val);
            const isPass = val === 50;
            return (
              <g key={val}>
                <line
                  x1={padL}
                  x2={width - padR}
                  y1={y}
                  y2={y}
                  stroke={isPass ? 'var(--accent-signal)' : 'var(--border-hairline)'}
                  strokeWidth={isPass ? 1.25 : 1}
                  strokeDasharray={isPass ? '5 4' : undefined}
                  opacity={isPass ? 0.85 : 0.8}
                />
                <text
                  x={padL - 8}
                  y={y + 3.5}
                  textAnchor="end"
                  fontSize="10"
                  fill={isPass ? 'var(--accent-signal)' : 'var(--ink-muted)'}
                  className="font-mono-tech"
                >
                  {val}%
                </text>
              </g>
            );
          })}

          {/* Pass mark annotation */}
          <text
            x={width - padR}
            y={passY - 5}
            textAnchor="end"
            fontSize="10"
            fill="var(--accent-signal)"
            fontWeight="600"
          >
            NEC pass mark (50%)
          </text>

          {/* Area fill */}
          {areaPath && <path d={areaPath} fill="url(#scoreAreaGrad)" />}

          {/* Trend Line */}
          {points.length > 1 && (
            <path
              d={linePath}
              fill="none"
              stroke="var(--accent-primary)"
              strokeWidth="2.25"
              strokeLinejoin="round"
              strokeLinecap="round"
            />
          )}

          {/* Points */}
          {points.map((p, i) => {
            const x = getX(i);
            const y = getY(p.pct);
            const isActive =
              hoveredIdx === i || (hoveredIdx === null && i === points.length - 1);
            const dotColor =
              p.pct >= 50 ? 'var(--accent-signal)' : 'var(--accent-warn)';

            return (
              <g
                key={i}
                onMouseEnter={() => setHoveredIdx(i)}
                onMouseLeave={() => setHoveredIdx(null)}
                className="cursor-pointer"
              >
                <circle cx={x} cy={y} r={12} fill="transparent" />
                <circle
                  cx={x}
                  cy={y}
                  r={isActive ? 5.5 : 3.8}
                  fill="var(--bg-surface)"
                  stroke={dotColor}
                  strokeWidth={isActive ? 2.5 : 2}
                />
                {(points.length <= 8 || i === 0 || i === points.length - 1 || i % 3 === 0) && (
                  <text
                    x={x}
                    y={height - 8}
                    textAnchor="middle"
                    fontSize="10"
                    fill="var(--ink-muted)"
                    className="font-mono-tech"
                  >
                    #{i + 1}
                  </text>
                )}
              </g>
            );
          })}
        </svg>
      </div>
    </div>
  );
}
