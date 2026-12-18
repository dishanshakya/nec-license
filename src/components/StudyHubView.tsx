import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import {
  AlertTriangle,
  ArrowLeft,
  ArrowRight,
  BookOpen,
  Check,
  ChevronDown,
  ChevronRight,
  Clock,
  Compass,
  Lightbulb,
  List,
  PanelLeftClose,
  PanelLeftOpen,
  Play,
  Search,
  Sparkles,
  X,
} from 'lucide-react';
import { getStudyPath, isPlainLeftClick, resolveStudyTarget } from '../router';
import { StudyChapter, StudySubtopic } from '../types';
import { MathText } from './MathText';
import { SyllabusDiagram } from './SyllabusDiagram';

interface StudyHubViewProps {
  syllabus: StudyChapter[];
  chapterSlug?: string;
  subtopicId?: string;
  onNavigateStudy: (path: string, replace?: boolean) => void;
  studiedSubtopics: string[];
  onToggleStudied: (subtopicId: string) => void;
  onPracticeChapter: (chapterId: number) => void;
}

const SUBTOPICS_WITH_DIAGRAMS = new Set([
  '1.1',
  '1.2',
  '1.4',
  '1.6',
  '2.2',
  '2.3',
  '4.1',
  '4.5',
  '5.1',
  '6.3',
  '6.4',
  '6.6',
  '7.1',
  '9.1',
]);

function estimateReadMinutes(sub: StudySubtopic): number {
  const parts: string[] = [
    sub.summary,
    sub.bigPicture ?? '',
    ...(sub.concept ?? []),
    sub.workedExample ?? '',
    ...(sub.commonMistakes ?? []),
    ...sub.keyPoints,
    ...sub.examTips,
  ];
  if (sub.sections) {
    for (const sec of sub.sections) {
      parts.push(sec.heading, ...sec.body, sec.analogy ?? '');
      if (sec.table) {
        parts.push(...sec.table.headers, ...sec.table.rows.flat());
      }
    }
  }
  if (sub.workedExamples) {
    for (const ex of sub.workedExamples) {
      parts.push(ex.title, ex.problem, ...ex.steps, ex.takeaway ?? '');
    }
  }
  const words = parts.join(' ').trim().split(/\s+/).filter(Boolean).length;
  return Math.max(2, Math.round(words / 185));
}

function getSearchableText(sub: StudySubtopic): string {
  const parts: string[] = [
    sub.id,
    sub.code,
    sub.title,
    sub.summary,
    sub.bigPicture ?? '',
    ...(sub.concept ?? []),
    sub.workedExample ?? '',
    ...(sub.commonMistakes ?? []),
    ...sub.keyPoints,
    ...sub.formulas,
    ...sub.examTips,
  ];
  if (sub.sections) {
    for (const sec of sub.sections) {
      parts.push(sec.heading, ...sec.body, sec.analogy ?? '');
      if (sec.table) {
        parts.push(sec.table.caption ?? '', ...sec.table.headers, ...sec.table.rows.flat());
      }
      if (sec.code) {
        parts.push(sec.code.caption ?? '', sec.code.snippet);
      }
    }
  }
  if (sub.workedExamples) {
    for (const ex of sub.workedExamples) {
      parts.push(ex.title, ex.problem, ...ex.steps, ex.takeaway ?? '');
    }
  }
  return parts.join(' ').toLowerCase();
}

export function StudyHubView({
  syllabus,
  chapterSlug,
  subtopicId,
  onNavigateStudy,
  studiedSubtopics,
  onToggleStudied,
  onPracticeChapter,
}: StudyHubViewProps) {
  const [expandedChapters, setExpandedChapters] = useState<Record<number, boolean>>({ 1: true });
  const [searchQuery, setSearchQuery] = useState('');
  const [showToc, setShowToc] = useState(true);
  const [mobileTocOpen, setMobileTocOpen] = useState(false);
  const articleTopRef = useRef<HTMLDivElement>(null);

  const studiedSet = useMemo(() => new Set(studiedSubtopics), [studiedSubtopics]);

  // Flat ordered list of all sections for Previous / Next book navigation
  const flatSections = useMemo(() => {
    const list: Array<{ chapter: StudyChapter; subtopic: StudySubtopic }> = [];
    for (const ch of syllabus) {
      for (const sub of ch.subtopics) {
        list.push({ chapter: ch, subtopic: sub });
      }
    }
    return list;
  }, [syllabus]);

  const resolvedTarget = useMemo(
    () => resolveStudyTarget(syllabus, chapterSlug, subtopicId),
    [syllabus, chapterSlug, subtopicId]
  );

  const currentIdx = useMemo(() => {
    if (!resolvedTarget) return 0;
    const idx = flatSections.findIndex((item) => item.subtopic.id === resolvedTarget.subtopic.id);
    return idx >= 0 ? idx : 0;
  }, [flatSections, resolvedTarget]);

  const currentItem = flatSections[currentIdx] ?? null;
  const prevItem = currentIdx > 0 ? flatSections[currentIdx - 1] : null;
  const nextItem =
    currentIdx >= 0 && currentIdx < flatSections.length - 1
      ? flatSections[currentIdx + 1]
      : null;

  // Keep URL canonical (e.g. /study or /study/<chapter> -> /study/<chapter-slug>/<subtopic-id>)
  useEffect(() => {
    if (!currentItem) return;
    const canonical = getStudyPath(currentItem.chapter, currentItem.subtopic.id);
    if (window.location.pathname !== canonical) {
      onNavigateStudy(canonical, true);
    }
  }, [currentItem, onNavigateStudy]);

  const navigateToSection = useCallback(
    (targetSubtopicId: string, chapterId: number) => {
      const ch = syllabus.find((c) => c.id === chapterId);
      if (ch) {
        onNavigateStudy(getStudyPath(ch, targetSubtopicId));
      }
      setExpandedChapters((prev) => ({ ...prev, [chapterId]: true }));
      setSearchQuery('');
      setMobileTocOpen(false);
      requestAnimationFrame(() => {
        articleTopRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    },
    [syllabus, onNavigateStudy]
  );

  useEffect(() => {
    if (currentItem) {
      setExpandedChapters((prev) =>
        prev[currentItem.chapter.id] ? prev : { ...prev, [currentItem.chapter.id]: true }
      );
    }
  }, [currentItem]);

  // Lock body scroll & handle Escape when mobile TOC drawer is open
  useEffect(() => {
    if (!mobileTocOpen) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setMobileTocOpen(false);
    };
    window.addEventListener('keydown', onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener('keydown', onKeyDown);
    };
  }, [mobileTocOpen]);

  // Touch swipe gestures for mobile TOC drawer (swipe right from left edge to open, swipe left to close)
  useEffect(() => {
    let startX = 0;
    let startY = 0;
    let tracking = false;

    const onTouchStart = (e: TouchEvent) => {
      if (window.innerWidth >= 1024 || e.touches.length !== 1) return;
      const t = e.touches[0];
      if (!mobileTocOpen && t.clientX > 36) return;
      startX = t.clientX;
      startY = t.clientY;
      tracking = true;
    };

    const onTouchEnd = (e: TouchEvent) => {
      if (!tracking || e.changedTouches.length !== 1) return;
      tracking = false;
      const t = e.changedTouches[0];
      const dx = t.clientX - startX;
      const dy = t.clientY - startY;
      if (Math.abs(dx) < 50 || Math.abs(dx) < Math.abs(dy) * 1.4) return;
      if (!mobileTocOpen && dx > 50) {
        setMobileTocOpen(true);
      } else if (mobileTocOpen && dx < -50) {
        setMobileTocOpen(false);
      }
    };

    window.addEventListener('touchstart', onTouchStart, { passive: true });
    window.addEventListener('touchend', onTouchEnd, { passive: true });
    return () => {
      window.removeEventListener('touchstart', onTouchStart);
      window.removeEventListener('touchend', onTouchEnd);
    };
  }, [mobileTocOpen]);

  const searchResults = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    if (!q) return null;
    const matches: Array<{
      chapter: StudyChapter;
      subtopic: StudySubtopic;
    }> = [];
    for (const ch of syllabus) {
      for (const sub of ch.subtopics) {
        if (getSearchableText(sub).includes(q)) {
          matches.push({ chapter: ch, subtopic: sub });
        }
      }
    }
    return matches;
  }, [syllabus, searchQuery]);

  if (syllabus.length === 0 || !currentItem) {
    return (
      <div className="max-w-[1440px] mx-auto px-4 sm:px-6 lg:px-8 py-12 text-sm text-[var(--ink-muted)]">
        Loading AEiE study book...
      </div>
    );
  }

  const totalSubtopics = flatSections.length;
  const studiedCount = studiedSubtopics.length;
  const progressPct = totalSubtopics > 0 ? Math.round((studiedCount / totalSubtopics) * 100) : 0;

  const tocList = (
    <nav className="divide-y divide-[var(--border-hairline)] overflow-y-auto flex-1">
      {syllabus.map((ch) => {
        const done = ch.subtopics.filter((s) => studiedSet.has(s.id)).length;
        const isExpanded = !!expandedChapters[ch.id];
        const isActiveChapter = currentItem.chapter.id === ch.id;
        const firstSub = ch.subtopics[0];

        return (
          <div key={ch.id}>
            <div
              className={`flex items-stretch transition-colors ${
                isActiveChapter
                  ? 'bg-[var(--accent-primary)]/10 text-[var(--accent-primary)]'
                  : 'hover:bg-[var(--bg-subtle)]/70 text-[var(--ink-primary)]'
              }`}
            >
              <button
                type="button"
                aria-label={isExpanded ? `Collapse Chapter ${ch.id}` : `Expand Chapter ${ch.id}`}
                aria-expanded={isExpanded}
                onClick={() =>
                  setExpandedChapters((prev) => ({ ...prev, [ch.id]: !prev[ch.id] }))
                }
                className="pl-3 pr-1.5 py-2.5 flex items-center justify-center shrink-0 opacity-75 hover:opacity-100 cursor-pointer"
              >
                {isExpanded ? (
                  <ChevronDown className="w-3.5 h-3.5" />
                ) : (
                  <ChevronRight className="w-3.5 h-3.5" />
                )}
              </button>

              <a
                href={firstSub ? getStudyPath(ch, firstSub.id) : getStudyPath(ch)}
                onClick={(e) => {
                  if (firstSub && isPlainLeftClick(e)) {
                    e.preventDefault();
                    navigateToSection(firstSub.id, ch.id);
                  }
                }}
                className="flex-1 min-w-0 pr-3.5 py-2.5 flex items-center justify-between gap-2 text-left cursor-pointer"
              >
                <div className="min-w-0 flex items-center gap-2">
                  <span className="font-mono-tech text-[11px] opacity-70 shrink-0">
                    {String(ch.id).padStart(2, '0')}
                  </span>
                  <span className="text-xs sm:text-sm font-medium truncate">
                    {ch.shortTitle}
                  </span>
                </div>
                <span
                  className={`font-mono-tech text-[11px] shrink-0 ${
                    done === ch.subtopics.length
                      ? 'text-[var(--accent-signal)] font-semibold'
                      : 'text-[var(--ink-muted)]'
                  }`}
                >
                  {done}/{ch.subtopics.length}
                </span>
              </a>
            </div>

            {isExpanded && (
              <div className="bg-[var(--bg-subtle)]/40 py-1">
                {ch.subtopics.map((sub) => {
                  const isCurrent = sub.id === currentItem.subtopic.id;
                  const isSubDone = studiedSet.has(sub.id);
                  return (
                    <a
                      key={sub.id}
                      href={getStudyPath(ch, sub.id)}
                      onClick={(e) => {
                        if (isPlainLeftClick(e)) {
                          e.preventDefault();
                          navigateToSection(sub.id, ch.id);
                        }
                      }}
                      aria-current={isCurrent ? 'page' : undefined}
                      className={`w-full text-left pl-8 pr-3.5 py-2 flex items-center justify-between gap-2 text-xs transition-colors cursor-pointer border-l-2 ${
                        isCurrent
                          ? 'border-l-[var(--accent-primary)] bg-[var(--accent-primary)]/12 text-[var(--ink-primary)] font-semibold'
                          : 'border-l-transparent text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)]/70'
                      }`}
                    >
                      <div className="min-w-0 flex items-baseline gap-2">
                        <span className="font-mono-tech text-[11px] opacity-75 shrink-0">
                          {sub.id}
                        </span>
                        <span className="truncate">{sub.title}</span>
                      </div>
                      {isSubDone && (
                        <Check className="w-3.5 h-3.5 text-[var(--accent-signal)] shrink-0" />
                      )}
                    </a>
                  );
                })}
              </div>
            )}
          </div>
        );
      })}
    </nav>
  );

  return (
    <div className="max-w-[1440px] mx-auto px-3 sm:px-6 lg:px-8 py-5 sm:py-8 space-y-6">
      {/* Top Book Header */}
      <header className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-5 border-b border-[var(--border-hairline)]">
        <div>
          <div className="inline-flex items-center gap-1.5 text-xs font-medium text-[var(--accent-primary)] mb-1">
            <BookOpen className="w-3.5 h-3.5" />
            NEC AEiE Interactive Textbook
          </div>
          <h1 className="font-display text-2xl sm:text-3xl font-bold text-[var(--ink-primary)]">
            AEiE Concept &amp; Intuition Book
          </h1>
          <p className="text-sm text-[var(--ink-muted)] mt-1">
            In-depth, intuition-first chapters covering all 10 subjects and 60 NEC subtopics — built to read like a concise engineering book, not short notes.
          </p>
        </div>

        <div className="flex items-center gap-2 w-full sm:w-auto">
          {searchResults === null && (
            <>
              <button
                onClick={() => setMobileTocOpen(true)}
                className="lg:hidden inline-flex items-center gap-1.5 px-3 py-2 rounded-lg text-xs font-semibold bg-[var(--bg-surface)] border border-[var(--border-hairline)] text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] transition-colors cursor-pointer shrink-0"
              >
                <List className="w-4 h-4 text-[var(--accent-primary)]" />
                Contents
              </button>

              <button
                onClick={() => setShowToc((v) => !v)}
                title={showToc ? 'Hide table of contents for distraction-free reading' : 'Show table of contents'}
                className="hidden lg:inline-flex items-center gap-1.5 px-3 py-2 rounded-lg text-xs font-medium bg-[var(--bg-surface)] border border-[var(--border-hairline)] text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] transition-colors cursor-pointer shrink-0"
              >
                {showToc ? (
                  <>
                    <PanelLeftClose className="w-4 h-4" />
                    Focus mode
                  </>
                ) : (
                  <>
                    <PanelLeftOpen className="w-4 h-4" />
                    Contents
                  </>
                )}
              </button>
            </>
          )}

          <div className="relative flex-1 sm:w-80">
            <Search className="w-4 h-4 text-[var(--ink-muted)] absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search concepts, analogies, formulas..."
              className="w-full pl-9 pr-3 py-2 rounded-lg text-sm bg-[var(--bg-surface)] border border-[var(--border-hairline)] text-[var(--ink-primary)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-primary)]"
            />
          </div>
        </div>
      </header>

      {/* Search Results View */}
      {searchResults !== null ? (
        <section className="space-y-4">
          <div className="flex items-center justify-between text-xs text-[var(--ink-muted)]">
            <span>
              Found <strong className="text-[var(--ink-primary)]">{searchResults.length}</strong>{' '}
              matching sections for &ldquo;{searchQuery}&rdquo;
            </span>
            <button
              onClick={() => setSearchQuery('')}
              className="text-[var(--accent-primary)] font-semibold hover:underline cursor-pointer"
            >
              Back to reading
            </button>
          </div>
          {searchResults.length === 0 ? (
            <div className="surface-panel rounded-lg p-8 text-center text-sm text-[var(--ink-muted)]">
              No book sections matched that term. Try a keyword like &ldquo;MOSFET&rdquo;, &ldquo;Thevenin&rdquo;, &ldquo;OSPF&rdquo;, &ldquo;2PL&rdquo;, or &ldquo;quorum&rdquo;.
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {searchResults.map(({ chapter, subtopic }) => {
                const isDone = studiedSet.has(subtopic.id);
                return (
                  <a
                    key={subtopic.id}
                    href={getStudyPath(chapter, subtopic.id)}
                    onClick={(e) => {
                      if (isPlainLeftClick(e)) {
                        e.preventDefault();
                        navigateToSection(subtopic.id, chapter.id);
                      }
                    }}
                    className="surface-panel rounded-lg p-5 text-left hover:border-[var(--accent-primary)]/50 transition-colors cursor-pointer space-y-2 block"
                  >
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-xs font-medium text-[var(--accent-primary)]">
                        Ch {chapter.id}: {chapter.shortTitle}
                      </span>
                      <span className="font-mono-tech text-[11px] text-[var(--ink-muted)]">
                        {isDone ? '✓ Studied' : `${estimateReadMinutes(subtopic)} min read`}
                      </span>
                    </div>
                    <div className="flex items-baseline gap-2">
                      <span className="font-mono-tech text-xs font-semibold text-[var(--ink-muted)]">
                        {subtopic.id}
                      </span>
                      <h3 className="font-display text-base font-bold text-[var(--ink-primary)]">
                        {subtopic.title}
                      </h3>
                    </div>
                    <p className="text-xs sm:text-sm text-[var(--ink-muted)] leading-relaxed line-clamp-2">
                      <MathText text={subtopic.summary} />
                    </p>
                  </a>
                );
              })}
            </div>
          )}
        </section>
      ) : (
        <>
          <div className="flex flex-col lg:flex-row gap-6 items-start">
            {/* Desktop Sticky Table of Contents */}
            {showToc && (
              <aside className="hidden lg:flex w-72 xl:w-80 shrink-0 surface-panel rounded-lg overflow-hidden sticky top-20 max-h-[calc(100vh-6.5rem)] flex-col">
                <div className="px-4 py-3 border-b border-[var(--border-hairline)] space-y-2 shrink-0">
                  <div className="flex items-center justify-between text-xs">
                    <span className="font-semibold text-[var(--ink-primary)]">Table of Contents</span>
                    <span className="font-mono-tech text-[var(--ink-muted)]">
                      {studiedCount}/{totalSubtopics} ({progressPct}%)
                    </span>
                  </div>
                  <div className="h-1.5 rounded-full bg-[var(--bg-subtle)] overflow-hidden">
                    <div
                      className="h-full bg-[var(--accent-signal)] transition-all duration-300"
                      style={{ width: `${progressPct}%` }}
                    />
                  </div>
                </div>
                {tocList}
              </aside>
            )}

            {/* Focused Book Reading Pane */}
            <div ref={articleTopRef} className="flex-1 min-w-0 w-full scroll-mt-24 pb-16 lg:pb-0">
              <BookSectionReader
                chapter={currentItem.chapter}
                subtopic={currentItem.subtopic}
                isStudied={studiedSet.has(currentItem.subtopic.id)}
                onToggleStudied={() => onToggleStudied(currentItem.subtopic.id)}
                onPracticeChapter={() => onPracticeChapter(currentItem.chapter.id)}
                prevItem={prevItem}
                nextItem={nextItem}
                onNavigate={navigateToSection}
                studiedSet={studiedSet}
              />
            </div>
          </div>

          {/* Mobile Floating Contents Button */}
          <button
            type="button"
            onClick={() => setMobileTocOpen(true)}
            aria-label="Open table of contents"
            className="lg:hidden fixed bottom-5 left-4 z-30 inline-flex items-center gap-2 px-3.5 py-2.5 rounded-full text-xs font-semibold bg-[var(--bg-surface)] text-[var(--ink-primary)] border border-[var(--border-hairline)] shadow-lg backdrop-blur-md active:scale-95 transition-transform cursor-pointer"
          >
            <List className="w-4 h-4 text-[var(--accent-primary)]" />
            <span>Contents</span>
            <span className="font-mono-tech text-[11px] text-[var(--ink-muted)]">
              {currentItem.subtopic.id}
            </span>
          </button>

          {/* Mobile Slide-Over Left Drawer */}
          <div
            aria-hidden={!mobileTocOpen}
            className={`lg:hidden fixed inset-0 z-50 transition-opacity duration-200 ${
              mobileTocOpen ? 'opacity-100 pointer-events-auto' : 'opacity-0 pointer-events-none'
            }`}
          >
            <div
              onClick={() => setMobileTocOpen(false)}
              className="absolute inset-0 bg-black/50 backdrop-blur-[1px]"
            />
            <aside
              role="dialog"
              aria-modal="true"
              aria-label="Table of Contents"
              className={`absolute inset-y-0 left-0 w-[85vw] max-w-sm bg-[var(--bg-surface)] border-r border-[var(--border-hairline)] shadow-2xl flex flex-col transition-transform duration-250 ease-out ${
                mobileTocOpen ? 'translate-x-0' : '-translate-x-full'
              }`}
            >
              <div className="px-4 py-3.5 border-b border-[var(--border-hairline)] space-y-2.5 shrink-0">
                <div className="flex items-center justify-between gap-2">
                  <div className="flex items-center gap-2">
                    <BookOpen className="w-4 h-4 text-[var(--accent-primary)]" />
                    <span className="text-sm font-semibold text-[var(--ink-primary)]">
                      Table of Contents
                    </span>
                  </div>
                  <div className="flex items-center gap-2">
                    <span className="font-mono-tech text-[11px] text-[var(--ink-muted)]">
                      {studiedCount}/{totalSubtopics} ({progressPct}%)
                    </span>
                    <button
                      type="button"
                      onClick={() => setMobileTocOpen(false)}
                      aria-label="Close table of contents"
                      className="p-1 rounded-md text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)] cursor-pointer"
                    >
                      <X className="w-4 h-4" />
                    </button>
                  </div>
                </div>
                <div className="h-1.5 rounded-full bg-[var(--bg-subtle)] overflow-hidden">
                  <div
                    className="h-full bg-[var(--accent-signal)] transition-all duration-300"
                    style={{ width: `${progressPct}%` }}
                  />
                </div>
                <p className="text-[11px] text-[var(--ink-muted)]">
                  Tap a chapter to jump in, or swipe left to close.
                </p>
              </div>
              {tocList}
            </aside>
          </div>
        </>
      )}
    </div>
  );
}

function BookSectionReader({
  chapter,
  subtopic,
  isStudied,
  onToggleStudied,
  onPracticeChapter,
  prevItem,
  nextItem,
  onNavigate,
  studiedSet,
}: {
  chapter: StudyChapter;
  subtopic: StudySubtopic;
  isStudied: boolean;
  onToggleStudied: () => void;
  onPracticeChapter: () => void;
  prevItem: { chapter: StudyChapter; subtopic: StudySubtopic } | null;
  nextItem: { chapter: StudyChapter; subtopic: StudySubtopic } | null;
  onNavigate: (subtopicId: string, chapterId: number) => void;
  studiedSet: Set<string>;
}) {
  const hasDiagram = SUBTOPICS_WITH_DIAGRAMS.has(subtopic.id);
  const readMinutes = useMemo(() => estimateReadMinutes(subtopic), [subtopic]);
  const hasBookSections = Array.isArray(subtopic.sections) && subtopic.sections.length > 0;
  const hasStructuredExamples =
    Array.isArray(subtopic.workedExamples) && subtopic.workedExamples.length > 0;

  // Insert diagram naturally after the first subsection (or at top if no book sections)
  const sectionsHaveDiagrams = hasBookSections && subtopic.sections!.some((s) => s.diagram);
  const diagramAfterIndex = hasBookSections ? Math.min(1, subtopic.sections!.length - 1) : -1;

  return (
    <div className="space-y-5">
      {/* Chapter Context Bar + Sibling Section Pills */}
      <div className="surface-panel rounded-lg p-4 sm:p-5 space-y-3.5">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div className="min-w-0">
            <div className="font-mono-tech text-xs text-[var(--ink-muted)]">
              Chapter {chapter.id} • {chapter.code}
            </div>
            <h2 className="font-display text-lg sm:text-xl font-bold text-[var(--ink-primary)] mt-0.5">
              {chapter.title}
            </h2>
          </div>
          <button
            onClick={onPracticeChapter}
            className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg text-xs font-semibold bg-[var(--accent-primary)] text-white hover:opacity-90 cursor-pointer shrink-0 self-start sm:self-auto"
          >
            <Play className="w-3.5 h-3.5" />
            Practice Ch {chapter.id}
          </button>
        </div>

        {chapter.intro && (
          <p className="text-xs sm:text-sm text-[var(--ink-muted)] leading-relaxed border-t border-[var(--border-hairline)] pt-3">
            <MathText text={chapter.intro} />
          </p>
        )}

        <div className="flex flex-wrap gap-1.5 pt-2.5 border-t border-[var(--border-hairline)]">
          {chapter.subtopics.map((s) => {
            const isActive = s.id === subtopic.id;
            const done = studiedSet.has(s.id);
            return (
              <a
                key={s.id}
                href={getStudyPath(chapter, s.id)}
                onClick={(e) => {
                  if (isPlainLeftClick(e)) {
                    e.preventDefault();
                    onNavigate(s.id, chapter.id);
                  }
                }}
                aria-current={isActive ? 'page' : undefined}
                className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-md text-xs font-medium border transition-colors cursor-pointer ${
                  isActive
                    ? 'border-[var(--accent-primary)] bg-[var(--accent-primary)]/15 text-[var(--accent-primary)] font-semibold'
                    : done
                      ? 'border-[var(--accent-signal)]/40 bg-[var(--accent-signal)]/10 text-[var(--accent-signal)]'
                      : 'border-[var(--border-hairline)] bg-[var(--bg-subtle)]/60 text-[var(--ink-muted)] hover:text-[var(--ink-primary)]'
                }`}
              >
                <span className="font-mono-tech text-[11px]">{s.id}</span>
                <span className="truncate max-w-[165px]">{s.title}</span>
              </a>
            );
          })}
        </div>
      </div>

      {/* Main Book Page */}
      <article className="surface-panel rounded-xl p-4 sm:p-8 lg:p-10 space-y-7 sm:space-y-8 min-w-0 max-w-full">
        {/* Section Title Header */}
        <header className="space-y-4 pb-6 border-b border-[var(--border-hairline)]">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-2.5 flex-wrap">
              <span className="font-mono-tech text-xs font-semibold px-2 py-0.5 rounded bg-[var(--accent-primary)]/12 text-[var(--accent-primary)]">
                Section {subtopic.id}
              </span>
              <span className="font-mono-tech text-xs text-[var(--ink-muted)]">
                {subtopic.code}
              </span>
              <span className="inline-flex items-center gap-1 text-xs text-[var(--ink-muted)]">
                <Clock className="w-3.5 h-3.5" />
                ~{readMinutes} min read
              </span>
            </div>

            <button
              onClick={onToggleStudied}
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold border transition-colors cursor-pointer shrink-0 ${
                isStudied
                  ? 'border-[var(--accent-signal)] bg-[var(--accent-signal)]/12 text-[var(--accent-signal)]'
                  : 'border-[var(--border-hairline)] text-[var(--ink-muted)] hover:text-[var(--ink-primary)] hover:bg-[var(--bg-subtle)]'
              }`}
            >
              <Check className="w-3.5 h-3.5" />
              {isStudied ? 'Studied' : 'Mark studied'}
            </button>
          </div>

          <div className="space-y-2">
            <h1 className="font-display text-2xl sm:text-3xl font-bold text-[var(--ink-primary)] leading-tight">
              {subtopic.title}
            </h1>
            <p className="text-sm sm:text-base text-[var(--ink-muted)] leading-relaxed max-w-3xl">
              <MathText text={subtopic.summary} />
            </p>
          </div>

          {/* In-Section Outline */}
          {hasBookSections && (
            <div className="pt-2 flex flex-wrap items-center gap-x-4 gap-y-1.5 text-xs text-[var(--ink-muted)]">
              <span className="font-semibold text-[var(--ink-primary)]">In this section:</span>
              {subtopic.sections!.map((sec, idx) => (
                <a
                  key={idx}
                  href={`#sec-${subtopic.id}-${idx}`}
                  className="hover:text-[var(--accent-primary)] transition-colors"
                >
                  {idx + 1}. {sec.heading}
                </a>
              ))}
              {hasStructuredExamples && (
                <a
                  href={`#examples-${subtopic.id}`}
                  className="hover:text-[var(--accent-primary)] transition-colors"
                >
                  Worked Examples
                </a>
              )}
              {subtopic.formulas.length > 0 && (
                <a
                  href={`#formulas-${subtopic.id}`}
                  className="hover:text-[var(--accent-primary)] transition-colors"
                >
                  Formula Sheet
                </a>
              )}
            </div>
          )}
        </header>

        {/* The Big Picture / Why This Exists */}
        {subtopic.bigPicture && (
          <section className="rounded-xl p-5 sm:p-6 bg-[var(--accent-primary)]/[0.06] border border-[var(--accent-primary)]/20 space-y-2.5">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[var(--accent-primary)]">
              <Compass className="w-4 h-4" />
              The Big Picture &amp; Intuition
            </div>
            <p className="text-[15px] sm:text-base text-[var(--ink-primary)] leading-[1.82] max-w-4xl">
              <MathText text={subtopic.bigPicture} />
            </p>
          </section>
        )}

        {/* Main Book Narrative Sections */}
        {hasBookSections ? (
          <div className="space-y-9">
            {subtopic.sections!.map((sec, idx) => (
              <div key={idx} className="space-y-5">
                <section
                  id={`sec-${subtopic.id}-${idx}`}
                  className="space-y-4 scroll-mt-24 max-w-4xl"
                >
                  <div className="flex items-baseline gap-2.5">
                    <span className="font-mono-tech text-xs font-bold text-[var(--accent-primary)]">
                      {subtopic.id}.{idx + 1}
                    </span>
                    <h2 className="font-display text-lg sm:text-xl font-bold text-[var(--ink-primary)]">
                      {sec.heading}
                    </h2>
                  </div>

                  {sec.diagram && (
                    <div className="max-w-3xl">
                      <SyllabusDiagram subtopicId={sec.diagram} />
                    </div>
                  )}

                  <div className="space-y-3.5">
                    {sec.body.map((para, pIdx) => (
                      <p
                        key={pIdx}
                        className="text-[15px] sm:text-[15.5px] text-[var(--ink-primary)]/92 leading-[1.82]"
                      >
                        <MathText text={para} />
                      </p>
                    ))}
                  </div>

                  {sec.analogy && (
                    <div className="rounded-lg p-4 sm:p-5 bg-[var(--bg-subtle)]/75 border-l-3 border-l-[var(--accent-primary)] border border-[var(--border-hairline)] space-y-1.5">
                      <div className="flex items-center gap-1.5 text-xs font-semibold text-[var(--accent-primary)]">
                        <Sparkles className="w-3.5 h-3.5" />
                        Mental Model / Analogy
                      </div>
                      <p className="text-sm sm:text-[15px] text-[var(--ink-primary)]/95 leading-[1.75]">
                        <MathText text={sec.analogy} />
                      </p>
                    </div>
                  )}

                  {sec.code && (
                    <div className="rounded-lg overflow-hidden border border-[var(--border-hairline)] bg-[var(--bg-canvas)]">
                      {(sec.code.caption || sec.code.language) && (
                        <div className="px-4 py-2 bg-[var(--bg-subtle)] border-b border-[var(--border-hairline)] flex items-center justify-between text-xs text-[var(--ink-muted)]">
                          <span>{sec.code.caption ?? 'Code / Pseudocode'}</span>
                          {sec.code.language && (
                            <span className="font-mono-tech uppercase text-[10px] tracking-wider">
                              {sec.code.language}
                            </span>
                          )}
                        </div>
                      )}
                      <pre className="p-4 overflow-x-auto text-xs sm:text-[13px] leading-relaxed text-[var(--ink-primary)] font-mono-tech">
                        <code>{sec.code.snippet}</code>
                      </pre>
                    </div>
                  )}

                  {sec.table && (
                    <div className="rounded-lg border border-[var(--border-hairline)] overflow-hidden">
                      {sec.table.caption && (
                        <div className="px-4 py-2 bg-[var(--bg-subtle)] border-b border-[var(--border-hairline)] text-xs font-semibold text-[var(--ink-muted)]">
                          <MathText text={sec.table.caption} />
                        </div>
                      )}
                      <div className="overflow-x-auto">
                        <table className="w-full text-left border-collapse text-xs sm:text-sm">
                          <thead>
                            <tr className="bg-[var(--bg-subtle)]/60 border-b border-[var(--border-hairline)]">
                              {sec.table.headers.map((h, hIdx) => (
                                <th
                                  key={hIdx}
                                  className="px-3.5 py-2.5 font-semibold text-[var(--ink-primary)] whitespace-nowrap"
                                >
                                  <MathText text={h} />
                                </th>
                              ))}
                            </tr>
                          </thead>
                          <tbody className="divide-y divide-[var(--border-hairline)]">
                            {sec.table.rows.map((row, rIdx) => (
                              <tr
                                key={rIdx}
                                className={rIdx % 2 === 1 ? 'bg-[var(--bg-subtle)]/30' : ''}
                              >
                                {row.map((cell, cIdx) => (
                                  <td
                                    key={cIdx}
                                    className={`px-3.5 py-2.5 leading-relaxed ${
                                      cIdx === 0
                                        ? 'font-medium text-[var(--ink-primary)]'
                                        : 'text-[var(--ink-primary)]/85'
                                    }`}
                                  >
                                    <MathText text={cell} />
                                  </td>
                                ))}
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    </div>
                  )}
                </section>

                {!sectionsHaveDiagrams && hasDiagram && idx === diagramAfterIndex && (
                  <div className="max-w-3xl pt-1">
                    <SyllabusDiagram subtopicId={subtopic.id} />
                  </div>
                )}
              </div>
            ))}
          </div>
        ) : (
          /* Fallback for any section not yet migrated to book sections */
          <div className="space-y-4 max-w-4xl">
            {subtopic.concept?.map((para, i) => (
              <p
                key={i}
                className="text-[15px] sm:text-[15.5px] text-[var(--ink-primary)]/92 leading-[1.82]"
              >
                <MathText text={para} />
              </p>
            ))}
            {hasDiagram && <SyllabusDiagram subtopicId={subtopic.id} />}
          </div>
        )}

        {/* Step-by-Step Worked Examples */}
        {hasStructuredExamples ? (
          <section
            id={`examples-${subtopic.id}`}
            className="space-y-4 pt-6 border-t border-[var(--border-hairline)] scroll-mt-24 max-w-4xl"
          >
            <h2 className="font-display text-lg sm:text-xl font-bold text-[var(--ink-primary)]">
              Worked Examples
            </h2>
            <div className="space-y-4">
              {subtopic.workedExamples!.map((ex, idx) => (
                <div
                  key={idx}
                  className="rounded-xl p-3.5 sm:p-5 bg-[var(--bg-subtle)]/55 border border-[var(--border-hairline)] space-y-3.5 min-w-0"
                >
                  <div className="flex items-baseline gap-2">
                    <span className="font-mono-tech text-xs font-bold text-[var(--accent-primary)]">
                      Example {idx + 1}
                    </span>
                    <h3 className="font-display text-base font-bold text-[var(--ink-primary)]">
                      {ex.title}
                    </h3>
                  </div>

                  <p className="text-sm sm:text-[15px] text-[var(--ink-primary)] leading-relaxed bg-[var(--bg-surface)] p-3.5 rounded-lg border border-[var(--border-hairline)]">
                    <strong className="text-[var(--ink-muted)] font-semibold mr-1.5">
                      Problem:
                    </strong>
                    <MathText text={ex.problem} />
                  </p>

                  <ol className="space-y-2.5 pl-1">
                    {ex.steps.map((step, sIdx) => (
                      <li
                        key={sIdx}
                        className="flex items-start gap-3 text-sm sm:text-[15px] text-[var(--ink-primary)]/92 leading-[1.7]"
                      >
                        <span className="font-mono-tech text-xs font-bold w-5 h-5 rounded-full bg-[var(--accent-primary)]/15 text-[var(--accent-primary)] flex items-center justify-center shrink-0 mt-1">
                          {sIdx + 1}
                        </span>
                        <span className="min-w-0">
                          <MathText text={step} />
                        </span>
                      </li>
                    ))}
                  </ol>

                  {ex.takeaway && (
                    <div className="pt-2 border-t border-[var(--border-hairline)] text-xs sm:text-sm text-[var(--ink-muted)] leading-relaxed">
                      <strong className="text-[var(--accent-primary)] font-semibold mr-1.5">
                        Intuition takeaway:
                      </strong>
                      <MathText text={ex.takeaway} />
                    </div>
                  )}
                </div>
              ))}
            </div>
          </section>
        ) : (
          subtopic.workedExample && (
            <div className="p-5 rounded-lg bg-[var(--bg-subtle)]/50 border-l-2 border-l-[var(--accent-primary)] border border-[var(--border-hairline)] space-y-1.5 max-w-4xl">
              <div className="text-xs font-semibold text-[var(--accent-primary)]">
                Worked example
              </div>
              <p className="text-sm sm:text-[15px] text-[var(--ink-primary)] leading-relaxed">
                <MathText text={subtopic.workedExample} />
              </p>
            </div>
          )
        )}

        {/* Common Misconceptions & Pitfalls */}
        {subtopic.commonMistakes && subtopic.commonMistakes.length > 0 && (
          <section className="rounded-xl p-5 bg-[var(--accent-warn)]/[0.06] border border-[var(--accent-warn)]/25 space-y-3 max-w-4xl">
            <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-[var(--accent-warn)]">
              <AlertTriangle className="w-4 h-4" />
              Common Pitfalls &amp; Misconceptions
            </div>
            <ul className="space-y-2.5 text-sm sm:text-[15px] text-[var(--ink-primary)]/92 leading-relaxed">
              {subtopic.commonMistakes.map((mistake, idx) => (
                <li key={idx} className="flex items-start gap-2.5">
                  <span className="text-[var(--accent-warn)] font-bold mt-0.5">•</span>
                  <span>
                    <MathText text={mistake} />
                  </span>
                </li>
              ))}
            </ul>
          </section>
        )}

        {/* Formula & Reference Sheet */}
        {subtopic.formulas.length > 0 && (
          <section
            id={`formulas-${subtopic.id}`}
            className="p-3.5 sm:p-5 rounded-xl bg-[var(--bg-subtle)]/80 border border-[var(--border-hairline)] space-y-3 scroll-mt-24 max-w-4xl min-w-0"
          >
            <div className="text-xs font-bold uppercase tracking-wider text-[var(--ink-muted)]">
              Key Formulas &amp; Standard Values
            </div>
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-2.5">
              {subtopic.formulas.map((f, i) => (
                <div
                  key={i}
                  className="px-3 sm:px-3.5 py-2.5 rounded-md bg-[var(--bg-surface)] border border-[var(--border-hairline)] text-sm text-[var(--ink-primary)] overflow-x-auto leading-relaxed min-w-0"
                >
                  <MathText text={f} />
                </div>
              ))}
            </div>
          </section>
        )}

        {/* End-of-Section Revision Summary & NEC Exam Traps */}
        <section className="pt-6 border-t border-[var(--border-hairline)] space-y-4 max-w-4xl">
          <div className="text-xs font-bold uppercase tracking-wider text-[var(--ink-muted)]">
            Section Summary &amp; NEC Exam Check
          </div>

          <ul className="space-y-2 text-sm text-[var(--ink-primary)]/90 leading-relaxed list-disc pl-5 marker:text-[var(--accent-primary)]">
            {subtopic.keyPoints.map((pt, i) => (
              <li key={i}>
                <MathText text={pt} />
              </li>
            ))}
          </ul>

          {subtopic.examTips.length > 0 && (
            <div className="flex items-start gap-2.5 p-4 rounded-lg bg-[var(--accent-primary)]/[0.07] border border-[var(--accent-primary)]/25 text-xs sm:text-sm text-[var(--ink-primary)]">
              <Lightbulb className="w-4 h-4 text-[var(--accent-primary)] shrink-0 mt-0.5" />
              <div className="space-y-1.5">
                {subtopic.examTips.map((tip, i) => (
                  <p key={i} className="leading-relaxed">
                    <MathText text={tip} />
                  </p>
                ))}
              </div>
            </div>
          )}
        </section>

        {/* Bottom Book Navigation & Studied Toggle */}
        <footer className="pt-6 border-t border-[var(--border-hairline)] flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-3">
          {prevItem ? (
            <a
              href={getStudyPath(prevItem.chapter, prevItem.subtopic.id)}
              onClick={(e) => {
                if (isPlainLeftClick(e)) {
                  e.preventDefault();
                  onNavigate(prevItem.subtopic.id, prevItem.chapter.id);
                }
              }}
              className="flex items-center gap-2.5 px-4 py-2.5 rounded-lg border border-[var(--border-hairline)] bg-[var(--bg-subtle)]/50 hover:bg-[var(--bg-subtle)] text-left transition-colors cursor-pointer"
            >
              <ArrowLeft className="w-4 h-4 text-[var(--ink-muted)] shrink-0" />
              <div className="min-w-0">
                <div className="text-[11px] text-[var(--ink-muted)]">Previous section</div>
                <div className="text-xs sm:text-sm font-semibold text-[var(--ink-primary)] truncate max-w-[220px]">
                  {prevItem.subtopic.id} {prevItem.subtopic.title}
                </div>
              </div>
            </a>
          ) : (
            <div />
          )}

          <button
            onClick={onToggleStudied}
            className={`inline-flex items-center justify-center gap-1.5 px-4 py-2.5 rounded-lg text-xs font-semibold border transition-colors cursor-pointer ${
              isStudied
                ? 'border-[var(--accent-signal)] bg-[var(--accent-signal)]/15 text-[var(--accent-signal)]'
                : 'border-[var(--accent-primary)]/40 bg-[var(--accent-primary)]/10 text-[var(--accent-primary)] hover:bg-[var(--accent-primary)]/20'
            }`}
          >
            <Check className="w-4 h-4" />
            {isStudied ? 'Marked as studied' : 'Mark section studied'}
          </button>

          {nextItem ? (
            <a
              href={getStudyPath(nextItem.chapter, nextItem.subtopic.id)}
              onClick={(e) => {
                if (isPlainLeftClick(e)) {
                  e.preventDefault();
                  onNavigate(nextItem.subtopic.id, nextItem.chapter.id);
                }
              }}
              className="flex items-center justify-end gap-2.5 px-4 py-2.5 rounded-lg border border-[var(--border-hairline)] bg-[var(--bg-subtle)]/50 hover:bg-[var(--bg-subtle)] text-right transition-colors cursor-pointer"
            >
              <div className="min-w-0">
                <div className="text-[11px] text-[var(--ink-muted)]">Next section</div>
                <div className="text-xs sm:text-sm font-semibold text-[var(--ink-primary)] truncate max-w-[220px]">
                  {nextItem.subtopic.id} {nextItem.subtopic.title}
                </div>
              </div>
              <ArrowRight className="w-4 h-4 text-[var(--ink-muted)] shrink-0" />
            </a>
          ) : (
            <div />
          )}
        </footer>
      </article>
    </div>
  );
}
