import { useEffect, useState } from 'react';
import {
  ArrowLeft,
  ArrowRight,
  Bookmark,
  CheckCircle2,
  Clock,
  Flag,
  Grid,
  Send,
  X,
  XCircle,
} from 'lucide-react';
import { ActiveSession, BookmarkedQuestionRecord } from '../types';

interface QuizRunnerProps {
  session: ActiveSession;
  bookmarks: Record<string, BookmarkedQuestionRecord>;
  onUpdateSession: (session: ActiveSession) => void;
  onToggleBookmark: (qIndex: number) => void;
  onRecordPracticeAnswer: (qIndex: number, isCorrect: boolean) => void;
  onSubmit: (session: ActiveSession) => void;
  onExit: () => void;
}

const OPTION_LABELS = ['A', 'B', 'C', 'D'];

function formatTime(sec: number): string {
  const s = Math.max(0, sec);
  const h = Math.floor(s / 3600);
  const m = Math.floor((s % 3600) / 60);
  const r = s % 60;
  if (h > 0) {
    return `${h}:${String(m).padStart(2, '0')}:${String(r).padStart(2, '0')}`;
  }
  return `${String(m).padStart(2, '0')}:${String(r).padStart(2, '0')}`;
}

export function QuizRunner({
  session,
  bookmarks,
  onUpdateSession,
  onToggleBookmark,
  onRecordPracticeAnswer,
  onSubmit,
  onExit,
}: QuizRunnerProps) {
  const [showPalette, setShowPalette] = useState(false);
  const [showSubmitConfirm, setShowSubmitConfirm] = useState(false);

  const { mode, questions, currentIndex, answers, flagged, remainingSeconds } = session;
  const currentQ = questions[currentIndex];
  const selectedOption = answers[currentIndex];
  const isAnswered = selectedOption !== undefined;
  const isFlagged = flagged.includes(currentIndex);

  const sourceInfo = session.sourceSetIds?.[currentIndex] ?? {
    setId: session.setId,
    setTitle: session.setTitle,
  };
  const bookmarkKey = `${sourceInfo.setId}:${currentQ.id}`;
  const isBookmarked = Boolean(bookmarks[bookmarkKey]);

  useEffect(() => {
    if (mode !== 'exam') return;
    if (remainingSeconds <= 0) {
      onSubmit(session);
      return;
    }
    const timer = window.setInterval(() => {
      onUpdateSession({
        ...session,
        remainingSeconds: Math.max(0, session.remainingSeconds - 1),
      });
    }, 1000);
    return () => window.clearInterval(timer);
  }, [mode, session, remainingSeconds, onUpdateSession, onSubmit]);

  const handleSelectOption = (optIndex: number) => {
    if (mode === 'practice' && isAnswered) return;

    const updated: ActiveSession = {
      ...session,
      answers: {
        ...session.answers,
        [currentIndex]: optIndex,
      },
    };
    onUpdateSession(updated);

    if (mode === 'practice') {
      onRecordPracticeAnswer(currentIndex, optIndex === currentQ.answer);
    }
  };

  const handleToggleFlag = () => {
    const nextFlagged = isFlagged
      ? flagged.filter((i) => i !== currentIndex)
      : [...flagged, currentIndex];
    onUpdateSession({ ...session, flagged: nextFlagged });
  };

  const goTo = (idx: number) => {
    if (idx < 0 || idx >= questions.length) return;
    onUpdateSession({ ...session, currentIndex: idx });
    setShowPalette(false);
  };

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (showSubmitConfirm) return;
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) return;
      const k = e.key.toLowerCase();
      if (k === '1' || k === 'a') handleSelectOption(0);
      else if (k === '2' || k === 'b') handleSelectOption(1);
      else if (k === '3' || k === 'c') handleSelectOption(2);
      else if (k === '4' || k === 'd') handleSelectOption(3);
      else if (e.key === 'ArrowRight' || k === 'n') goTo(currentIndex + 1);
      else if (e.key === 'ArrowLeft' || k === 'p') goTo(currentIndex - 1);
      else if (k === 'f') handleToggleFlag();
      else if (k === 's') onToggleBookmark(currentIndex);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  });

  const answeredCount = Object.keys(answers).length;
  const practiceCorrectCount =
    mode === 'practice'
      ? Object.entries(answers).filter(
          ([idx, ans]) => questions[Number(idx)]?.answer === ans
        ).length
      : 0;

  const timerTone =
    remainingSeconds <= 300
      ? 'border-[var(--accent-warn)] text-[var(--accent-warn)] bg-[var(--accent-warn)]/10'
      : 'border-[var(--border-hairline)] text-[var(--ink-primary)] bg-[var(--bg-subtle)]';

  return (
    <div className="min-h-screen bg-[var(--bg-canvas)]">
      {/* Top Exam Bar */}
      <header className="sticky top-0 z-30 border-b border-[var(--border-hairline)] bg-[var(--bg-surface)]">
        <div className="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <button
              onClick={onExit}
              className="p-2 rounded-lg border border-[var(--border-hairline)] text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer shrink-0"
              title="Pause & return to desk"
            >
              <ArrowLeft className="w-4 h-4" />
            </button>
            <div className="min-w-0">
              <div className="font-display font-bold text-sm sm:text-base text-[var(--ink-primary)] truncate">
                {session.setTitle}
              </div>
              <div className="text-xs text-[var(--ink-muted)] font-mono-tech">
                {answeredCount}/{questions.length} answered
                {mode === 'practice' && answeredCount > 0 && (
                  <span className="ml-2 text-[var(--accent-signal)] font-semibold">
                    {practiceCorrectCount} correct
                  </span>
                )}
              </div>
            </div>
          </div>

          <div className="flex items-center gap-2 shrink-0">
            {mode === 'exam' && (
              <div
                className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg border text-xs sm:text-sm font-mono-tech font-bold ${timerTone}`}
              >
                <Clock className="w-4 h-4" />
                {formatTime(remainingSeconds)}
              </div>
            )}

            <button
              onClick={() => setShowPalette(!showPalette)}
              className="lg:hidden inline-flex items-center gap-1.5 px-3 py-2 rounded-lg border border-[var(--border-hairline)] text-xs font-mono-tech font-semibold text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
            >
              <Grid className="w-3.5 h-3.5" />
              {currentIndex + 1}/{questions.length}
            </button>

            <button
              onClick={() => setShowSubmitConfirm(true)}
              className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs sm:text-sm font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer"
            >
              <Send className="w-3.5 h-3.5" />
              <span>{mode === 'exam' ? 'Submit exam' : 'Finish'}</span>
            </button>
          </div>
        </div>
      </header>

      <div className="max-w-6xl mx-auto px-4 py-6 grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
        {/* Question Sheet */}
        <div className="lg:col-span-8">
          <div className="surface-panel rounded-lg p-5 sm:p-8 space-y-6">
            <div className="flex items-center justify-between gap-2 pb-4 border-b border-[var(--border-hairline)]">
              <span className="font-mono-tech text-xs font-semibold text-[var(--ink-muted)]">
                Question {currentIndex + 1} of {questions.length}
              </span>
              <div className="flex items-center gap-1.5">
                <button
                  onClick={handleToggleFlag}
                  title="Flag for review (F)"
                  className={`inline-flex items-center gap-1 px-2.5 py-1.5 rounded-md text-xs font-medium transition-colors cursor-pointer ${
                    isFlagged
                      ? 'bg-[var(--accent-warn)]/15 text-[var(--accent-warn)]'
                      : 'text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)]'
                  }`}
                >
                  <Flag className="w-3.5 h-3.5" />
                  <span className="hidden sm:inline">{isFlagged ? 'Flagged' : 'Flag'}</span>
                </button>
                <button
                  onClick={() => onToggleBookmark(currentIndex)}
                  title="Bookmark question (S)"
                  className={`inline-flex items-center gap-1 px-2.5 py-1.5 rounded-md text-xs font-medium transition-colors cursor-pointer ${
                    isBookmarked
                      ? 'bg-[var(--accent-primary)]/15 text-[var(--accent-primary)]'
                      : 'text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)]'
                  }`}
                >
                  <Bookmark className={`w-3.5 h-3.5 ${isBookmarked ? 'fill-current' : ''}`} />
                  <span className="hidden sm:inline">{isBookmarked ? 'Saved' : 'Save'}</span>
                </button>
              </div>
            </div>

            <h2 className="text-base sm:text-lg font-semibold text-[var(--ink-primary)] leading-relaxed max-w-[66ch]">
              {currentQ.q}
            </h2>

            <div className="space-y-2.5">
              {currentQ.options.map((opt, idx) => {
                const isSelected = selectedOption === idx;
                const isCorrectOpt = currentQ.answer === idx;
                const reveal = mode === 'practice' && isAnswered;

                let cardStyle =
                  'border-[var(--border-hairline)] hover:border-[var(--accent-primary)] bg-[var(--bg-surface)]';
                let badgeStyle = 'bg-[var(--bg-subtle)] text-[var(--ink-muted)]';

                if (reveal) {
                  if (isCorrectOpt) {
                    cardStyle =
                      'border-[var(--accent-signal)] bg-[var(--accent-signal)]/10';
                    badgeStyle = 'bg-[var(--accent-signal)] text-white';
                  } else if (isSelected && !isCorrectOpt) {
                    cardStyle =
                      'border-[var(--accent-warn)] bg-[var(--accent-warn)]/10';
                    badgeStyle = 'bg-[var(--accent-warn)] text-white';
                  } else {
                    cardStyle = 'border-[var(--border-hairline)] opacity-55';
                  }
                } else if (isSelected) {
                  cardStyle =
                    'border-[var(--accent-primary)] bg-[var(--accent-primary)]/10';
                  badgeStyle = 'bg-[var(--accent-primary)] text-white';
                }

                return (
                  <button
                    key={idx}
                    onClick={() => handleSelectOption(idx)}
                    disabled={reveal}
                    className={`w-full text-left px-4 py-3.5 rounded-lg border transition-colors flex items-start gap-3.5 ${cardStyle} ${
                      reveal ? 'cursor-default' : 'cursor-pointer'
                    }`}
                  >
                    <span
                      className={`w-6 h-6 rounded text-xs font-mono-tech font-bold flex items-center justify-center shrink-0 mt-0.5 ${badgeStyle}`}
                    >
                      {OPTION_LABELS[idx]}
                    </span>
                    <span className="text-sm sm:text-base text-[var(--ink-primary)] flex-1 leading-snug pt-0.5">
                      {opt}
                    </span>
                    {reveal && isCorrectOpt && (
                      <CheckCircle2 className="w-5 h-5 text-[var(--accent-signal)] shrink-0 mt-0.5" />
                    )}
                    {reveal && isSelected && !isCorrectOpt && (
                      <XCircle className="w-5 h-5 text-[var(--accent-warn)] shrink-0 mt-0.5" />
                    )}
                  </button>
                );
              })}
            </div>

            {mode === 'practice' && isAnswered && (
              <div
                className={`p-4 rounded-lg border text-sm leading-relaxed ${
                  selectedOption === currentQ.answer
                    ? 'border-[var(--accent-signal)]/40 bg-[var(--accent-signal)]/10'
                    : 'border-[var(--accent-warn)]/40 bg-[var(--accent-warn)]/10'
                }`}
              >
                <div className="font-semibold text-[var(--ink-primary)] mb-1">
                  {selectedOption === currentQ.answer
                    ? 'Correct'
                    : `Incorrect — correct answer is ${OPTION_LABELS[currentQ.answer]}`}
                </div>
                <p className="text-xs sm:text-sm text-[var(--ink-primary)]/90">
                  {currentQ.explanation}
                </p>
              </div>
            )}

            <div className="flex items-center justify-between pt-4 border-t border-[var(--border-hairline)]">
              <button
                onClick={() => goTo(currentIndex - 1)}
                disabled={currentIndex === 0}
                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-xs sm:text-sm font-semibold border border-[var(--border-hairline)] text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] disabled:opacity-40 cursor-pointer disabled:cursor-not-allowed"
              >
                <ArrowLeft className="w-4 h-4" />
                Previous
              </button>

              <span className="text-[11px] text-[var(--ink-muted)] hidden sm:inline font-mono-tech">
                A-D answer  ←/→ move  F flag  S save
              </span>

              {currentIndex < questions.length - 1 ? (
                <button
                  onClick={() => goTo(currentIndex + 1)}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-xs sm:text-sm font-semibold bg-[var(--ink-primary)] text-[var(--bg-surface)] hover:opacity-90 cursor-pointer"
                >
                  Next
                  <ArrowRight className="w-4 h-4" />
                </button>
              ) : (
                <button
                  onClick={() => setShowSubmitConfirm(true)}
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-xs sm:text-sm font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer"
                >
                  {mode === 'exam' ? 'Submit exam' : 'View results'}
                  <Send className="w-4 h-4" />
                </button>
              )}
            </div>
          </div>
        </div>

        {/* Question Palette */}
        <aside
          className={`${
            showPalette
              ? 'fixed inset-0 z-40 bg-black/50 backdrop-blur-xs flex items-end sm:items-center justify-center p-4 lg:static lg:bg-transparent lg:backdrop-blur-none lg:p-0'
              : 'hidden lg:block'
          } lg:col-span-4`}
        >
          <div className="surface-panel rounded-lg p-5 w-full max-w-md lg:max-w-none max-h-[80vh] lg:max-h-[calc(100vh-6rem)] overflow-y-auto lg:sticky lg:top-22">
            <div className="flex items-center justify-between mb-3">
              <h3 className="font-display font-bold text-sm text-[var(--ink-primary)]">
                Question sheet
              </h3>
              <button
                onClick={() => setShowPalette(false)}
                className="lg:hidden p-1 rounded text-[var(--ink-muted)] hover:bg-[var(--bg-subtle)]"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="grid grid-cols-5 sm:grid-cols-10 lg:grid-cols-5 xl:grid-cols-6 gap-1.5">
              {questions.map((q, idx) => {
                const ans = answers[idx];
                const isCurr = idx === currentIndex;
                const flg = flagged.includes(idx);

                let cls =
                  'bg-[var(--bg-subtle)] text-[var(--ink-muted)] hover:text-[var(--ink-primary)]';
                if (mode === 'practice' && ans !== undefined) {
                  cls =
                    ans === q.answer
                      ? 'bg-[var(--accent-signal)] text-white'
                      : 'bg-[var(--accent-warn)] text-white';
                } else if (ans !== undefined) {
                  cls = 'bg-[var(--accent-primary)] text-white';
                }

                if (flg) cls += ' ring-2 ring-[var(--accent-warn)]';
                if (isCurr)
                  cls +=
                    ' ring-2 ring-offset-2 ring-[var(--ink-primary)] ring-offset-[var(--bg-surface)] font-bold';

                return (
                  <button
                    key={idx}
                    onClick={() => goTo(idx)}
                    className={`h-8 rounded text-xs font-mono-tech font-medium transition-colors cursor-pointer ${cls}`}
                  >
                    {idx + 1}
                  </button>
                );
              })}
            </div>

            <div className="flex flex-wrap gap-3 mt-4 pt-3 border-t border-[var(--border-hairline)] text-[11px] text-[var(--ink-muted)]">
              {mode === 'exam' ? (
                <>
                  <span className="flex items-center gap-1.5">
                    <span className="w-2.5 h-2.5 rounded-xs bg-[var(--accent-primary)] inline-block" />
                    Answered
                  </span>
                  <span className="flex items-center gap-1.5">
                    <span className="w-2.5 h-2.5 rounded-xs bg-[var(--bg-subtle)] border border-[var(--border-hairline)] inline-block" />
                    Unanswered
                  </span>
                </>
              ) : (
                <>
                  <span className="flex items-center gap-1.5">
                    <span className="w-2.5 h-2.5 rounded-xs bg-[var(--accent-signal)] inline-block" />
                    Correct
                  </span>
                  <span className="flex items-center gap-1.5">
                    <span className="w-2.5 h-2.5 rounded-xs bg-[var(--accent-warn)] inline-block" />
                    Wrong
                  </span>
                </>
              )}
              <span className="flex items-center gap-1.5">
                <span className="w-2.5 h-2.5 rounded-xs ring-2 ring-[var(--accent-warn)] inline-block" />
                Flagged
              </span>
            </div>
          </div>
        </aside>
      </div>

      {/* Submit Confirmation Modal */}
      {showSubmitConfirm && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/55 backdrop-blur-xs p-4">
          <div className="surface-panel rounded-lg p-6 max-w-md w-full space-y-4">
            <h3 className="font-display text-lg font-bold text-[var(--ink-primary)]">
              {mode === 'exam' ? 'Submit mock exam?' : 'Finish practice session?'}
            </h3>
            <div className="grid grid-cols-3 border border-[var(--border-hairline)] rounded-lg divide-x divide-[var(--border-hairline)] text-center">
              <div className="p-3">
                <div className="font-mono-tech text-xl font-bold text-[var(--accent-primary)]">
                  {answeredCount}
                </div>
                <div className="text-[11px] text-[var(--ink-muted)]">Answered</div>
              </div>
              <div className="p-3">
                <div className="font-mono-tech text-xl font-bold text-[var(--ink-primary)]">
                  {questions.length - answeredCount}
                </div>
                <div className="text-[11px] text-[var(--ink-muted)]">Unanswered</div>
              </div>
              <div className="p-3">
                <div className="font-mono-tech text-xl font-bold text-[var(--accent-warn)]">
                  {flagged.length}
                </div>
                <div className="text-[11px] text-[var(--ink-muted)]">Flagged</div>
              </div>
            </div>
            {questions.length - answeredCount > 0 && (
              <p className="text-xs text-[var(--ink-muted)]">
                There is no negative marking in the NEC exam — consider answering remaining
                questions before submitting.
              </p>
            )}
            <div className="flex gap-2 pt-1">
              <button
                onClick={() => setShowSubmitConfirm(false)}
                className="flex-1 py-2 rounded-lg text-xs font-semibold border border-[var(--border-hairline)] text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
              >
                Keep reviewing
              </button>
              <button
                onClick={() => {
                  setShowSubmitConfirm(false);
                  onSubmit(session);
                }}
                className="flex-1 py-2 rounded-lg text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-95 cursor-pointer"
              >
                Submit now
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
