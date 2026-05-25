import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { marked } from 'marked';

const CONTENT_DIR = join(process.cwd(), '..', 'content');

export interface DayEntry {
  date: string;
  content: string;
  html: string;
  filename: string;
}

export async function getAllDays(): Promise<DayEntry[]> {
  const files = await readdir(CONTENT_DIR);
  const mdFiles = files
    .filter(f => f.endsWith('.md'))
    .sort()
    .reverse();

  const entries: DayEntry[] = [];
  for (const filename of mdFiles) {
    const content = await readFile(join(CONTENT_DIR, filename), 'utf-8');
    const html = await marked(content);
    const date = filename.replace('.md', '');
    entries.push({ date, content, html, filename });
  }
  return entries;
}

export async function getDay(date: string): Promise<DayEntry | null> {
  try {
    const content = await readFile(join(CONTENT_DIR, `${date}.md`), 'utf-8');
    const html = await marked(content);
    return { date, content, html, filename: `${date}.md` };
  } catch {
    return null;
  }
}

export async function getLatestDay(): Promise<DayEntry | null> {
  const days = await getAllDays();
  return days[0] || null;
}

export function formatDate(dateStr: string): string {
  const d = new Date(dateStr + 'T00:00:00');
  return d.toLocaleDateString('en-US', {
    weekday: 'long',
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  });
}
