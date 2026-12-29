#!/usr/bin/env python3
"""
Tests for scripts/validate.py, and for the label check in scripts/check_i18n.py.
Standard library only (unittest).

    python3 scripts/test_validate.py

Each test writes a small fixture file to a temp directory and runs validate.py's
main() against it with an explicit --today, so the date-sensitive rules are
tested against a fixed calendar instead of whenever the test happens to run.
The real data/scholarships.json is never modified.
"""

from __future__ import annotations

import copy
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_i18n  # noqa: E402
import validate  # noqa: E402

TODAY = "2026-10-15"

# A minimal entry that passes cleanly on TODAY. Individual tests copy it and
# break exactly one thing, so a failure points at one rule.
BASE_ENTRY = {
    "id": "test-entry",
    "name": "Test Entry",
    "sponsor": "Test Sponsor",
    "amount_min": 500,
    "amount_max": 2500,
    "amount_display": {"en": "$500–$2,500", "es": "$500–$2,500"},
    "renewable": False,
    "deadline": "2027-03-01",
    "cycle_status": "open",
    "opens_month": 9,
    "opens_on": None,
    "categories": ["merit"],
    "grade_levels": ["hs_senior"],
    "residency": "el_paso_county",
    "districts": [],
    "schools": [],
    "eligible_institutions": [],
    "institutions_list_url": None,
    "degree_types": ["bachelor"],
    "gpa_min": 3.0,
    "sat_min": None,
    "fields_of_study": [],
    "demographics": [],
    "requirements": {
        "essay_required": True,
        "recs_needed": 2,
        "fafsa_required": True,
        "accepts_tasfa": True,
        "citizenship": "not_required",
        "interview": False,
        "other": {"en": "", "es": ""},
    },
    "application_language": "en",
    "source_url": "https://example.com/source",
    "apply_url": "https://example.com/apply",
    "summary": {"en": "A test entry.", "es": "Una entrada de prueba."},
    "notes": {"en": "", "es": ""},
    "translation_reviewed": True,
    "last_verified": TODAY,
}


def entry(**overrides):
    """BASE_ENTRY with top-level fields replaced."""
    result = copy.deepcopy(BASE_ENTRY)
    result.update(overrides)
    return result


def entry_with_requirements(**overrides):
    """BASE_ENTRY with fields inside `requirements` replaced."""
    result = entry()
    result["requirements"].update(overrides)
    return result


class ValidateTestCase(unittest.TestCase):
    """Runs validate.py against fixture text and captures its output."""

    def run_validator(self, content, *, today=TODAY):
        """Returns (exit_code, stdout). `content` is a list of entries or raw text."""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.json"
            raw = content if isinstance(content, str) else json.dumps(content, indent=2)
            path.write_text(raw, encoding="utf-8")

            buffer = io.StringIO()
            with redirect_stdout(buffer):
                code = validate.main(["--file", str(path), "--today", today])
            return code, buffer.getvalue()

    def assertClean(self, output):
        """No ERRORS block was printed."""
        self.assertNotIn("ERRORS", output, msg=f"unexpected errors in:\n{output}")

    def assertRejected(self, bad_entry, message):
        """The entry fails, with exactly one error, and it is this one."""
        code, out = self.run_validator([bad_entry])
        self.assertEqual(code, 1, msg=out)
        self.assertIn(message, out)
        self.assertIn("FAIL — 1 error(s)", out)

    def assertAccepted(self, good_entry):
        code, out = self.run_validator([good_entry])
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)


class TestBaseFixture(ValidateTestCase):
    def test_base_entry_passes_with_no_problems(self):
        code, out = self.run_validator([entry()])
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)
        self.assertIn("PASS — 0 errors, 0 warning(s).", out)


class TestAmountRange(ValidateTestCase):
    """Rule 2: amount_min greater than amount_max is an ERROR."""

    def test_reversed_amount_range_is_an_error(self):
        code, out = self.run_validator([entry(amount_min=2500, amount_max=500)])
        self.assertEqual(code, 1, msg=out)
        self.assertIn("amount_min (2500) is greater than amount_max (500)", out)

    def test_equal_amounts_are_fine(self):
        code, out = self.run_validator([entry(amount_min=1000, amount_max=1000)])
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)

    def test_null_amounts_are_not_compared(self):
        code, out = self.run_validator([entry(amount_min=None, amount_max=None)])
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)

    def test_one_null_amount_is_not_compared(self):
        code, out = self.run_validator([entry(amount_min=2500, amount_max=None)])
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)


class TestMissingTimingFacts(ValidateTestCase):
    """Rule 3: open with no deadline warns."""

    def test_open_without_deadline_warns(self):
        code, out = self.run_validator([entry(cycle_status="open", deadline=None)])
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)
        self.assertIn("cycle_status is 'open' but deadline is null", out)

    def test_open_with_deadline_does_not_warn(self):
        code, out = self.run_validator([entry(cycle_status="open", deadline="2027-03-01")])
        self.assertEqual(code, 0, msg=out)
        self.assertIn("PASS — 0 errors, 0 warning(s).", out)

    def test_closed_reopens_without_deadline_does_not_warn(self):
        code, out = self.run_validator([entry(cycle_status="closed_reopens", deadline=None)])
        self.assertEqual(code, 0, msg=out)
        self.assertIn("PASS — 0 errors, 0 warning(s).", out)


class TestExpiredOpenEntry(ValidateTestCase):
    """Rule 4: open with a past deadline WARNS, and must not block a deploy."""

    def test_expired_open_entry_warns_but_exits_zero(self):
        code, out = self.run_validator([entry(cycle_status="open", deadline="2026-09-01")])
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)
        self.assertIn("the deadline passed 44 day(s) ago", out)

    def test_expired_open_entry_does_not_block_a_valid_sibling(self):
        """The real point of the downgrade: one stale entry, deploy still ships."""
        code, out = self.run_validator(
            [
                entry(id="expired-entry", cycle_status="open", deadline="2026-09-01"),
                entry(id="healthy-entry"),
            ]
        )
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)

    def test_deadline_soon_warns(self):
        code, out = self.run_validator([entry(deadline="2026-10-20")])
        self.assertEqual(code, 0, msg=out)
        self.assertIn("deadline is in 5 day(s)", out)


class TestTagLists(ValidateTestCase):
    """The approved tag lists are the gate for new tags, so pin them down."""

    def test_approved_demographics_tags_are_accepted(self):
        code, out = self.run_validator(
            [
                entry(
                    demographics=sorted(validate.DEMOGRAPHICS),
                    categories=["first_gen", "demographic"],
                )
            ]
        )
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)

    def test_military_connected_is_approved(self):
        code, out = self.run_validator(
            [entry(demographics=["military_connected"], categories=["demographic"])]
        )
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)

    def test_unapproved_demographic_tag_is_an_error(self):
        code, out = self.run_validator([entry(demographics=["left_handed"])])
        self.assertEqual(code, 1, msg=out)
        self.assertIn("'left_handed' is not one of", out)

    def test_approved_fields_of_study_tags_are_accepted(self):
        code, out = self.run_validator(
            [
                entry(
                    fields_of_study=sorted(validate.FIELDS_OF_STUDY),
                    categories=["field_specific"],
                )
            ]
        )
        self.assertEqual(code, 0, msg=out)
        self.assertClean(out)

    def test_unapproved_field_of_study_is_an_error(self):
        code, out = self.run_validator([entry(fields_of_study=["underwater_basketry"])])
        self.assertEqual(code, 1, msg=out)
        self.assertIn("'underwater_basketry' is not one of", out)


class TestNullAndEmptyLists(ValidateTestCase):
    """null = the page doesn't say. It is allowed only where docs/schema.md says so."""

    TOP_LEVEL_NULLABLE = [
        "amount_min",
        "amount_max",
        "renewable",
        "deadline",
        "opens_month",
        "opens_on",
        "grade_levels",
        "residency",
        "eligible_institutions",
        "institutions_list_url",
        "degree_types",
        "gpa_min",
        "sat_min",
        "fields_of_study",
        "demographics",
        "application_language",
        "apply_url",
    ]
    REQUIREMENTS_NULLABLE = [
        "essay_required",
        "recs_needed",
        "fafsa_required",
        "accepts_tasfa",
        "citizenship",
        "interview",
    ]

    def test_null_passes_where_it_is_allowed(self):
        for field in self.TOP_LEVEL_NULLABLE:
            with self.subTest(field=field):
                self.assertAccepted(entry(**{field: None}))
        for field in self.REQUIREMENTS_NULLABLE:
            with self.subTest(field=f"requirements.{field}"):
                self.assertAccepted(entry_with_requirements(**{field: None}))

    def test_null_passes_in_every_allowed_field_at_once(self):
        nulls = {field: None for field in self.TOP_LEVEL_NULLABLE}
        nulls["requirements"] = {field: None for field in self.REQUIREMENTS_NULLABLE}
        nulls["requirements"]["other"] = {"en": "", "es": ""}
        self.assertAccepted(entry(**nulls))

    def test_null_fails_everywhere_else(self):
        for field in validate.ENTRY_FIELDS:
            if field in self.TOP_LEVEL_NULLABLE:
                continue
            with self.subTest(field=field):
                code, out = self.run_validator([entry(**{field: None})])
                self.assertEqual(code, 1, msg=out)
        with self.subTest(field="requirements.other"):
            code, out = self.run_validator([entry_with_requirements(other=None)])
            self.assertEqual(code, 1, msg=out)

    def test_empty_lists_still_pass(self):
        for field in (
            "grade_levels",
            "degree_types",
            "eligible_institutions",
            "fields_of_study",
            "demographics",
        ):
            with self.subTest(field=field):
                self.assertAccepted(entry(**{field: []}))


class TestCitizenship(ValidateTestCase):
    def test_every_value_is_accepted(self):
        for value in sorted(validate.CITIZENSHIP):
            with self.subTest(value=value):
                other = {"en": "The rule, in words.", "es": ""}
                self.assertAccepted(entry_with_requirements(citizenship=value, other=other))

    def test_unknown_value_is_an_error(self):
        self.assertRejected(entry_with_requirements(citizenship="yes"), "'yes' is not one of")

    def test_old_true_false_value_is_an_error(self):
        self.assertRejected(entry_with_requirements(citizenship=True), "must be a string")

    def test_old_field_name_is_an_error(self):
        self.assertRejected(
            entry_with_requirements(citizenship_required=None),
            "unexpected field 'citizenship_required'",
        )

    def test_other_rule_needs_english_text(self):
        for text in ("", "   "):
            with self.subTest(text=text):
                self.assertRejected(
                    entry_with_requirements(
                        citizenship="other_rule", other={"en": text, "es": "La regla."}
                    ),
                    "must state the rule when citizenship is 'other_rule'",
                )


class TestNewFields(ValidateTestCase):
    def test_new_grade_levels_are_accepted(self):
        self.assertAccepted(entry(grade_levels=["hs_freshman", "hs_sophomore"]))

    def test_new_fields_must_be_present(self):
        for field in ("sat_min", "institutions_list_url"):
            with self.subTest(field=field):
                incomplete = entry()
                del incomplete[field]
                self.assertRejected(incomplete, f"{field}: required field is missing")

    def test_sat_min_limits(self):
        for score in (400, 1600):
            with self.subTest(score=score):
                self.assertAccepted(entry(sat_min=score))
        self.assertRejected(entry(sat_min=399), "below the minimum of 400")
        self.assertRejected(entry(sat_min=1601), "above the maximum of 1600")

    def test_sat_min_must_be_a_whole_number(self):
        for value in (1200.5, 1200.0, "1200", True):
            with self.subTest(value=value):
                self.assertRejected(entry(sat_min=value), "sat_min: must be a whole number")

    def test_institutions_list_url(self):
        self.assertAccepted(entry(institutions_list_url="https://example.com/colleges"))
        for value in ("http://example.com", "https://", "UTEP"):
            with self.subTest(value=value):
                self.assertRejected(entry(institutions_list_url=value), "institutions_list_url:")


class TestBadValuesOnceAccepted(ValidateTestCase):
    """Values the validator used to let through."""

    def test_web_address_with_no_site_name(self):
        for value in ("https://", "https:///path", "https://?q=1", "https://["):
            with self.subTest(value=value):
                self.assertRejected(entry(source_url=value), "has no real site name")

    def test_web_address_with_a_bad_site_name(self):
        for value in (
            "https://https://example.org",
            "https://...",
            "https://.",
            "https://example",
            "https://example..org",
        ):
            with self.subTest(value=value):
                self.assertRejected(entry(source_url=value), "has no real site name")

    def test_normal_web_addresses_pass(self):
        for value in (
            "https://example.org",
            "https://www.my-site.example.org/a/b?c=d#e",
            "https://example.org:8443/apply",
        ):
            with self.subTest(value=value):
                self.assertAccepted(entry(source_url=value))

    def test_web_address_with_spaces(self):
        for value in ("https://exa mple.com", "https://example.com/a b", "https://example.com\n"):
            with self.subTest(value=value):
                self.assertRejected(entry(apply_url=value), "must not contain spaces")

    def test_nan_and_infinity(self):
        for field in ("gpa_min", "amount_min", "amount_max"):
            for value in (float("nan"), float("inf"), float("-inf")):
                with self.subTest(field=field, value=value):
                    code, out = self.run_validator([entry(**{field: value})])
                    self.assertEqual(code, 1, msg=out)
                    self.assertIn(f"{field}: {value} is not a real number", out)

    def test_id_ending_in_a_line_break(self):
        self.assertRejected(entry(id="test-entry\n"), "id: use lowercase letters")


class TestNamedPlaces(ValidateTestCase):
    def test_specific_districts_needs_a_district(self):
        self.assertRejected(entry(residency="specific_districts"), "districts: must name")
        self.assertAccepted(entry(residency="specific_districts", districts=["Socorro ISD"]))

    def test_specific_schools_needs_a_school(self):
        self.assertRejected(entry(residency="specific_schools"), "schools: must name")
        self.assertAccepted(entry(residency="specific_schools", schools=["Test High School"]))

    def test_the_other_list_does_not_count(self):
        self.assertRejected(
            entry(residency="specific_schools", districts=["Socorro ISD"]), "schools: must name"
        )


class TestCategoriesMatchTags(ValidateTestCase):
    PAIRS = [
        ("first_gen", "demographics", "first_gen"),
        ("demographic", "demographics", "hispanic"),
        ("field_specific", "fields_of_study", "stem"),
    ]

    def test_matching_category_and_tag_pass(self):
        for category, field, tag in self.PAIRS:
            with self.subTest(category=category):
                self.assertAccepted(entry(categories=[category], **{field: [tag]}))

    def test_category_without_a_tag_is_an_error(self):
        for category, field, _ in self.PAIRS:
            for empty in (None, []):
                with self.subTest(category=category, tags=empty):
                    self.assertRejected(
                        entry(categories=[category], **{field: empty}),
                        f"'{category}' is listed but there is no",
                    )

    def test_tag_without_its_category_is_an_error(self):
        for category, field, tag in self.PAIRS:
            with self.subTest(category=category):
                self.assertRejected(
                    entry(categories=["merit"], **{field: [tag]}),
                    f"so '{category}' must be listed",
                )

    def test_first_gen_tag_does_not_support_the_demographic_category(self):
        self.assertRejected(
            entry(categories=["first_gen", "demographic"], demographics=["first_gen"]),
            "'demographic' is listed but there is no",
        )


class TestOpeningWarnings(ValidateTestCase):
    """Upcoming entries with no exact day: a reminder, then a warning while hidden."""

    REMINDER = "opens_month was January. Check whether it has opened, and update cycle_status."
    HIDDEN = "hidden from the site"
    JANUARY_ENDED = "hidden from the site: January 2027 ended and nobody confirmed it opened."

    def output_on(self, today, **overrides):
        fields = {
            "cycle_status": "upcoming",
            "opens_month": 1,
            "deadline": None,
            "last_verified": "2026-12-27",
            **overrides,
        }
        code, out = self.run_validator([entry(**fields)], today=today)
        self.assertEqual(code, 0, msg=out)  # a warning, never an error
        self.assertClean(out)
        return out

    def assertNoOpeningWarning(self, out):
        self.assertNotIn("opens_month was", out)
        self.assertNotIn(self.HIDDEN, out)

    def test_silent_before_the_month(self):
        self.assertNoOpeningWarning(self.output_on("2026-12-31"))

    def test_reminder_during_the_month(self):
        for today in ("2027-01-01", "2027-01-31"):
            with self.subTest(today=today):
                out = self.output_on(today)
                self.assertIn(self.REMINDER, out)
                self.assertNotIn(self.HIDDEN, out)

    def test_hidden_warning_for_as_long_as_the_month_is_over(self):
        for today in ("2027-02-01", "2027-04-01", "2028-01-15", "2029-06-01"):
            with self.subTest(today=today):
                out = self.output_on(today)
                self.assertIn(self.JANUARY_ENDED, out)
                self.assertNotIn("opens_month was", out)

    def test_hidden_warning_across_new_year(self):
        out = self.output_on("2027-01-01", opens_month=12)
        self.assertIn("hidden from the site: December 2026 ended", out)

    def test_hidden_warning_with_no_dates(self):
        for today in ("2026-12-28", "2027-06-01"):
            with self.subTest(today=today):
                out = self.output_on(today, opens_month=None)
                self.assertIn("hidden from the site: it is 'upcoming' with no opens_on", out)

    def test_updating_a_hidden_entry_stops_the_warning(self):
        updates = [
            {"opens_month": 3, "opens_on": "2027-03-01"},
            {"opens_month": 3},
            {"cycle_status": "open"},
        ]
        for update in updates:
            with self.subTest(update=update):
                out = self.output_on("2027-02-05", last_verified="2027-02-05", **update)
                self.assertNotIn(self.HIDDEN, out)

    def test_reminder_when_a_missed_month_is_only_re_dated(self):
        """The site then expects January 2028, so the reminder is the one sign of it."""
        out = self.output_on("2027-02-05", last_verified="2027-02-05")
        self.assertIn(self.REMINDER, out)
        self.assertNotIn(self.HIDDEN, out)

    def test_only_for_upcoming_entries(self):
        for status in ("open", "closed_reopens", "rolling", "unknown"):
            for month in (1, None):
                with self.subTest(status=status, month=month):
                    out = self.output_on("2027-02-15", cycle_status=status, opens_month=month)
                    self.assertNoOpeningWarning(out)

    def test_silent_with_an_exact_opening_day(self):
        for today in ("2027-01-01", "2027-01-15", "2027-02-15"):
            with self.subTest(today=today):
                self.assertNoOpeningWarning(self.output_on(today, opens_on="2027-01-15"))


class TestOpeningDay(ValidateTestCase):
    """opens_on must be present, real, in opens_month, and not after the deadline."""

    def opening(self, opens_on, **overrides):
        fields = {"cycle_status": "upcoming", "opens_month": 1, "deadline": "2027-03-15"}
        return entry(**{**fields, "opens_on": opens_on, **overrides})

    def test_a_matching_day_passes(self):
        self.assertAccepted(self.opening("2027-01-15"))
        self.assertAccepted(self.opening("2027-01-15", deadline=None))

    def test_missing_field_fails(self):
        bad = entry()
        del bad["opens_on"]
        self.assertRejected(bad, "opens_on: required field is missing")

    def test_not_a_real_date_fails(self):
        self.assertRejected(self.opening("2027-01-32"), "opens_on: '2027-01-32' is not a real calendar date")
        for bad in ("January 15, 2027", "2027-1-15", "2027-01", 20270115, ""):
            with self.subTest(bad=bad):
                self.assertRejected(self.opening(bad), "opens_on: must be an ISO date")

    def test_wrong_month_fails(self):
        self.assertRejected(
            self.opening("2027-02-15"), "opens_on: 2027-02-15 doesn't match opens_month (1)"
        )
        self.assertRejected(
            self.opening("2027-01-15", opens_month=None),
            "opens_on: 2027-01-15 doesn't match opens_month (null)",
        )

    def test_after_the_deadline_fails(self):
        self.assertRejected(
            self.opening("2027-01-15", deadline="2027-01-14"),
            "opens_on: 2027-01-15 is after the deadline (2027-01-14)",
        )

    def test_on_the_deadline_day_passes(self):
        self.assertAccepted(self.opening("2027-01-15", deadline="2027-01-15"))


class TestMalformedFile(ValidateTestCase):
    """Rule 1: a syntax error exits 2 with a readable message, not a traceback."""

    def test_missing_comma_exits_two(self):
        broken = '[{"id": "a" "name": "B"}]'  # missing comma after "a"
        code, out = self.run_validator(broken)
        self.assertEqual(code, 2, msg=out)
        self.assertIn("is not valid JSON", out)
        self.assertIn("Nothing was validated", out)

    def test_top_level_object_is_an_error(self):
        code, out = self.run_validator('{"id": "a"}')
        self.assertEqual(code, 1, msg=out)
        self.assertIn("top level of the file must be a list", out)


class TestLabelCheck(unittest.TestCase):
    """check_i18n.py fails when an allowed value has no label."""

    def run_check(self, *, remove_from_en=None, remove_from_es=None):
        """Runs the check on copies of the real files, minus one (section, value) label."""
        with tempfile.TemporaryDirectory() as tmp:
            en_copy = self.copy_without(check_i18n.EN_FILE, Path(tmp) / "en.json", remove_from_en)
            es_copy = self.copy_without(check_i18n.ES_FILE, Path(tmp) / "es.json", remove_from_es)
            buffer = io.StringIO()
            with mock.patch.multiple(check_i18n, EN_FILE=en_copy, ES_FILE=es_copy):
                with redirect_stdout(buffer):
                    code = check_i18n.main()
            return code, buffer.getvalue()

    def copy_without(self, source, target, label):
        labels = json.loads(source.read_text(encoding="utf-8"))
        if label:
            section, value = label
            del labels[section][value]
        target.write_text(json.dumps(labels), encoding="utf-8")
        return target

    def test_current_files_pass(self):
        code, out = self.run_check()
        self.assertEqual(code, 0, msg=out)

    def test_any_label_missing_from_both_files_fails(self):
        for section, values in check_i18n.LABELED_VALUES.items():
            for value in sorted(values):
                with self.subTest(label=f"{section}.{value}"):
                    label = (section, value)
                    code, out = self.run_check(remove_from_en=label, remove_from_es=label)
                    self.assertEqual(code, 1, msg=out)
                    self.assertIn(
                        f"'{section}.{value}' is an allowed value with no label in en.json or es.json",
                        out,
                    )

    def test_label_missing_from_one_file_fails(self):
        label = ("demographics", "hispanic")
        for argument, name in (("remove_from_en", "en.json"), ("remove_from_es", "es.json")):
            with self.subTest(file=name):
                code, out = self.run_check(**{argument: label})
                self.assertEqual(code, 1, msg=out)
                self.assertIn(f"'demographics.hispanic' is an allowed value with no label in {name}", out)

    def test_values_come_from_validate(self):
        """Every section uses validate.py's own set, not a copy of it."""
        for section, values in check_i18n.LABELED_VALUES.items():
            with self.subTest(section=section):
                self.assertIs(values, getattr(validate, section.upper()))


class TestRealDataFile(ValidateTestCase):
    """The committed data file must always be error-free."""

    def test_committed_data_file_has_no_errors(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = validate.main(["--today", TODAY])
        self.assertEqual(code, 0, msg=buffer.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
