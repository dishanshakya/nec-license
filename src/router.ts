import type React from 'react';
import { NavTab, StudyChapter, StudySubtopic } from './types';

export const TAB_PATHS: Record<NavTab, string> = {
  overview: '/',
  mock: '/mock-exam',
  sets: '/practice-sets',
  study: '/study',
  analytics: '/performance',
};

export interface ParsedRoute {
  tab: NavTab;
  chapterSlug?: string;
  subtopicId?: string;
}

export function slugifyChapter(name: string): string {
  return name
    .toLowerCase()
    .replace(/c\+\+/g, 'cpp')
    .replace(/&/g, 'and')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

export function getStudyPath(
  chapter: Pick<StudyChapter, 'shortTitle'>,
  subtopicId?: string
): string {
  const slug = slugifyChapter(chapter.shortTitle);
  return subtopicId ? `/study/${slug}/${encodeURIComponent(subtopicId)}` : `/study/${slug}`;
}

export function parsePathname(pathname: string): ParsedRoute {
  const clean = pathname.replace(/\/+$/, '') || '/';
  const segments = clean
    .split('/')
    .filter(Boolean)
    .map((s) => {
      try {
        return decodeURIComponent(s);
      } catch {
        return s;
      }
    });

  if (segments.length === 0) {
    return { tab: 'overview' };
  }

  const head = segments[0].toLowerCase();

  switch (head) {
    case 'overview':
      return { tab: 'overview' };
    case 'mock-exam':
    case 'mock':
      return { tab: 'mock' };
    case 'practice-sets':
    case 'sets':
      return { tab: 'sets' };
    case 'performance':
    case 'analytics':
      return { tab: 'analytics' };
    case 'study':
      return {
        tab: 'study',
        chapterSlug: segments[1],
        subtopicId: segments[2],
      };
    default:
      return { tab: 'overview' };
  }
}

export function resolveStudyTarget(
  syllabus: StudyChapter[],
  chapterSlug?: string,
  subtopicId?: string
): { chapter: StudyChapter; subtopic: StudySubtopic } | null {
  if (syllabus.length === 0) return null;

  const findChapterBySlug = (slug: string): StudyChapter | undefined => {
    const norm = slug.toLowerCase();
    // 1. Exact match on slugified shortTitle or full title
    const byName = syllabus.find(
      (ch) => slugifyChapter(ch.shortTitle) === norm || slugifyChapter(ch.title) === norm
    );
    if (byName) return byName;

    // 2. Fallback: numeric chapter id or "chapter-N"
    const numMatch = norm.match(/^(?:chapter-)?(\d+)$/);
    if (numMatch) {
      const id = Number(numMatch[1]);
      return syllabus.find((ch) => ch.id === id);
    }

    // 3. Fallback: chapter code (e.g. aexe01)
    return syllabus.find((ch) => ch.code.toLowerCase() === norm);
  };

  // Case 1: Both chapter slug and subtopic ID provided
  if (chapterSlug && subtopicId) {
    const ch = findChapterBySlug(chapterSlug);
    if (ch) {
      const sub = ch.subtopics.find((s) => s.id === subtopicId);
      if (sub) return { chapter: ch, subtopic: sub };
    }
    // Fallback: search subtopic across all chapters in case slug changed
    for (const c of syllabus) {
      const sub = c.subtopics.find((s) => s.id === subtopicId);
      if (sub) return { chapter: c, subtopic: sub };
    }
    if (ch && ch.subtopics[0]) {
      return { chapter: ch, subtopic: ch.subtopics[0] };
    }
  }

  // Case 2: Only chapter slug (or direct subtopic id like /study/1.2)
  if (chapterSlug) {
    const ch = findChapterBySlug(chapterSlug);
    if (ch && ch.subtopics[0]) {
      return { chapter: ch, subtopic: ch.subtopics[0] };
    }
    for (const c of syllabus) {
      const sub = c.subtopics.find((s) => s.id === chapterSlug);
      if (sub) return { chapter: c, subtopic: sub };
    }
  }

  // Default: first chapter, first subtopic
  return syllabus[0].subtopics[0]
    ? { chapter: syllabus[0], subtopic: syllabus[0].subtopics[0] }
    : null;
}

export function isPlainLeftClick(e: React.MouseEvent): boolean {
  return !e.defaultPrevented && e.button === 0 && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey;
}
