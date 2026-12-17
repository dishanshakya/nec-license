export interface Question {
  id: number;
  q: string;
  options: [string, string, string, string];
  answer: number; // 0, 1, 2, or 3
  explanation: string;
  chapter?: number; // 1..10, hidden during tests, used for stratified mocks & analytics
}

export interface ChapterMeta {
  id: number;
  code: string;
  shortTitle: string;
  title: string;
}

export interface QuestionSet {
  id: string;
  title: string;
  description?: string;
  questions: Question[];
  isCustom?: boolean;
  createdAt?: number;
}

export interface SetManifestEntry {
  id: string;
  title: string;
  description?: string;
  file: string;
  questionCount: number;
}

export interface SetManifest {
  version: number;
  examName: string;
  passMarkPercent: number;
  durationMinutes: number;
  chapters?: ChapterMeta[];
  sets: SetManifestEntry[];
}

export interface BookTable {
  caption?: string;
  headers: string[];
  rows: string[][];
}

export interface BookCodeBlock {
  language?: string;
  caption?: string;
  snippet: string;
}

export interface BookSection {
  heading: string;
  body: string[];
  analogy?: string;
  diagram?: string;
  table?: BookTable;
  code?: BookCodeBlock;
}

export interface WorkedExample {
  title: string;
  problem: string;
  steps: string[];
  takeaway?: string;
}

export interface StudySubtopic {
  id: string;
  code: string;
  title: string;
  summary: string;
  bigPicture?: string;
  sections?: BookSection[];
  workedExamples?: WorkedExample[];
  commonMistakes?: string[];
  concept?: string[];
  workedExample?: string;
  keyPoints: string[];
  formulas: string[];
  examTips: string[];
}

export interface StudyChapter {
  id: number;
  code: string;
  title: string;
  shortTitle: string;
  intro?: string;
  subtopics: StudySubtopic[];
}

export type QuizMode = 'practice' | 'exam';
export type NavTab = 'overview' | 'mock' | 'sets' | 'study' | 'analytics';
export type ThemeMode = 'carbon' | 'pitch' | 'paper';

export interface ChapterPerformance {
  attempted: number;
  correct: number;
}

export interface ExamAttempt {
  id: string;
  setId: string;
  setTitle: string;
  mode: QuizMode;
  score: number;
  total: number;
  answered: number;
  timeTakenSeconds: number;
  passed: boolean;
  completedAt: number;
  chapterBreakdown?: Record<number, ChapterPerformance>;
}

export interface WrongQuestionRecord {
  key: string;
  setId: string;
  setTitle: string;
  question: Question;
  wrongCount: number;
  lastWrongAt: number;
}

export interface BookmarkedQuestionRecord {
  key: string;
  setId: string;
  setTitle: string;
  question: Question;
  bookmarkedAt: number;
}

export interface ActiveSession {
  setId: string;
  setTitle: string;
  mode: QuizMode;
  questions: Question[];
  currentIndex: number;
  answers: Record<number, number>;
  flagged: number[];
  startedAt: number;
  durationSeconds: number;
  remainingSeconds: number;
  sourceSetIds?: Record<number, { setId: string; setTitle: string }>;
}
