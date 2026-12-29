/**
 * search.js — deciding which scholarships appear, and in what order.
 *
 * Hard rule ("Code style" in CLAUDE.md): NO DOM code in this file, ever. Everything
 * here must be a pure function of its arguments so that:
 *   1. it can be unit tested with plain `node --test`, and
 *   2. a later AI help feature can reuse the exact same logic to narrow the
 *      list first (docs/overview.md, "AI help").
 *
 * v1 (Nov 2026 workshop) has no filters, only two sections: "Open now" and
 * "Opening soon". The filter and sort functions planned for January 2027
 * (filterScholarships, sortScholarships, URL query-string helpers) will be
 * added here alongside these.
 *
 * Dates are compared as ISO strings ("2026-12-15"). That works because the
 * format sorts the same way as the calendar, and it avoids any time-zone math:
 * `today` is the student's own local date, passed in by the caller.
 */

/** A Date's local calendar day as "YYYY-MM-DD". */
export function toISODate(date) {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, '0');
  const d = String(date.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}

/** True once the deadline day is over. The deadline day itself still counts as open. */
export function deadlinePassed(entry, today) {
  return entry.deadline != null && entry.deadline < today;
}

/**
 * True for an upcoming entry from its exact opening day on. Entries with only
 * an opening month never open by themselves: a person has to confirm it.
 */
function hasReachedOpeningDay(entry, today) {
  return entry.cycle_status === 'upcoming' && entry.opens_on != null && entry.opens_on <= today;
}

/**
 * Is this entry open to apply to today?
 *
 * An `upcoming` entry with an exact opening day (opens_on) opens by itself.
 *
 * An `open` entry whose deadline has passed is treated as closed, even if
 * nobody has updated its cycle_status yet (docs/schema.md, the "open but
 * deadline in the past" rule). This is what takes Burger King off the page
 * after Dec 15 with no data change.
 */
export function isOpenNow(entry, today) {
  const status = entry.cycle_status;
  const isOpen = status === 'open' || status === 'rolling' || hasReachedOpeningDay(entry, today);
  return isOpen && !deadlinePassed(entry, today);
}

/** Soonest deadline first. No deadline (e.g. rolling) goes last, then by name. */
function byDeadline(a, b) {
  if (a.deadline !== b.deadline) {
    if (a.deadline == null) return 1;
    if (b.deadline == null) return -1;
    return a.deadline < b.deadline ? -1 : 1;
  }
  return a.name.localeCompare(b.name);
}

/** The "Open now" section: open entries, soonest deadline first. */
export function openNow(entries, today) {
  return entries.filter((e) => isOpenNow(e, today)).sort(byDeadline);
}

/** A year and month as one number, so months can be compared across years. */
function monthNumber({ year, month }) {
  return year * 12 + month;
}

/**
 * The year and month an upcoming entry should open, or null if the page gives
 * neither a day nor a month.
 *
 * With only a month, the year is counted from last_verified, not from today:
 * it is the first such month on or after the month the page was checked.
 * Counting from today would move a missed January to the next January.
 */
export function expectedOpening(entry) {
  if (entry.opens_on != null) {
    const [year, month] = entry.opens_on.split('-').map(Number);
    return { year, month };
  }
  if (entry.opens_month == null) return null;
  const [checkedYear, checkedMonth] = entry.last_verified.split('-').map(Number);
  const year = entry.opens_month < checkedMonth ? checkedYear + 1 : checkedYear;
  return { year, month: entry.opens_month };
}

/**
 * Does this entry belong in "Opening soon"?
 *
 * An upcoming entry is hidden from the whole site when its expected month has
 * ended and nobody confirmed it opened, or when it has no opening day or month.
 * It stays in the data and comes back once its data is updated. validate.py
 * warns about every entry hidden this way, so keep the two in step.
 */
function isOpeningSoon(entry, today) {
  if (entry.cycle_status !== 'upcoming' || deadlinePassed(entry, today)) return false;
  if (hasReachedOpeningDay(entry, today)) return false; // it is in "Open now"
  const expected = expectedOpening(entry);
  if (!expected) return false;
  const [year, month] = today.split('-').map(Number);
  return monthNumber(expected) >= monthNumber({ year, month });
}

/**
 * The "Opening soon" section, grouped by the month each entry should open.
 * Returns [{ month, year, entries }], earliest month first.
 */
export function openingSoon(entries, today) {
  const groups = new Map(); // key: the month as one number
  for (const entry of entries.filter((e) => isOpeningSoon(e, today))) {
    const expected = expectedOpening(entry);
    const key = monthNumber(expected);
    if (!groups.has(key)) groups.set(key, { ...expected, entries: [] });
    groups.get(key).entries.push(entry);
  }

  const keys = [...groups.keys()].sort((a, b) => a - b);
  return keys.map((key) => {
    const group = groups.get(key);
    group.entries.sort(byDeadline);
    return group;
  });
}

/**
 * Which message (an i18n key) "Open now" shows when it is empty, or null when
 * it isn't. The page hides "Opening soon" when that is empty too, so only point
 * there when it has something in it.
 */
export function openNowEmptyMessage(openEntries, openingSoonGroups) {
  if (openEntries.length) return null;
  return openingSoonGroups.length ? 'sections.open_now_empty' : 'sections.nothing_listed';
}
