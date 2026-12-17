import { Question, QuestionSet, SetManifest, SetManifestEntry, StudyChapter } from './types';

export interface PooledQuestion {
  q: Question;
  setId: string;
  setTitle: string;
  key: string;
}

export async function fetchManifest(): Promise<SetManifest> {
  const res = await fetch('/sets/index.json', { cache: 'no-cache' });
  if (!res.ok) {
    throw new Error(`Could not load sets manifest (${res.status})`);
  }
  return (await res.json()) as SetManifest;
}

export async function fetchBuiltInSet(file: string): Promise<QuestionSet> {
  const res = await fetch(`/sets/${file}`, { cache: 'no-cache' });
  if (!res.ok) {
    throw new Error(`Could not load question set ${file} (${res.status})`);
  }
  const data = await res.json();
  return validateAndNormalizeSet(data);
}

export async function fetchSyllabus(): Promise<StudyChapter[]> {
  const res = await fetch('/study/syllabus.json', { cache: 'no-cache' });
  if (!res.ok) {
    throw new Error(`Could not load syllabus handbook (${res.status})`);
  }
  return (await res.json()) as StudyChapter[];
}

export async function loadAllQuestionPool(
  builtInSets: SetManifestEntry[],
  customSets: QuestionSet[]
): Promise<PooledQuestion[]> {
  const loadedBuiltIn = await Promise.all(builtInSets.map((e) => fetchBuiltInSet(e.file)));
  const allSets = [...loadedBuiltIn, ...customSets];
  const pool: PooledQuestion[] = [];
  for (const s of allSets) {
    for (const q of s.questions) {
      pool.push({
        q,
        setId: s.id,
        setTitle: s.title,
        key: `${s.id}:${q.id}`,
      });
    }
  }
  return pool;
}

function shuffle<T>(arr: T[]): T[] {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

/**
 * Samples questions evenly from the 10 chapter buckets (e.g. 10 per chapter for a 100-Q mock),
 * prioritizing unseen questions first so every mock feels fresh, then shuffles them randomly
 * 1..N with no chapter order or labels.
 */
export function sampleStratifiedFromChapters(
  pool: PooledQuestion[],
  totalCount: number,
  seenKeys: Set<string>,
  prioritizeUnseen = true
): PooledQuestion[] {
  const buckets = new Map<number, PooledQuestion[]>();
  const untagged: PooledQuestion[] = [];

  for (const item of pool) {
    const ch = item.q.chapter;
    if (typeof ch === 'number' && ch >= 1 && ch <= 10) {
      const list = buckets.get(ch) ?? [];
      list.push(item);
      buckets.set(ch, list);
    } else {
      untagged.push(item);
    }
  }

  const chapterIds = Array.from(buckets.keys()).sort((a, b) => a - b);
  if (chapterIds.length === 0) {
    return shuffle(pool).slice(0, Math.min(totalCount, pool.length));
  }

  const basePerChapter = Math.floor(totalCount / chapterIds.length);
  let remainder = totalCount % chapterIds.length;
  const picked: PooledQuestion[] = [];
  const pickedKeys = new Set<string>();

  for (const ch of shuffle(chapterIds)) {
    const target = basePerChapter + (remainder > 0 ? 1 : 0);
    if (remainder > 0) remainder--;

    const items = buckets.get(ch) ?? [];
    let ordered: PooledQuestion[];
    if (prioritizeUnseen) {
      const unseen = shuffle(items.filter((i) => !seenKeys.has(i.key)));
      const seen = shuffle(items.filter((i) => seenKeys.has(i.key)));
      ordered = [...unseen, ...seen];
    } else {
      ordered = shuffle(items);
    }

    for (const item of ordered.slice(0, target)) {
      picked.push(item);
      pickedKeys.add(item.key);
    }
  }

  // Top up if any bucket had fewer items than target
  if (picked.length < totalCount) {
    const remaining = shuffle(pool.filter((i) => !pickedKeys.has(i.key)));
    picked.push(...remaining.slice(0, totalCount - picked.length));
  }

  return shuffle(picked);
}

export function validateAndNormalizeSet(raw: unknown, fallbackTitle?: string): QuestionSet {
  let obj: Record<string, unknown>;

  if (Array.isArray(raw)) {
    obj = {
      id: `custom-${Date.now()}`,
      title: fallbackTitle || `Custom Set (${raw.length} Qs)`,
      questions: raw,
    };
  } else if (raw && typeof raw === 'object') {
    obj = raw as Record<string, unknown>;
  } else {
    throw new Error('JSON must be an object with a "questions" array, or a plain array of questions.');
  }

  const rawQuestions = obj.questions;
  if (!Array.isArray(rawQuestions) || rawQuestions.length === 0) {
    throw new Error('The set must contain a non-empty "questions" array.');
  }

  const normalized: Question[] = rawQuestions.map((item, idx) => {
    if (!item || typeof item !== 'object') {
      throw new Error(`Question #${idx + 1} is not a valid object.`);
    }
    const qObj = item as Record<string, unknown>;
    const qText = typeof qObj.q === 'string' ? qObj.q.trim() : '';
    if (!qText) {
      throw new Error(`Question #${idx + 1} is missing a non-empty "q" field.`);
    }
    if (!Array.isArray(qObj.options) || qObj.options.length !== 4) {
      throw new Error(`Question #${idx + 1} must have exactly 4 items in "options".`);
    }
    const options = qObj.options.map((o) => String(o).trim()) as [string, string, string, string];
    if (options.some((o) => !o)) {
      throw new Error(`Question #${idx + 1} has an empty option.`);
    }

    let answerIdx: number;
    if (typeof qObj.answer === 'number') {
      answerIdx = qObj.answer;
    } else if (typeof qObj.answer === 'string') {
      const letter = qObj.answer.trim().toUpperCase();
      const map: Record<string, number> = { A: 0, B: 1, C: 2, D: 3, '0': 0, '1': 1, '2': 2, '3': 3 };
      answerIdx = map[letter] ?? -1;
    } else {
      answerIdx = -1;
    }

    if (![0, 1, 2, 3].includes(answerIdx)) {
      throw new Error(`Question #${idx + 1} has invalid "answer" (must be 0, 1, 2, or 3).`);
    }

    const explanation =
      typeof qObj.explanation === 'string' && qObj.explanation.trim()
        ? qObj.explanation.trim()
        : 'No explanation provided.';

    const chapter =
      typeof qObj.chapter === 'number' && qObj.chapter >= 1 && qObj.chapter <= 10
        ? qObj.chapter
        : undefined;

    return {
      id: typeof qObj.id === 'number' ? qObj.id : idx + 1,
      q: qText,
      options,
      answer: answerIdx,
      explanation,
      chapter,
    };
  });

  const id =
    typeof obj.id === 'string' && obj.id.trim()
      ? obj.id.trim()
      : `custom-${Date.now()}`;
  const title =
    typeof obj.title === 'string' && obj.title.trim()
      ? obj.title.trim()
      : fallbackTitle || `Custom Set (${normalized.length} Qs)`;
  const description =
    typeof obj.description === 'string' ? obj.description.trim() : undefined;

  return {
    id,
    title,
    description,
    questions: normalized,
  };
}

export const SAMPLE_SET_TEMPLATE = {
  id: 'set-11',
  title: 'Practice Set 11',
  description: '100 mixed NEC AEiE exam-style MCQs',
  questions: [
    {
      id: 1,
      q: 'Superposition theorem cannot be used directly to calculate:',
      options: ['Current', 'Voltage', 'Power', 'Node potential'],
      answer: 2,
      explanation: 'Power is a non-linear function of current and voltage, so superposition does not apply directly.',
      chapter: 1,
    },
    {
      id: 2,
      q: 'What is the minimum number of license exams NEC must conduct per year?',
      options: ['1', '2', '3', '4'],
      answer: 1,
      explanation: 'Section 14(2) of the amended NEC Act requires at least 2 license exams per year.',
      chapter: 10,
    },
  ],
};

export const AI_SET_GENERATOR_PROMPT = `Generate 100 unique, crisp multiple-choice questions matching the exact short, direct style of the Nepal Engineering Council (NEC) AEiE Model Question paper and past license exams.

Rules:
- Keep questions short and direct (6–16 words, 1 line). Keep options very short (1–6 words each).
- Mix all 10 syllabus chapters randomly from 1 to 100 with NO chapter headings or labels.
- Optionally include "chapter": 1..10 so the app can track chapter analytics (never shown during exams).
- Use simple English, keeping standard technical terms unchanged.
- Return ONLY valid JSON matching this exact schema:

{
  "id": "set-11",
  "title": "Practice Set 11",
  "description": "100 mixed NEC AEiE exam-style MCQs",
  "questions": [
    {
      "id": 1,
      "q": "Short direct question?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "answer": 0,
      "explanation": "One short simple-English sentence.",
      "chapter": 1
    }
  ]
}`;
