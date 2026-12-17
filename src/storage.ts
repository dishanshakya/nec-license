import {
  ActiveSession,
  BookmarkedQuestionRecord,
  ChapterPerformance,
  ExamAttempt,
  Question,
  QuestionSet,
  ThemeMode,
  WrongQuestionRecord,
} from './types';

const KEYS = {
  THEME: 'nec_aeie_theme',
  ATTEMPTS: 'nec_aeie_attempts',
  WRONG: 'nec_aeie_wrong',
  BOOKMARKS: 'nec_aeie_bookmarks',
  CUSTOM_SETS: 'nec_aeie_custom_sets',
  ACTIVE_SESSION: 'nec_aeie_active_session',
  CHAPTER_STATS: 'nec_aeie_chapter_stats',
  SEEN_QUESTIONS: 'nec_aeie_seen_questions',
  STUDIED_SUBTOPICS: 'nec_aeie_studied_subtopics',
};

function safeRead<T>(key: string, fallback: T): T {
  try {
    const raw = localStorage.getItem(key);
    if (!raw) return fallback;
    return JSON.parse(raw) as T;
  } catch {
    return fallback;
  }
}

function safeWrite<T>(key: string, value: T): void {
  try {
    localStorage.setItem(key, JSON.stringify(value));
  } catch (err) {
    console.error('Failed to save to localStorage:', err);
  }
}

export function getTheme(): ThemeMode {
  const saved = localStorage.getItem(KEYS.THEME);
  if (saved === 'carbon' || saved === 'pitch' || saved === 'paper') return saved;
  if (saved === 'light') return 'paper';
  return 'carbon';
}

export function saveTheme(theme: ThemeMode): void {
  localStorage.setItem(KEYS.THEME, theme);
}

export function getAttempts(): ExamAttempt[] {
  return safeRead<ExamAttempt[]>(KEYS.ATTEMPTS, []);
}

export function saveAttempt(attempt: ExamAttempt): ExamAttempt[] {
  const list = [attempt, ...getAttempts()].slice(0, 300);
  safeWrite(KEYS.ATTEMPTS, list);
  return list;
}

export function getWrongQuestions(): Record<string, WrongQuestionRecord> {
  return safeRead<Record<string, WrongQuestionRecord>>(KEYS.WRONG, {});
}

export function recordWrongQuestion(
  setId: string,
  setTitle: string,
  question: Question
): Record<string, WrongQuestionRecord> {
  const map = getWrongQuestions();
  const key = `${setId}:${question.id}`;
  const existing = map[key];
  map[key] = {
    key,
    setId,
    setTitle,
    question,
    wrongCount: (existing?.wrongCount ?? 0) + 1,
    lastWrongAt: Date.now(),
  };
  safeWrite(KEYS.WRONG, map);
  return map;
}

export function removeWrongQuestion(key: string): Record<string, WrongQuestionRecord> {
  const map = getWrongQuestions();
  delete map[key];
  safeWrite(KEYS.WRONG, map);
  return map;
}

export function getBookmarks(): Record<string, BookmarkedQuestionRecord> {
  return safeRead<Record<string, BookmarkedQuestionRecord>>(KEYS.BOOKMARKS, {});
}

export function toggleBookmark(
  setId: string,
  setTitle: string,
  question: Question
): Record<string, BookmarkedQuestionRecord> {
  const map = getBookmarks();
  const key = `${setId}:${question.id}`;
  if (map[key]) {
    delete map[key];
  } else {
    map[key] = {
      key,
      setId,
      setTitle,
      question,
      bookmarkedAt: Date.now(),
    };
  }
  safeWrite(KEYS.BOOKMARKS, map);
  return map;
}

export function getCustomSets(): QuestionSet[] {
  return safeRead<QuestionSet[]>(KEYS.CUSTOM_SETS, []);
}

export function saveCustomSet(set: QuestionSet): QuestionSet[] {
  const existing = getCustomSets().filter((s) => s.id !== set.id);
  const updated = [...existing, { ...set, isCustom: true, createdAt: Date.now() }];
  safeWrite(KEYS.CUSTOM_SETS, updated);
  return updated;
}

export function deleteCustomSet(setId: string): QuestionSet[] {
  const updated = getCustomSets().filter((s) => s.id !== setId);
  safeWrite(KEYS.CUSTOM_SETS, updated);
  return updated;
}

export function getActiveSession(): ActiveSession | null {
  return safeRead<ActiveSession | null>(KEYS.ACTIVE_SESSION, null);
}

export function saveActiveSession(session: ActiveSession | null): void {
  if (!session) {
    localStorage.removeItem(KEYS.ACTIVE_SESSION);
  } else {
    safeWrite(KEYS.ACTIVE_SESSION, session);
  }
}

export function getChapterStats(): Record<number, ChapterPerformance> {
  return safeRead<Record<number, ChapterPerformance>>(KEYS.CHAPTER_STATS, {});
}

export function recordChapterAnswer(
  chapter: number | undefined,
  isCorrect: boolean
): Record<number, ChapterPerformance> {
  const stats = getChapterStats();
  if (!chapter) return stats;
  const cur = stats[chapter] ?? { attempted: 0, correct: 0 };
  stats[chapter] = {
    attempted: cur.attempted + 1,
    correct: cur.correct + (isCorrect ? 1 : 0),
  };
  safeWrite(KEYS.CHAPTER_STATS, stats);
  return stats;
}

export function getSeenQuestionKeys(): string[] {
  return safeRead<string[]>(KEYS.SEEN_QUESTIONS, []);
}

export function markQuestionsSeen(keys: string[]): string[] {
  const set = new Set(getSeenQuestionKeys());
  keys.forEach((k) => set.add(k));
  const arr = Array.from(set);
  safeWrite(KEYS.SEEN_QUESTIONS, arr);
  return arr;
}

export function getStudiedSubtopics(): string[] {
  return safeRead<string[]>(KEYS.STUDIED_SUBTOPICS, []);
}

export function toggleStudiedSubtopic(subtopicId: string): string[] {
  const set = new Set(getStudiedSubtopics());
  if (set.has(subtopicId)) set.delete(subtopicId);
  else set.add(subtopicId);
  const arr = Array.from(set);
  safeWrite(KEYS.STUDIED_SUBTOPICS, arr);
  return arr;
}

export function exportProgressBackup(): string {
  const payload = {
    version: 2,
    exportedAt: new Date().toISOString(),
    attempts: getAttempts(),
    wrong: getWrongQuestions(),
    bookmarks: getBookmarks(),
    chapterStats: getChapterStats(),
    seenQuestions: getSeenQuestionKeys(),
    studiedSubtopics: getStudiedSubtopics(),
    customSets: getCustomSets(),
  };
  return JSON.stringify(payload, null, 2);
}

export function importProgressBackup(rawText: string): void {
  const data = JSON.parse(rawText);
  if (!data || typeof data !== 'object') {
    throw new Error('Invalid backup file format.');
  }
  if (Array.isArray(data.attempts)) safeWrite(KEYS.ATTEMPTS, data.attempts);
  if (data.wrong && typeof data.wrong === 'object') safeWrite(KEYS.WRONG, data.wrong);
  if (data.bookmarks && typeof data.bookmarks === 'object') safeWrite(KEYS.BOOKMARKS, data.bookmarks);
  if (data.chapterStats && typeof data.chapterStats === 'object')
    safeWrite(KEYS.CHAPTER_STATS, data.chapterStats);
  if (Array.isArray(data.seenQuestions)) safeWrite(KEYS.SEEN_QUESTIONS, data.seenQuestions);
  if (Array.isArray(data.studiedSubtopics))
    safeWrite(KEYS.STUDIED_SUBTOPICS, data.studiedSubtopics);
  if (Array.isArray(data.customSets)) safeWrite(KEYS.CUSTOM_SETS, data.customSets);
}
