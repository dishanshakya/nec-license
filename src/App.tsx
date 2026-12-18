import { useCallback, useEffect, useRef, useState } from 'react';
import { AnalyticsView } from './components/AnalyticsView';
import { ExamResult } from './components/ExamResult';
import { ImportSetModal } from './components/ImportSetModal';
import { MockExamBuilder } from './components/MockExamBuilder';
import { OverviewView } from './components/OverviewView';
import { PracticeSetsView } from './components/PracticeSetsView';
import { QuizRunner } from './components/QuizRunner';
import { TopNav } from './components/TopNav';
import { StudyHubView } from './components/StudyHubView';
import {
  getStudyPath,
  ParsedRoute,
  parsePathname,
  TAB_PATHS,
} from './router';
import {
  fetchBuiltInSet,
  fetchManifest,
  fetchSyllabus,
  loadAllQuestionPool,
  sampleStratifiedFromChapters,
} from './setLoader';
import {
  deleteCustomSet,
  exportProgressBackup,
  getActiveSession,
  getAttempts,
  getBookmarks,
  getChapterStats,
  getCustomSets,
  getSeenQuestionKeys,
  getStudiedSubtopics,
  getTheme,
  getWrongQuestions,
  importProgressBackup,
  markQuestionsSeen,
  recordChapterAnswer,
  recordWrongQuestion,
  removeWrongQuestion,
  saveActiveSession,
  saveAttempt,
  saveCustomSet,
  saveTheme,
  toggleBookmark,
  toggleStudiedSubtopic,
} from './storage';
import {
  ActiveSession,
  BookmarkedQuestionRecord,
  ChapterMeta,
  ChapterPerformance,
  ExamAttempt,
  NavTab,
  Question,
  QuestionSet,
  QuizMode,
  SetManifestEntry,
  StudyChapter,
  ThemeMode,
  WrongQuestionRecord,
} from './types';

type ScreenMode = 'workspace' | 'quiz' | 'result';

const DEFAULT_CHAPTERS: ChapterMeta[] = [
  { id: 1, code: 'AExE01', shortTitle: 'Basic Electrical & Electronics', title: 'Concept of Basic Electrical and Electronics Engineering' },
  { id: 2, code: 'AExE02', shortTitle: 'Digital Logic & Microprocessor', title: 'Digital Logic and Microprocessor' },
  { id: 3, code: 'ACtE03', shortTitle: 'C & C++ Programming', title: 'Programming Language and Its Applications' },
  { id: 4, code: 'ACtE04', shortTitle: 'Comp. Org. & Embedded', title: 'Computer Organization and Embedded System' },
  { id: 5, code: 'ACtE05', shortTitle: 'Networks & Security', title: 'Concept of Computer Network and Network Security System' },
  { id: 6, code: 'AEiE06', shortTitle: 'EM, Comm. & DSP', title: 'Electromagnetic and Communication System' },
  { id: 7, code: 'AEiE07', shortTitle: 'DSA, DBMS & OS', title: 'Data Structures, Database and Operating System' },
  { id: 8, code: 'AEiE08', shortTitle: 'TOC & Computer Graphics', title: 'Theory of Computation and Computer Graphics' },
  { id: 9, code: 'AEiE09', shortTitle: 'Telecom & Soft Switching', title: 'Telecommunication and Soft Switching' },
  { id: 10, code: 'AALL10', shortTitle: 'Project Mgmt & NEC Act', title: 'Project Planning, Design and Implementation' },
];

function shuffleArray<T>(arr: T[]): T[] {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

export function App() {
  const [theme, setTheme] = useState<ThemeMode>(getTheme);
  const [screen, setScreen] = useState<ScreenMode>('workspace');
  const [route, setRoute] = useState<ParsedRoute>(() => parsePathname(window.location.pathname));
  const activeTab = route.tab;
  const lastStudyPathRef = useRef<string | null>(
    window.location.pathname.startsWith('/study/') ? window.location.pathname : null
  );

  const [builtInSets, setBuiltInSets] = useState<SetManifestEntry[]>([]);
  const [chapters, setChapters] = useState<ChapterMeta[]>(DEFAULT_CHAPTERS);
  const [syllabus, setSyllabus] = useState<StudyChapter[]>([]);
  const [customSets, setCustomSets] = useState<QuestionSet[]>(getCustomSets);
  const [attempts, setAttempts] = useState<ExamAttempt[]>(getAttempts);
  const [chapterStats, setChapterStats] =
    useState<Record<number, ChapterPerformance>>(getChapterStats);
  const [seenKeys, setSeenKeys] = useState<string[]>(getSeenQuestionKeys);
  const [studiedSubtopics, setStudiedSubtopics] = useState<string[]>(getStudiedSubtopics);
  const [wrongQuestions, setWrongQuestions] =
    useState<Record<string, WrongQuestionRecord>>(getWrongQuestions);
  const [bookmarks, setBookmarks] =
    useState<Record<string, BookmarkedQuestionRecord>>(getBookmarks);

  const [activeSession, setActiveSession] = useState<ActiveSession | null>(getActiveSession);
  const [completedSession, setCompletedSession] = useState<{
    session: ActiveSession;
    attempt: ExamAttempt;
  } | null>(null);

  const [loadingAction, setLoadingAction] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [showImportModal, setShowImportModal] = useState(false);

  const navigateToPath = useCallback((path: string, replace = false) => {
    const normalized = path.startsWith('/') ? path : `/${path}`;
    if (normalized.startsWith('/study/')) {
      lastStudyPathRef.current = normalized;
    }
    if (window.location.pathname !== normalized) {
      if (replace) {
        window.history.replaceState(null, '', normalized);
      } else {
        window.history.pushState(null, '', normalized);
      }
    }
    setRoute(parsePathname(normalized));
  }, []);

  const navigateToTab = useCallback(
    (tab: NavTab) => {
      if (tab === 'study') {
        const target =
          lastStudyPathRef.current ??
          (syllabus[0]?.subtopics[0]
            ? getStudyPath(syllabus[0], syllabus[0].subtopics[0].id)
            : TAB_PATHS.study);
        navigateToPath(target);
      } else {
        navigateToPath(TAB_PATHS[tab]);
      }
      window.scrollTo({ top: 0, behavior: 'smooth' });
    },
    [navigateToPath, syllabus]
  );

  useEffect(() => {
    const onPopState = () => {
      const next = parsePathname(window.location.pathname);
      if (window.location.pathname.startsWith('/study/')) {
        lastStudyPathRef.current = window.location.pathname;
      }
      setRoute(next);
      setScreen('workspace');
    };
    window.addEventListener('popstate', onPopState);
    return () => window.removeEventListener('popstate', onPopState);
  }, []);

  useEffect(() => {
    const root = document.documentElement;
    root.classList.remove('theme-carbon', 'theme-pitch', 'theme-paper', 'dark');
    root.classList.add(`theme-${theme}`);
    if (theme !== 'paper') {
      root.classList.add('dark');
    }
    saveTheme(theme);
  }, [theme]);

  useEffect(() => {
    fetchManifest()
      .then((manifest) => {
        setBuiltInSets(manifest.sets);
        if (manifest.chapters && manifest.chapters.length > 0) {
          setChapters(manifest.chapters);
        }
      })
      .catch((err) => setNotice(err instanceof Error ? err.message : 'Failed to load sets.'));

    fetchSyllabus()
      .then(setSyllabus)
      .catch(() => {
        // Syllabus optional fallback
      });
  }, []);

  const totalQuestions =
    builtInSets.reduce((sum, s) => sum + s.questionCount, 0) +
    customSets.reduce((sum, s) => sum + s.questions.length, 0);

  const startSession = (
    setId: string,
    setTitle: string,
    questions: Question[],
    mode: QuizMode,
    sourceSetIds?: Record<number, { setId: string; setTitle: string }>
  ) => {
    const durationSeconds =
      mode === 'exam' ? Math.max(60, Math.round((questions.length / 100) * 7200)) : 0;
    const session: ActiveSession = {
      setId,
      setTitle,
      mode,
      questions,
      currentIndex: 0,
      answers: {},
      flagged: [],
      startedAt: Date.now(),
      durationSeconds,
      remainingSeconds: durationSeconds,
      sourceSetIds,
    };
    setActiveSession(session);
    saveActiveSession(session);
    setScreen('quiz');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleStartBuiltInSet = async (entry: SetManifestEntry, mode: QuizMode) => {
    setLoadingAction(entry.id);
    setNotice(null);
    try {
      const set = await fetchBuiltInSet(entry.file);
      startSession(set.id, set.title, set.questions, mode);
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Failed to load set.');
    } finally {
      setLoadingAction(null);
    }
  };

  const handleStartCustomSet = (set: QuestionSet, mode: QuizMode) => {
    startSession(set.id, set.title, set.questions, mode);
  };

  const handleStartStratifiedMock = async (
    count = 100,
    mode: QuizMode = 'exam',
    prioritizeUnseen = true
  ) => {
    setLoadingAction('stratified-mock');
    setNotice(null);
    try {
      const pool = await loadAllQuestionPool(builtInSets, customSets);
      const picked = sampleStratifiedFromChapters(
        pool,
        count,
        new Set(seenKeys),
        prioritizeUnseen
      );
      const sourceMap: Record<number, { setId: string; setTitle: string }> = {};
      const questions = picked.map((item, idx) => {
        sourceMap[idx] = { setId: item.setId, setTitle: item.setTitle };
        return item.q;
      });
      startSession(
        `stratified-${count}`,
        count === 100 ? 'NEC Full Mock Exam (100 Qs)' : `NEC Half Mock Exam (${count} Qs)`,
        questions,
        mode,
        sourceMap
      );
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Could not generate mock exam.');
    } finally {
      setLoadingAction(null);
    }
  };

  const handleStartChapterDrill = async (
    chapterId: number,
    count = 25,
    mode: QuizMode = 'practice'
  ) => {
    setLoadingAction('chapter-drill');
    setNotice(null);
    try {
      const pool = await loadAllQuestionPool(builtInSets, customSets);
      const bucket = shuffleArray(pool.filter((item) => item.q.chapter === chapterId));
      const picked = bucket.slice(0, Math.min(count, bucket.length));
      if (picked.length === 0) {
        setNotice(`No questions found for Chapter ${chapterId}.`);
        return;
      }
      const sourceMap: Record<number, { setId: string; setTitle: string }> = {};
      const questions = picked.map((item, idx) => {
        sourceMap[idx] = { setId: item.setId, setTitle: item.setTitle };
        return item.q;
      });
      const ch = chapters.find((c) => c.id === chapterId);
      startSession(
        `chapter-${chapterId}`,
        `Ch ${chapterId}: ${ch?.shortTitle ?? 'Chapter Drill'}`,
        questions,
        mode,
        sourceMap
      );
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Could not load chapter questions.');
    } finally {
      setLoadingAction(null);
    }
  };

  const handleStartWrongBank = () => {
    const records = Object.values(wrongQuestions);
    if (records.length === 0) return;
    const shuffled = shuffleArray(records);
    const sourceMap: Record<number, { setId: string; setTitle: string }> = {};
    const questions = shuffled.map((r, idx) => {
      sourceMap[idx] = { setId: r.setId, setTitle: r.setTitle };
      return r.question;
    });
    startSession('wrong-bank', 'Missed Questions Review', questions, 'practice', sourceMap);
  };

  const handleStartBookmarks = () => {
    const records = Object.values(bookmarks);
    if (records.length === 0) return;
    const sourceMap: Record<number, { setId: string; setTitle: string }> = {};
    const questions = records.map((r, idx) => {
      sourceMap[idx] = { setId: r.setId, setTitle: r.setTitle };
      return r.question;
    });
    startSession('bookmarks', 'Saved Bookmarks', questions, 'practice', sourceMap);
  };

  const handleUpdateSession = useCallback((updated: ActiveSession) => {
    setActiveSession(updated);
    saveActiveSession(updated);
  }, []);

  const handleToggleBookmarkInSession = useCallback(
    (session: ActiveSession, qIndex: number) => {
      const q = session.questions[qIndex];
      const src = session.sourceSetIds?.[qIndex] ?? {
        setId: session.setId,
        setTitle: session.setTitle,
      };
      setBookmarks(toggleBookmark(src.setId, src.setTitle, q));
    },
    []
  );

  const handleRecordPracticeAnswer = useCallback(
    (qIndex: number, isCorrect: boolean) => {
      if (!activeSession) return;
      const q = activeSession.questions[qIndex];
      const src = activeSession.sourceSetIds?.[qIndex] ?? {
        setId: activeSession.setId,
        setTitle: activeSession.setTitle,
      };
      const key = `${src.setId}:${q.id}`;
      setSeenKeys(markQuestionsSeen([key]));
      setChapterStats(recordChapterAnswer(q.chapter, isCorrect));
      if (isCorrect) {
        setWrongQuestions(removeWrongQuestion(key));
      } else {
        setWrongQuestions(recordWrongQuestion(src.setId, src.setTitle, q));
      }
    },
    [activeSession]
  );

  const handleSubmitSession = useCallback((session: ActiveSession) => {
    let score = 0;
    let answered = 0;
    let latestWrong = getWrongQuestions();
    let latestChapterStats = getChapterStats();
    const sessionChapterBreakdown: Record<number, ChapterPerformance> = {};
    const newlySeen: string[] = [];

    session.questions.forEach((q, idx) => {
      const ans = session.answers[idx];
      const src = session.sourceSetIds?.[idx] ?? {
        setId: session.setId,
        setTitle: session.setTitle,
      };
      const key = `${src.setId}:${q.id}`;

      if (q.chapter) {
        const cur = sessionChapterBreakdown[q.chapter] ?? { attempted: 0, correct: 0 };
        cur.attempted += 1;
        if (ans === q.answer) cur.correct += 1;
        sessionChapterBreakdown[q.chapter] = cur;
      }

      if (ans !== undefined) {
        answered++;
        newlySeen.push(key);
        const isCorrect = ans === q.answer;
        if (isCorrect) {
          score++;
          latestWrong = removeWrongQuestion(key);
        } else {
          latestWrong = recordWrongQuestion(src.setId, src.setTitle, q);
        }
        // In exam mode, chapter stats weren't recorded incrementally during the test
        if (session.mode === 'exam') {
          latestChapterStats = recordChapterAnswer(q.chapter, isCorrect);
        }
      }
    });

    setWrongQuestions(latestWrong);
    setChapterStats(latestChapterStats);
    if (newlySeen.length > 0) {
      setSeenKeys(markQuestionsSeen(newlySeen));
    }

    const total = session.questions.length;
    const elapsed =
      session.mode === 'exam'
        ? Math.max(1, session.durationSeconds - session.remainingSeconds)
        : Math.max(1, Math.round((Date.now() - session.startedAt) / 1000));

    const attempt: ExamAttempt = {
      id: `att-${Date.now()}`,
      setId: session.setId,
      setTitle: session.setTitle,
      mode: session.mode,
      score,
      total,
      answered,
      timeTakenSeconds: elapsed,
      passed: total > 0 && score / total >= 0.5,
      completedAt: Date.now(),
      chapterBreakdown: sessionChapterBreakdown,
    };

    setAttempts(saveAttempt(attempt));
    setCompletedSession({ session, attempt });
    setActiveSession(null);
    saveActiveSession(null);
    setScreen('result');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, []);

  const handleRetryWrongFromResult = () => {
    if (!completedSession) return;
    const { session } = completedSession;
    const missed: Array<{ q: Question; src: { setId: string; setTitle: string } }> = [];
    session.questions.forEach((q, idx) => {
      if (session.answers[idx] !== q.answer) {
        const src = session.sourceSetIds?.[idx] ?? {
          setId: session.setId,
          setTitle: session.setTitle,
        };
        missed.push({ q, src });
      }
    });
    if (missed.length === 0) return;
    const sourceMap: Record<number, { setId: string; setTitle: string }> = {};
    const questions = missed.map((m, idx) => {
      sourceMap[idx] = m.src;
      return m.q;
    });
    startSession(
      `${session.setId}-retry`,
      `Retry Missed — ${session.setTitle}`,
      questions,
      'practice',
      sourceMap
    );
  };

  const handleExportBackup = () => {
    const json = exportProgressBackup();
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `nec-aeie-progress-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
    setNotice('Progress backup downloaded.');
    setTimeout(() => setNotice(null), 3000);
  };

  const handleImportBackup = async (file: File) => {
    try {
      const text = await file.text();
      importProgressBackup(text);
      setAttempts(getAttempts());
      setWrongQuestions(getWrongQuestions());
      setBookmarks(getBookmarks());
      setChapterStats(getChapterStats());
      setSeenKeys(getSeenQuestionKeys());
      setStudiedSubtopics(getStudiedSubtopics());
      setCustomSets(getCustomSets());
      setNotice('Progress backup restored successfully.');
      setTimeout(() => setNotice(null), 3500);
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Could not restore backup.');
    }
  };

  // Full-screen focused exam/practice runner
  if (screen === 'quiz' && activeSession) {
    return (
      <QuizRunner
        session={activeSession}
        bookmarks={bookmarks}
        onUpdateSession={handleUpdateSession}
        onToggleBookmark={(idx) => handleToggleBookmarkInSession(activeSession, idx)}
        onRecordPracticeAnswer={handleRecordPracticeAnswer}
        onSubmit={handleSubmitSession}
        onExit={() => setScreen('workspace')}
      />
    );
  }

  // Post-exam review screen
  if (screen === 'result' && completedSession) {
    return (
      <div className="min-h-screen bg-[var(--bg-canvas)]">
        <ExamResult
          session={completedSession.session}
          attempt={completedSession.attempt}
          chapters={chapters}
          bookmarks={bookmarks}
          onToggleBookmark={(idx) =>
            handleToggleBookmarkInSession(completedSession.session, idx)
          }
          onRetryWrong={handleRetryWrongFromResult}
          onPracticeChapter={(chId) => handleStartChapterDrill(chId, 25, 'practice')}
          onGoHome={() => {
            setScreen('workspace');
            navigateToTab('overview');
          }}
        />
      </div>
    );
  }

  return (
    <div className="min-h-screen flex flex-col bg-[var(--bg-canvas)]">
      <TopNav
        activeTab={activeTab}
        onSelectTab={navigateToTab}
        theme={theme}
        onSelectTheme={setTheme}
        onOpenImport={() => setShowImportModal(true)}
        onExportBackup={handleExportBackup}
        onImportBackup={handleImportBackup}
        studiedCount={studiedSubtopics.length}
        wrongCount={Object.keys(wrongQuestions).length}
      />

      <main className="flex-1 min-w-0">
        {notice && (
          <div className="max-w-[1440px] mx-auto px-4 sm:px-6 lg:px-8 pt-4">
            <div className="surface-panel rounded-lg px-4 py-2.5 text-xs font-medium text-[var(--ink-primary)] border-l-4 border-l-[var(--accent-primary)] flex items-center justify-between">
              <span>{notice}</span>
              <button
                onClick={() => setNotice(null)}
                className="text-[var(--ink-muted)] hover:text-[var(--ink-primary)] cursor-pointer ml-4"
              >
                Dismiss
              </button>
            </div>
          </div>
        )}

        {activeTab === 'overview' && (
          <OverviewView
            totalQuestions={totalQuestions}
            seenCount={seenKeys.length}
            studiedCount={studiedSubtopics.length}
            attempts={attempts}
            chapters={chapters}
            chapterStats={chapterStats}
            wrongQuestions={wrongQuestions}
            bookmarks={bookmarks}
            activeSession={activeSession}
            loadingAction={loadingAction}
            onStartStratifiedMock={() => handleStartStratifiedMock(100, 'exam', true)}
            onPracticeChapter={(chId) => handleStartChapterDrill(chId, 25, 'practice')}
            onStartWrongBank={handleStartWrongBank}
            onStartBookmarks={handleStartBookmarks}
            onResumeSession={() => setScreen('quiz')}
            onDiscardSession={() => {
              setActiveSession(null);
              saveActiveSession(null);
            }}
            onNavigate={navigateToTab}
          />
        )}

        {activeTab === 'mock' && (
          <MockExamBuilder
            chapters={chapters}
            chapterStats={chapterStats}
            seenCount={seenKeys.length}
            totalQuestions={totalQuestions}
            loadingAction={loadingAction}
            onStartStratified={handleStartStratifiedMock}
            onStartChapterDrill={handleStartChapterDrill}
          />
        )}

        {activeTab === 'sets' && (
          <PracticeSetsView
            builtInSets={builtInSets}
            customSets={customSets}
            attempts={attempts}
            loadingSetId={loadingAction}
            onStartBuiltInSet={handleStartBuiltInSet}
            onStartCustomSet={handleStartCustomSet}
            onDeleteCustomSet={(id) => {
              if (!window.confirm('Delete this custom set from your browser?')) return;
              setCustomSets(deleteCustomSet(id));
            }}
            onOpenImport={() => setShowImportModal(true)}
          />
        )}

        {activeTab === 'study' && (
          <StudyHubView
            syllabus={syllabus}
            chapterSlug={route.chapterSlug}
            subtopicId={route.subtopicId}
            onNavigateStudy={navigateToPath}
            studiedSubtopics={studiedSubtopics}
            onToggleStudied={(id) => setStudiedSubtopics(toggleStudiedSubtopic(id))}
            onPracticeChapter={(chId) => handleStartChapterDrill(chId, 25, 'practice')}
          />
        )}

        {activeTab === 'analytics' && (
          <AnalyticsView
            attempts={attempts}
            chapters={chapters}
            chapterStats={chapterStats}
            seenCount={seenKeys.length}
            totalQuestions={totalQuestions}
            studiedCount={studiedSubtopics.length}
            onPracticeChapter={(chId) => handleStartChapterDrill(chId, 25, 'practice')}
            onExportBackup={handleExportBackup}
            onImportBackup={handleImportBackup}
          />
        )}
      </main>

      {showImportModal && (
        <ImportSetModal
          onClose={() => setShowImportModal(false)}
          onImportSuccess={(set) => {
            setCustomSets(saveCustomSet(set));
            setNotice(`Imported "${set.title}" (${set.questions.length} questions).`);
          }}
        />
      )}
    </div>
  );
}

export default App;
