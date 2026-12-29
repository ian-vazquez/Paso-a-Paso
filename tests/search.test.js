/**
 * Tests for src/search.js. Run with `npm test` (node --test, no dependencies).
 *
 * Each entry here carries only the fields search.js reads.
 */

import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  toISODate,
  isOpenNow,
  openNow,
  openingSoon,
  expectedOpening,
  openNowEmptyMessage,
} from '../src/search.js';

const entry = (fields) => ({
  name: 'X',
  cycle_status: 'open',
  deadline: null,
  opens_month: null,
  opens_on: null,
  last_verified: '2026-11-17',
  ...fields,
});
const names = (list) => list.map((e) => e.name);
/** Each "Opening soon" group as [month, year, names]. */
const groupsOn = (list, today) =>
  openingSoon(list, today).map((g) => [g.month, g.year, names(g.entries)]);

test('toISODate uses the local calendar day', () => {
  assert.equal(toISODate(new Date(2026, 11, 5)), '2026-12-05');
});

test('an open entry stays open through its deadline day, then drops out', () => {
  const bk = entry({ name: 'Burger King', deadline: '2026-12-15' });
  assert.equal(isOpenNow(bk, '2026-12-14'), true);
  assert.equal(isOpenNow(bk, '2026-12-15'), true);
  assert.equal(isOpenNow(bk, '2026-12-16'), false);
});

test('upcoming and unknown entries are not open now; rolling is', () => {
  assert.equal(isOpenNow(entry({ cycle_status: 'upcoming' }), '2026-11-17'), false);
  assert.equal(isOpenNow(entry({ cycle_status: 'unknown' }), '2026-11-17'), false);
  assert.equal(isOpenNow(entry({ cycle_status: 'rolling' }), '2026-11-17'), true);
});

test('openNow sorts by deadline, with no-deadline entries last', () => {
  const list = [
    entry({ name: 'Rolling', cycle_status: 'rolling' }),
    entry({ name: 'Feb', deadline: '2027-02-15' }),
    entry({ name: 'Dec', deadline: '2026-12-15' }),
    entry({ name: 'Expired', deadline: '2026-11-01' }),
  ];
  assert.deepEqual(names(openNow(list, '2026-11-17')), ['Dec', 'Feb', 'Rolling']);
});

test('openingSoon groups by month, rolling into next year, and leaves out unknown months', () => {
  const list = [
    entry({ name: 'NoMonth', cycle_status: 'upcoming' }),
    entry({ name: 'Jan', cycle_status: 'upcoming', opens_month: 1 }),
    entry({ name: 'Dec', cycle_status: 'upcoming', opens_month: 12 }),
    entry({ name: 'Open', cycle_status: 'open', opens_month: 1 }),
  ];
  const groups = openingSoon(list, '2026-11-17');
  assert.deepEqual(
    groups.map((g) => [g.month, g.year, names(g.entries)]),
    [
      [12, 2026, ['Dec']],
      [1, 2027, ['Jan']],
    ]
  );
});

test('openingSoon leaves out an upcoming entry whose deadline has passed', () => {
  // December is still ahead, so only the deadline can be what hides it.
  const list = [
    entry({ name: 'Stale', cycle_status: 'upcoming', opens_month: 12, deadline: '2026-10-01' }),
  ];
  assert.deepEqual(openingSoon(list, '2026-11-17'), []);
});

test('an entry with an exact opening day opens and closes by itself', () => {
  const hagan = entry({
    name: 'Hagan',
    cycle_status: 'upcoming',
    opens_month: 1,
    opens_on: '2027-01-15',
    deadline: '2027-03-15',
    last_verified: '2026-12-23',
  });
  const waiting = [[1, 2027, ['Hagan']]];
  const days = [
    // [today, in "Open now", "Opening soon" groups]
    ['2027-01-14', [], waiting],
    ['2027-01-15', ['Hagan'], []],
    ['2027-03-15', ['Hagan'], []],
    ['2027-03-16', [], []],
  ];
  for (const [today, open, soon] of days) {
    assert.deepEqual(names(openNow([hagan], today)), open, `Open now on ${today}`);
    assert.deepEqual(groupsOn([hagan], today), soon, `Opening soon on ${today}`);
  }
});

test('opens_on only matters for upcoming entries', () => {
  const closed = entry({ cycle_status: 'closed_reopens', opens_month: 1, opens_on: '2027-01-15' });
  assert.equal(isOpenNow(closed, '2027-01-20'), false);
});

/** FirstLight and Hispanic Scholarship Consortium: only a month, verified December 27. */
const monthOnly = (fields) =>
  entry({ cycle_status: 'upcoming', opens_month: 1, last_verified: '2026-12-27', ...fields });

test('a month-only entry is hidden once its month ends unconfirmed', () => {
  const list = [
    monthOnly({ name: 'FirstLight' }),
    monthOnly({ name: 'Hispanic Scholarship Consortium' }),
  ];
  const shown = [[1, 2027, ['FirstLight', 'Hispanic Scholarship Consortium']]];
  assert.deepEqual(groupsOn(list, '2026-12-28'), shown);
  assert.deepEqual(groupsOn(list, '2027-01-31'), shown);
  // Never open by itself, and never listed under January 2028.
  for (const today of ['2027-02-01', '2027-12-31', '2028-01-15']) {
    assert.deepEqual(groupsOn(list, today), [], `Opening soon on ${today}`);
    assert.deepEqual(openNow(list, today), [], `Open now on ${today}`);
  }
});

test('an upcoming entry with no opening day or month is hidden', () => {
  const noDates = monthOnly({ opens_month: null });
  assert.deepEqual(groupsOn([noDates], '2026-12-28'), []);
  assert.deepEqual(openNow([noDates], '2026-12-28'), []);
});

test('a hidden entry comes back once its data is updated', () => {
  const today = '2027-02-05';
  assert.deepEqual(groupsOn([monthOnly({})], today), []);
  const updated = (fields) => [monthOnly({ last_verified: today, ...fields })];
  const newDay = updated({ opens_month: 3, opens_on: '2027-03-01' });
  assert.deepEqual(groupsOn(newDay, today), [[3, 2027, ['X']]]);
  assert.deepEqual(names(openNow(newDay, '2027-03-01')), ['X']);
  assert.deepEqual(groupsOn(updated({ opens_month: 3 }), today), [[3, 2027, ['X']]]);
  assert.deepEqual(names(openNow(updated({ cycle_status: 'open' }), today)), ['X']);
});

test('the expected month is the first one on or after the month it was verified', () => {
  const expected = (opens_month, last_verified) => expectedOpening(entry({ opens_month, last_verified }));
  assert.deepEqual(expected(10, '2027-01-20'), { year: 2027, month: 10 });
  assert.deepEqual(expected(12, '2026-11-17'), { year: 2026, month: 12 });
  assert.deepEqual(expected(1, '2027-01-31'), { year: 2027, month: 1 });
  assert.equal(expected(null, '2026-11-17'), null);
});

test('exact days and months share a group, and groups are in calendar order', () => {
  const list = [
    monthOnly({ name: 'Oct', opens_month: 10, last_verified: '2027-01-20' }),
    monthOnly({ name: 'FebDay', opens_month: 2, opens_on: '2027-02-20' }),
    monthOnly({ name: 'FebMonth', opens_month: 2 }),
  ];
  assert.deepEqual(groupsOn(list, '2027-02-01'), [
    [2, 2027, ['FebDay', 'FebMonth']],
    [10, 2027, ['Oct']],
  ]);
});

test('the empty message only points to "Opening soon" when it has something in it', () => {
  const messageOn = (list, today) => openNowEmptyMessage(openNow(list, today), openingSoon(list, today));
  const waiting = monthOnly({});
  assert.equal(messageOn([waiting], '2027-01-31'), 'sections.open_now_empty');
  assert.equal(messageOn([waiting], '2027-02-01'), 'sections.nothing_listed');
  assert.equal(messageOn([], '2027-02-01'), 'sections.nothing_listed');
  assert.equal(messageOn([entry({}), waiting], '2027-01-31'), null);
  assert.equal(messageOn([entry({})], '2027-01-31'), null);
});
