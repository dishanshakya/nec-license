import katex from 'katex';
import { useMemo } from 'react';

interface MathTextProps {
  text: string;
  className?: string;
}

type Segment =
  | { type: 'text'; value: string }
  | { type: 'bold'; value: string }
  | { type: 'code'; value: string }
  | { type: 'inline'; value: string }
  | { type: 'display'; value: string };

function tokenizeMath(input: string): Segment[] {
  const segments: Segment[] = [];
  let i = 0;
  let buf = '';

  const flush = () => {
    if (buf) {
      segments.push({ type: 'text', value: buf });
      buf = '';
    }
  };

  while (i < input.length) {
    if (input[i] === '\\' && input[i + 1] === '$') {
      buf += '$';
      i += 2;
      continue;
    }

    if (input[i] === '$' && input[i + 1] === '$') {
      const end = input.indexOf('$$', i + 2);
      if (end !== -1) {
        flush();
        segments.push({ type: 'display', value: input.slice(i + 2, end).trim() });
        i = end + 2;
        continue;
      }
    }

    if (input[i] === '$') {
      const end = input.indexOf('$', i + 1);
      if (end !== -1) {
        flush();
        segments.push({ type: 'inline', value: input.slice(i + 1, end).trim() });
        i = end + 1;
        continue;
      }
    }

    if (input[i] === '`') {
      const end = input.indexOf('`', i + 1);
      if (end !== -1) {
        flush();
        segments.push({ type: 'code', value: input.slice(i + 1, end) });
        i = end + 1;
        continue;
      }
    }

    if (input[i] === '*' && input[i + 1] === '*') {
      const end = input.indexOf('**', i + 2);
      if (end !== -1 && end > i + 2) {
        flush();
        segments.push({ type: 'bold', value: input.slice(i + 2, end) });
        i = end + 2;
        continue;
      }
    }

    buf += input[i];
    i += 1;
  }

  flush();
  return segments;
}

export function MathText({ text, className = '' }: MathTextProps) {
  const segments = useMemo(() => tokenizeMath(text), [text]);

  return (
    <span className={className}>
      {segments.map((seg, idx) => {
        if (seg.type === 'text') {
          return <span key={idx}>{seg.value}</span>;
        }
        if (seg.type === 'bold') {
          return (
            <strong key={idx} className="font-semibold text-[var(--ink-primary)]">
              <MathText text={seg.value} />
            </strong>
          );
        }
        if (seg.type === 'code') {
          return (
            <code
              key={idx}
              className="font-mono-tech text-[0.88em] px-1.5 py-0.5 rounded bg-[var(--bg-subtle)] border border-[var(--border-hairline)] text-[var(--ink-primary)] break-words"
            >
              {seg.value}
            </code>
          );
        }
        const html = katex.renderToString(seg.value, {
          displayMode: seg.type === 'display',
          throwOnError: false,
          strict: false,
        });
        if (seg.type === 'display') {
          return (
            <span
              key={idx}
              className="katex-block block my-1.5"
              dangerouslySetInnerHTML={{ __html: html }}
            />
          );
        }
        return (
          <span
            key={idx}
            className="katex-inline align-baseline"
            dangerouslySetInnerHTML={{ __html: html }}
          />
        );
      })}
    </span>
  );
}
