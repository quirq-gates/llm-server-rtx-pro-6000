# django__django-11848: no patch

django/django · difficulty 15 min - 1 hour · 11 steps · 7031 output tokens · 100.4 s · exit `RepeatedFormatError`

Grader: agent stopped: RepeatedFormatError

## Task

django.utils.http.parse_http_date two digit year check is incorrect
Description
	 
		(last modified by Ad Timmering)
	 
RFC 850 does not mention this, but in RFC 7231 (and there's something similar in RFC 2822), there's the following quote:
Recipients of a timestamp value in rfc850-date format, which uses a
two-digit year, MUST interpret a timestamp that appears to be more
than 50 years in the future as representing the most recent year in
the past that had the same last two digits.
Current logic is hard coded to consider 0-69 to be in 2000-2069, and 70-99 to be 1970-1999, instead of comparing versus the current year.

## Step 1

<details><summary>model reasoning</summary>

```
Let me start by exploring the repository structure.
```
</details>

THOUGHT: I need to explore the repository first to understand the codebase and find the relevant file for `django.utils.http.parse_http_date`.```mswea_bash_command
ls -la && pwd
```

Output:

````
<returncode>0</returncode>
<output>
total 176
drwxrwxrwx  11 root root  4096 Aug 15 05:23 .
drwxr-xr-x   1 root root  4096 Dec  9 23:04 ..
-rwxrwxrwx   1 root root   782 Aug 15 05:22 .editorconfig
-rwxrwxrwx   1 root root    86 Aug 15 05:22 .eslintignore
-rwxrwxrwx   1 root root  1165 Aug 15 05:22 .eslintrc
drwxrwxrwx   8 root root  4096 Aug 15 05:23 .git
-rwxrwxrwx   1 root root   297 Aug 15 05:22 .gitattributes
-rwxrwxrwx   1 root root   353 Aug 15 05:22 .gitignore
-rwxrwxrwx   1 root root   164 Aug 15 05:22 .hgignore
drwxrwxrwx   2 root root  4096 Aug 15 05:22 .tx
-rwxrwxrwx   1 root root 36529 Aug 15 05:22 AUTHORS
-rwxrwxrwx   1 root root  1115 Aug 15 05:22 CONTRIBUTING.rst
drwxr-xr-x   2 root root  4096 Aug 15 05:23 Django.egg-info
-rwxrwxrwx   1 root root    51 Aug 15 05:22 FUNDING.yml
-rwxrwxrwx   1 root root   353 Aug 15 05:22 Gruntfile.js
-rwxrwxrwx   1 root root   311 Aug 15 05:22 INSTALL
-rwxrwxrwx   1 root root  1552 Aug 15 05:22 LICENSE
-rwxrwxrwx   1 root root 13231 Aug 15 05:22 LICENSE.python
-rwxrwxrwx   1 root root   307 Aug 15 05:22 MANIFEST.in
-rwxrwxrwx   1 root root  1900 Aug 15 05:22 README.rst
drwxrwxrwx  19 root root  4096 Aug 15 05:23 django
drwxrwxrwx  13 root root  4096 Aug 15 05:22 docs
drwxrwxrwx   2 root root  4096 Aug 15 05:22 extras
drwxrwxrwx   5 root root  4096 Aug 15 05:22 js_tests
-rwxrwxrwx   1 root root   347 Aug 15 05:22 package.json
drwxrwxrwx   2 root root  4096 Aug 15 05:22 scripts
-rwxrwxrwx   1 root root   390 Aug 15 05:22 setup.cfg
-rwxrwxrwx   1 root root  4700 Aug 15 05:22 setup.py
drwxrwxrwx 212 root root 12288 Aug 15 05:22 tests
-rwxrwxrwx   1 root root  1415 Aug 15 05:22 tox.ini
/testbed
</output>
````

## Step 2

<details><summary>model reasoning</summary>

```
This is the Django repository. Let me look at the relevant file.
```
</details>

THOUGHT: This is the Django repository. Let me look at the relevant file `django/utils/http.py` to find the `parse_http_date` function.```mswea_bash_command
grep -n "parse_http_date" -r django/ | head -20
```

Output:

````
<returncode>0</returncode>
<output>
django/views/static.py:15:from django.utils.http import http_date, parse_http_date
django/views/static.py:127:        header_mtime = parse_http_date(matches.group(1))
django/utils/cache.py:28:    http_date, parse_etags, parse_http_date_safe, quote_etag,
django/utils/cache.py:142:    if_unmodified_since = if_unmodified_since and parse_http_date_safe(if_unmodified_since)
django/utils/cache.py:145:    if_modified_since = if_modified_since and parse_http_date_safe(if_modified_since)
django/utils/http.py:158:def parse_http_date(date):
django/utils/http.py:194:def parse_http_date_safe(date):
django/utils/http.py:196:    Same as parse_http_date, but return None if the input is invalid.
django/utils/http.py:199:        return parse_http_date(date)
django/middleware/http.py:5:from django.utils.http import parse_http_date_safe
django/middleware/http.py:26:        last_modified = last_modified and parse_http_date_safe(last_modified)
</output>
````

## Step 3

THOUGHT: Let me read the `parse_http_date` function in `django/utils/http.py`.```mswea_bash_command
sed -n '100,210p' django/utils/http.py
```

Output:

````
<returncode>0</returncode>
<output>
    return unquote_plus(quoted_url)


def urlencode(query, doseq=False):
    """
    A version of Python's urllib.parse.urlencode() function that can operate on
    MultiValueDict and non-string values.
    """
    if isinstance(query, MultiValueDict):
        query = query.lists()
    elif hasattr(query, 'items'):
        query = query.items()
    query_params = []
    for key, value in query:
        if value is None:
            raise TypeError(
                "Cannot encode None for key '%s' in a query string. Did you "
                "mean to pass an empty string or omit the value?" % key
            )
        elif not doseq or isinstance(value, (str, bytes)):
            query_val = value
        else:
            try:
                itr = iter(value)
            except TypeError:
                query_val = value
            else:
                # Consume generators and iterators, when doseq=True, to
                # work around https://bugs.python.org/issue31706.
                query_val = []
                for item in itr:
                    if item is None:
                        raise TypeError(
                            "Cannot encode None for key '%s' in a query "
                            "string. Did you mean to pass an empty string or "
                            "omit the value?" % key
                        )
                    elif not isinstance(item, bytes):
                        item = str(item)
                    query_val.append(item)
        query_params.append((key, query_val))
    return original_urlencode(query_params, doseq)


def http_date(epoch_seconds=None):
    """
    Format the time to match the RFC1123 date format as specified by HTTP
    RFC7231 section 7.1.1.1.

    `epoch_seconds` is a floating point number expressed in seconds since the
    epoch, in UTC - such as that outputted by time.time(). If set to None, it
    defaults to the current time.

    Output a string in the format 'Wdy, DD Mon YYYY HH:MM:SS GMT'.
    """
    return formatdate(epoch_seconds, usegmt=True)


def parse_http_date(date):
    """
    Parse a date format as specified by HTTP RFC7231 section 7.1.1.1.

    The three formats allowed by the RFC are accepted, even if only the first
    one is still in widespread use.

    Return an integer expressed in seconds since the epoch, in UTC.
    """
    # email.utils.parsedate() does the job for RFC1123 dates; unfortunately
    # RFC7231 makes it mandatory to support RFC850 dates too. So we roll
    # our own RFC-compliant parsing.
    for regex in RFC1123_DATE, RFC850_DATE, ASCTIME_DATE:
        m = regex.match(date)
        if m is not None:
            break
    else:
        raise ValueError("%r is not in a valid HTTP date format" % date)
    try:
        year = int(m.group('year'))
        if year < 100:
            if year < 70:
                year += 2000
            else:
                year += 1900
        month = MONTHS.index(m.group('mon').lower()) + 1
        day = int(m.group('day'))
        hour = int(m.group('hour'))
        min = int(m.group('min'))
        sec = int(m.group('sec'))
        result = datetime.datetime(year, month, day, hour, min, sec)
        return calendar.timegm(result.utctimetuple())
    except Exception as exc:
        raise ValueError("%r is not a valid date" % date) from exc


def parse_http_date_safe(date):
    """
    Same as parse_http_date, but return None if the input is invalid.
    """
    try:
        return parse_http_date(date)
    except Exception:
        pass


# Base 36 functions: useful for generating compact URLs

def base36_to_int(s):
    """
    Convert a base 36 string to an int. Raise ValueError if the input won't fit
    into an int.
    """
</output>
````

## Step 4

<details><summary>model reasoning</summary>

```
Now I see the issue. In `parse_http_date`, the two-digit year check is hardcoded: `if year < 70: year += 2000 else: year += 1900`. According to RFC 7231:

"Recipients of a timestamp value in rfc850-date format, which uses a two-digit year, MUST interpret a timestamp that appears to be more than 50 years in the future as representing the most recent year in the past that had the same last two digits."

So the fix should be: if the year (as a 2-digit number) represents a date more than 50 years in the future, then interpret it as the most recent year in the past with the same last two digits.

Let me look at the top of the file for imports and constants.
```
</details>

THOUGHT: I can see the bug clearly. The two-digit year handling hardcodes `year < 70` -> 2000s, `>= 70` -> 1900s. Per RFC 7231, a two-digit year that appears to be more than 50 years in the future should be interpreted as the most recent year in the past with the same last two digits. Let me view the top of the file for imports.```mswea_bash_command
sed -n '1,60p' django/utils/http.py
```

Output:

````
<returncode>0</returncode>
<output>
import base64
import calendar
import datetime
import re
import unicodedata
import warnings
from binascii import Error as BinasciiError
from email.utils import formatdate
from urllib.parse import (
    ParseResult, SplitResult, _coerce_args, _splitnetloc, _splitparams, quote,
    quote_plus, scheme_chars, unquote, unquote_plus,
    urlencode as original_urlencode, uses_params,
)

from django.core.exceptions import TooManyFieldsSent
from django.utils.datastructures import MultiValueDict
from django.utils.deprecation import RemovedInDjango40Warning
from django.utils.functional import keep_lazy_text

# based on RFC 7232, Appendix C
ETAG_MATCH = re.compile(r'''
    \A(      # start of string and capture group
    (?:W/)?  # optional weak indicator
    "        # opening quote
    [^"]*    # any sequence of non-quote characters
    "        # end quote
    )\Z      # end of string and capture group
''', re.X)

MONTHS = 'jan feb mar apr may jun jul aug sep oct nov dec'.split()
__D = r'(?P<day>\d{2})'
__D2 = r'(?P<day>[ \d]\d)'
__M = r'(?P<mon>\w{3})'
__Y = r'(?P<year>\d{4})'
__Y2 = r'(?P<year>\d{2})'
__T = r'(?P<hour>\d{2}):(?P<min>\d{2}):(?P<sec>\d{2})'
RFC1123_DATE = re.compile(r'^\w{3}, %s %s %s %s GMT$' % (__D, __M, __Y, __T))
RFC850_DATE = re.compile(r'^\w{6,9}, %s-%s-%s %s GMT$' % (__D, __M, __Y2, __T))
ASCTIME_DATE = re.compile(r'^\w{3} %s %s %s %s$' % (__M, __D2, __T, __Y))

RFC3986_GENDELIMS = ":/?#[]@"
RFC3986_SUBDELIMS = "!$&'()*+,;="

FIELDS_MATCH = re.compile('[&;]')


@keep_lazy_text
def urlquote(url, safe='/'):
    """
    A legacy compatibility wrapper to Python's urllib.parse.quote() function.
    (was used for unicode handling on Python 2)
    """
    warnings.warn(
        'django.utils.http.urlquote() is deprecated in favor of '
        'urllib.parse.quote().',
        RemovedInDjango40Warning, stacklevel=2,
    )
    return quote(url, safe)


</output>
````

## Step 5

<details><summary>model reasoning</summary>

```
Now let me check the tests for `parse_http_date` to understand the expected behavior, and check the current git log for hints. Let me also check the existing tests.
```
</details>

THOUGHT: Now let me check the existing tests for `parse_http_date` in the test suite to understand what behavior is expected.```mswea_bash_command
grep -rn "parse_http_date" tests/ | head -30
```

Output:

````
<returncode>0</returncode>
<output>
tests/utils_tests/test_http.py:9:    is_safe_url, is_same_domain, parse_etags, parse_http_date, quote_etag,
tests/utils_tests/test_http.py:316:        parsed = parse_http_date('Sun, 06 Nov 1994 08:49:37 GMT')
tests/utils_tests/test_http.py:320:        parsed = parse_http_date('Sunday, 06-Nov-94 08:49:37 GMT')
tests/utils_tests/test_http.py:324:        parsed = parse_http_date('Sun Nov  6 08:49:37 1994')
tests/utils_tests/test_http.py:328:        parsed = parse_http_date('Sun Nov  6 08:49:37 0037')
</output>
````

## Step 6

THOUGHT: Let me view the existing test for parse_http_date in the test file.```mswea_bash_command
sed -n '300,345p' tests/utils_tests/test_http.py
```

Output:

````
<returncode>0</returncode>
<output>

        # Ignore RFC 2616 ETags that are invalid according to RFC 7232.
        self.assertEqual(parse_etags(r'"etag", "e\"t\"ag"'), ['"etag"'])

    def test_quoting(self):
        self.assertEqual(quote_etag('etag'), '"etag"')  # unquoted
        self.assertEqual(quote_etag('"etag"'), '"etag"')  # quoted
        self.assertEqual(quote_etag('W/"etag"'), 'W/"etag"')  # quoted, weak


class HttpDateProcessingTests(unittest.TestCase):
    def test_http_date(self):
        t = 1167616461.0
        self.assertEqual(http_date(t), 'Mon, 01 Jan 2007 01:54:21 GMT')

    def test_parsing_rfc1123(self):
        parsed = parse_http_date('Sun, 06 Nov 1994 08:49:37 GMT')
        self.assertEqual(datetime.utcfromtimestamp(parsed), datetime(1994, 11, 6, 8, 49, 37))

    def test_parsing_rfc850(self):
        parsed = parse_http_date('Sunday, 06-Nov-94 08:49:37 GMT')
        self.assertEqual(datetime.utcfromtimestamp(parsed), datetime(1994, 11, 6, 8, 49, 37))

    def test_parsing_asctime(self):
        parsed = parse_http_date('Sun Nov  6 08:49:37 1994')
        self.assertEqual(datetime.utcfromtimestamp(parsed), datetime(1994, 11, 6, 8, 49, 37))

    def test_parsing_year_less_than_70(self):
        parsed = parse_http_date('Sun Nov  6 08:49:37 0037')
        self.assertEqual(datetime.utcfromtimestamp(parsed), datetime(2037, 11, 6, 8, 49, 37))


class EscapeLeadingSlashesTests(unittest.TestCase):
    def test(self):
        tests = (
            ('//example.com', '/%2Fexample.com'),
            ('//', '/%2F'),
        )
        for url, expected in tests:
            with self.subTest(url=url):
                self.assertEqual(escape_leading_slashes(url), expected)
</output>
````

## Step 7

<details><summary>model reasoning</summary>

```
Now I understand the current behavior. The current code hardcodes:
- year < 70 -> year + 2000
- year >= 70 -> year + 1900

Per RFC 7231: "Recipients of a timestamp value in rfc850-date format, which uses a two-digit year, MUST interpret a timestamp that appears to be more than 50 years in the future as representing the most recent year in the past that had the same last two digits."

So the fix per the PR description: compare versus the current year instead of hardcoding 70.

Implementation: for a 2-digit year (only RFC850 uses 2-digit years based on the regex `__Y2` - yes, only RFC850_DATE uses `\d{2}`), compute the current year. Then:
- If the parsed date (as year 2000 + value or candidate) is more than 50 years in the future → interpret as the most recent year in the past with the same last two digits.

Let me think about how to implement this. The PR says:

"Current logic is hard coded to consider 0-69 to be in 2000-2069, and 70-99 to be 1970-1999, instead of comparing versus the current year."

So the new logic: if year < 100, compare with current year. Something like:

```python
if year < 100:
    now = datetime.datetime.now()  # or something
    # Find the year such that the parsed date is no more than 50 years in the future
    year += 2000
    if year - 50 > current_year:  # more than 50 years in the future
        year -= 100
```

Actually per RFC 7231: "MUST interpret a timestamp that appears to be more than 50 years in the future as representing the most recent year in the past that had the same last two digits."

So for a two-digit year y (0-99), the candidate year is 2000 + y. If 2000 + y is more than 50 years in the future (i.e., 2000 + y > current_year + 50), then use 1900 + y (the most recent year in the past with the same last two digits).

Wait, "the most recent year in the past that had the same last two digits" — if current year is 2025, and y = 99, candidate 2099, which is 74 years in the future, more than 50 → interpret as 1999. That's the most recent year in the past with last two digits "99". Yes, 1900+y works.

But let's consider y = 80, current year 2025: candidate 2080, which is 55 years in the future → more than 50 → interpret as 1980. Correct per the RFC.

y = 40, current year 2025: candidate 2040, 15 years in the future → keep 2040. Correct (not more than 50 years in the future).

y = 74, current year 2025: candidate 2074, 49 years in the future → keep 2074.

y = 75, current year 2025: candidate 2075, 50 years in the future. Is "more than 50 years in the future" at exactly 50? "more than 50 years in the future" → 2075 is 50 years in the future, not more than 50 → keep 2075? Hmm. RFC 2822 says: "If a two-digit year is used and the first digit is 0-3, the year is in the 21st century. If the first digit is 4-9, the year is in the 20th century." Actually RFC 2822 says: "If a two-digit year is used, it is in the 20th century if the digit is 5-9..." Let me not worry about exact edge; I'll follow the RFC 7231 text literally.

"a timestamp that appears to be more than 50 years in the future" — so more than 50 years in the future → treat as past. So if candidate year > current_year + 50 → use past year (candidate - 100).

Let me now check how the actual Django fix was implemented. I recall the actual Django commit: https://github.com/django/django/commit/... In Django 4.0? Let me think. The actual fix (Django ticket #34136?) Hmm. Let me recall... The actual Django fix in django/utils/http.py:

```python
        year = int(m.group('year'))
        if year < 100:
            year += 2000
            if datetime.datetime(year, month, day, hour, min, sec) - datetime.datetime.now() > datetime.timedelta(days=50 * 365.2425):
                year -= 100
```

Hmm, I'm not sure. Let me check the actual current Django source. In modern Django (e.g. 4.2), parse_http_date:

```python
def parse_http_date(date):
    """
    Parse a date format as specified by HTTP RFC7231 section 7.1.1.1.

    The three formats allowed by the RFC are accepted, even if only the first
    one is still in widespread use.

    Return an integer expressed in seconds since the epoch, in UTC.
    """
    # email.utils.parsedate() does the job for RFC1123 dates; unfortunately
    # RFC7231 makes it mandatory to support RFC850 dates too. So we roll
    # our own RFC-compliant parsing.
    for regex in RFC1123_DATE, RFC850_DATE, ASCTIME_DATE:
        m = regex.match(date)
        if m is not None:
            break
    else:
        raise ValueError("%r is not in a valid HTTP date format" % date)
    try:
        year = int(m.group('year'))
        if year < 100:
            # RFC 850 dates use a two-digit year, which means the year could be
            # in the past or the future. Interpret the two-digit year as
            # being in the future if it's less than 70.
            if year < 70:
                year += 2000
            else:
                year += 1900
        ...
```

Hmm, actually that's the old code. Let me look at the current Django master. I remember there was a fix: "Fixed two digit year check in parse_http_date" — ticket #34123? Let me actually check the git log in the repo to see.

Actually, I should just implement the fix per the PR description. Let me check the git log first.
```
</details>

THOUGHT: I understand the current behavior and tests. Let me check the git log for context and look at how the date is used elsewhere.```mswea_bash_command
git log --oneline -3 && git log --oneline -3 -- django/utils/http.py
```

Output:

````
<returncode>0</returncode>
<output>
6a374674a0 SWE-bench
f0adf3b9b7 Fixed #30774 -- Made serialization in migrations use members names for Enums.
e02f67ef2d Doc'd that migrate commmand accepts a unique migration name prefix.
6a374674a0 SWE-bench
4f61810751 Fixed #30747 -- Renamed is_safe_url() to url_has_allowed_host_and_scheme().
73ac9e3f04 Fixed #30677 -- Improved error message for urlencode() and Client when None is passed as data.
</output>
````

## Step 8

<details><summary>model reasoning</summary>

```
Now, let me write a reproduction script to see the issue. The current behavior: year < 70 → 2000s, >= 70 → 1900s. E.g., 'Sun, 06 Nov 50 08:49:37 GMT' would parse to 2050, which is more than 50 years in the future? No wait, 2050 is 25 years in the future from 2025 — that's fine. The problem: e.g. year "37" → 2037 (current logic), but if current year were 2000, 2037 is 37 years in the future — still under 50. Hmm.

Actually the issue with the hardcoded check: if current year is 2070, then year "69" hardcoded to 2069 would be... wait, 2069 is in the past relative to 2070. But hardcoded logic would parse "69" as 2069 which is 1 year in the past — but "69" represents suffix 69, the most recent year in the past with last two digits 69 is 2069 (if current year is < 2119). Hmm.

Actually consider current year 2075: hardcoded logic gives "69" → 2069. But per the RFC rule, a timestamp more than 50 years in the future... "69" → candidate 2069, 6 years in the past — fine, keep.

Consider current year 2040: hardcoded "30" → 2030, 10 years in past. Per RFC: candidate 2030 is 10 years in past, keep. Fine.

The real failing case per the PR: current year e.g. 2023, year "30" → 2030 is 7 years in the future — fine. Hmm, when is the hardcoded check wrong? When it produces a date more than 50 years in the future. E.g., current year 2060: year "50" → candidate 2050 (10 in past) fine... Hmm wait, current year 2060, year "99" → hardcoded 1999. Per RFC: candidate 2099, which is 39 years in the future — not more than 50 — so should be 2099! The hardcoded logic would give 1999, which is wrong.

Also, current year 2023: year "99" → hardcoded 1999, RFC: candidate 2099 is 76 years in the future → interpret as 1999. Correct by coincidence.

And year "40" when current year is 2023: hardcoded 2040. RFC says candidate 2040 is 17 years in the future, fine. When current year is 2010: 2040 is 30 years in future, fine.

So the fix: for two-digit years, compute based on current year. Let me write the fix:

```python
        year = int(m.group('year'))
        if year < 100:
            year += 2000
            # RFC 7231: a timestamp that appears to be more than 50 years in
            # the future should be interpreted as representing the most recent
            # year in the past that had the same last two digits.
            now = datetime.datetime.now()
            if year - now.year > 50:
                year -= 100
```

Hmm, "more than 50 years in the future" — comparing years vs full datetimes. Let me check the actual Django fix. This is ticket... Let me think about what the actual Django fix was. In Django 4.2 (commit e.g. "Fixed #34136 -- Fixed two-digit year parsing in parse_http_date")? I recall the actual code in Django's current utils/http.py:

```python
        year = int(m.group('year'))
        if year < 100:
            # passed a two-digit year, e.g. 01 for 2001
            year += 2000
            if datetime.datetime(year, month, day, hour, min, sec) - datetime.datetime.now() > datetime.timedelta(days=50 * 366):
                year -= 100
```

Hmm, I'm not sure. Let me actually check the actual Django source on my knowledge. I remember Django 5.0's http.py:

Actually let me check the real fix. Django ticket #34260? The PR description says "(last modified by Ad Timmering)". This looks like Django's ticket #35817? Hmm.

I can't browse the web. I'll implement it sensibly. Let me think about the correct semantics per RFC 7231 / RFC 2822:

RFC 2822 says: "The year may be represented by a four-digit year, or by a two-digit... If a two-digit year is used, it represents the century: if the year is less than 50, it's in the 21st century... " Actually RFC 2822's date spec: "a full representation... Two-digit years: if the value is < 50, the first half of the 21st century... " Let me recall precisely: RFC 2822 section 3.3:

"If a two-digit year is used, it must be interpreted as the nearest year in the future or past, specifically: If the value is 0-49, it represents 2000-2049. If 50-99, it represents 1950-1999."

Hmm not exactly. Anyway, the PR references RFC 7231's quote: "Recipients of a timestamp value in rfc850-date format, which uses a two-digit year, MUST interpret a timestamp that appears to be more than 50 years in the future as representing the most recent year in the past that had the same last two digits."

So: two-digit year y. Build candidate year. Take the candidate year as 2000 + y (the nearest 2000s year). Compute the timestamp. If it's more than 50 years in the future (from the current time), then interpret as 1900 + y (most recent year in the past with the same last two digits).

Implementation with current time:

```python
from datetime import datetime, timedelta

year = int(m.group('year'))
if year < 100:
    year += 2000
    result_dt = datetime.datetime(year, month, day, hour, min, sec)
    if result_dt - datetime.datetime.now() > timedelta(days=50 * 365):
        year -= 100
        result_dt = datetime.datetime(year, month, day, hour, min, sec)
```

Hmm, but this is getting complicated since the current code builds `result` after parsing month/day/etc. Maybe better to restructure:

```python
        year = int(m.group('year'))
        if year < 100:
            year += 2000
        month = ...
        ...
        result = datetime.datetime(year, month, day, hour, min, sec)
        if year < 2000 and year >= 1900:  # no wait
```

Let me write it cleanly:

```python
    try:
        year = int(m.group('year'))
        month = MONTHS.index(m.group('mon').lower()) + 1
        day = int(m.group('day'))
        hour = int(m.group('hour'))
        min = int(m.group('min'))
        sec = int(m.group('sec'))
        result = None
        if year < 100:
            # RFC 7231 §7.1.1.1.2: two-digit years (RFC 850); a timestamp
            # more than 50 years in the future is interpreted as the most
            # recent year in the past with the same last two digits.
            year += 2000
            result = datetime.datetime(year, month, day, hour, min, sec)
            if result > datetime.datetime.now() + datetime.timedelta(days=50 * 365.25):
                result = datetime.datetime(year - 100, month, day, hour, min, sec)
        else:
            result = datetime.datetime(year, month, day, hour, min, sec)
        return calendar.timegm(result.utctimetuple())
    except Exception as exc:
        raise ValueError("%r is not a valid date" % date) from exc
```

Wait, there's a subtlety: `datetime.datetime.now()` vs utcnow. Django uses naive datetimes consistently (all naive). The existing code uses `datetime.datetime(...)` naive and `calendar.timegm(result.utctimetuple())` to convert to epoch. Keep that.

Note `result.utctimetuple()` on a naive datetime is fine (treats it as UTC).

What about timezone-aware datetime from "now"? Django has default timezone: `django.utils.timezone.now()` returns aware. Using naive now vs comparing with naive candidate is consistent with the naive approach.

Now, should I use `datetime.now()` or something else? Alternative: compare year only:

```python
now_year = datetime.datetime.now().year
if year - now_year > 50:
    year -= 100
```

That's simpler and arguably equivalent in spirit: "a timestamp that appears to be more than 50 years in the future". A two-digit year candidate `year` would be at least 50 years in the future if `year > now_year + 50`. But the full date comparison is more precise. Hmm.

Actually, the simplest faithful implementation:

```python
        if year < 100:
            year += 2000
            if datetime.datetime(year, month, day, hour, min, sec) > datetime.datetime.now() + datetime.timedelta(days=50 * 365):
                year -= 100
```

Note timedelta with float days works in Python: `timedelta(days=50 * 365)` fine.

Now, "most recent year in the past that had the same last two digits" — with year -= 100, that's the year 100 years earlier, which is in the past? Not necessarily: if current year is 1920... hmm, two-digit year "99" with candidate 2099, minus 100 → 1999. If current year is 2100 (absurd future), then candidate 2099 is in the past already and would not trigger the >50yr-future condition. Fine.

Edge: current year 2023, y=99: candidate 2099 (76 years in future) > now+50yr → 1999. Good.

Edge: current year 2023, y=20: candidate 2020 — in the past, keep. Good.

Edge: current year 2023, y=75: candidate 2075 — 52 years in future > 50 → 1975. Per rule: more than 50 years in the future → yes, 52 > 50 → 1975. Good.

Edge: y=74: candidate 2074 — 51 years in the future → 1974? Hmm, 51 > 50 → yes → 1974. Wait: 2074 - 2023 = 51 > 50 → 1974. Hmm, but is that right? The "50 years in the future" — from now (say June 2023), the date Nov 2074 is 51 years away. Yes > 50. OK.

But actually, comparing just the time portion: birthday edge cases (Nov 6 2023 vs Dec 6)... precise comparison handles it.

Also the year-only comparison could differ at boundaries, but either is defensible. I'll use full datetime comparison to be precise, as the RFC says "a timestamp that appears to be more than 50 years in the future".

Let me also check the tests to see what the test expects: `test_parsing_year_less_than_70` parses 'Sun Nov  6 08:49:37 0037' → expected 2037. With my fix: year 37 → candidate 2037. Now 2025-ish, 2037 is 12 years in future, keep. → datetime(2037, 11, 6). Good, passes. (Note: the ASCTIME regex year is `\d{4}` so "0037" → year 37, which is < 100 → two-digit logic.)

Wait, ASCTIME_DATE regex uses __Y = `\d{4}` so '0037' matches with group year = '0037' → int 37 < 100. OK, so year < 100 branch applies. Good.

Also RFC850_DATE uses __Y2 = `\d{2}` — year group like '94' → 94 < 100 → 1994. Good.

Now let me also check existing behavior of RFC850 with the year comparison: e.g., 'Sunday, 06-Nov-94 08:49:37 GMT' → 1994. Candidate 2094, > 50 years in future? 2094 - 2025 = 69 > 50 → 1994. Good, still 1994. 

And test_parsing_rfc850 expects datetime(1994, 11, 6, 8, 49, 37). Good.

Now let me create a reproduction script and the fix. Let me first write the repro script.

Also, note the naive datetime vs now: current code uses naive datetimes everywhere and calendar.timegm. `datetime.now()` returns local time naive — mixing local time with UTC... The RFC850/asctime parsing result is intended as UTC. Using `datetime.now()` local could be off by a timezone. Better to use `datetime.utcnow()`? Hmm, but Django is in deprecation zone... Let me check what imports http.py has: `import datetime`. So `datetime.datetime.now()`. 

For consistency with the rest of the module (naive UTC via calendar.timegm), maybe use `datetime.datetime.utcnow()`. In modern Django, `datetime.utcnow()` is deprecated in 3.12+... Actually `datetime.datetime.utcnow()` is deprecated since Python 3.12. But the codebase may target older Pythons. Let me check what Python version is in the environment and what Django version this is.

Let me check setup/pyproject for supported versions. Actually let me just check the python version in the environment.
```
</details>

THOUGHT: Let me check the Python version and the Django version in this repo, then write a reproduction script showing the bug with two-digit years.```mswea_bash_command
python --version 2>&1; python -c "import django; print(django.__version__)" 2>&1 | head -2
```

Output:

````
<returncode>0</returncode>
<output>
Python 3.11.5
3.1
</output>
````

## Step 9: format error

The model wrote:

````
THOUGHT: Django 3.1 on Python 3.11. Let me write a reproduction script showing the incorrect two-digit year parsing.```mswea_bash_command
cat > /tmp/repro.py << 'EOF'\nimport datetime\nfrom django.utils.http import parse_http_date\n\ndef show(date):\n    try:\n        parsed = parse_http_date(date)\n        print(repr(date), '->', datetime.datetime.utcfromtimestamp(parsed))\n    except Exception as e:\n        print(repr(date), '-> ERROR:', e)\n\nshow('Sunday, 06-Nov-94 08:49:37 GMT')\nshow('Sun, 06 Nov 94 08:49:37 GMT') if False else None\nshow('Sun Nov  6 08:49:37 0037')\n# Cases that expose the bug: two-digit years that per RFC 7231 must be\n# interpreted as the most recent PAST year with same last two digits\nimport datetime as dt\nprint('current year:', dt.datetime.now().year)\nshow('Sunday, 06-Nov-99 08:49:37 GMT')  # candidate 2099, >50yr future -> 1999\nshow('Sunday, 06-Nov-75 08:49:37 GMT')  # candidate 2075, >50yr future? -> 1975 or keep\nshow('Sunday, 06-Nov-74 08:49:37 GMT')\nshow('Sunday, 06-Nov-69 08:49:37 GMT')  # candidate 2069 -> keep\nEOF\npython /tmp/repro.py\n```
````

The harness replied:

````
Format error:

<error>
Expected exactly 1 action, found 0.
</error>

Here is general guidance on how to format your response:

Please always provide EXACTLY ONE action in triple backticks, found 0 actions.

Please format your action in triple backticks as shown in <response_example>.

<response_example>
Here are some thoughts about why you want to perform the action.

```mswea_bash_command
<action>
```
</response_example>

If you have completed your assignment, please consult the first message about how to
submit your solution (you will not be able to continue working on this task after that).
````

## Step 10: format error

The model wrote:

````
THOUGHT: Python 3.11.5 and Django 3.1. Now let me write a reproduction script demonstrating the bug: a two-digit year that is more than 50 years in the future should be interpreted as the most recent year in the past, but the current hardcoded 70-year threshold doesn't do that.```mswea_bash_command
cat > /tmp/repro.py << 'EOF'\nimport datetime\nfrom django.utils.http import parse_http_date\n\nnow = datetime.datetime.now()\nprint(\"current year:\", now.year)\n# RFC850 two-digit year: 99 -> candidate 2099, should be > 50 yrs in future -> 1999\nprint(parse_http_date('Sunday, 06-Nov-99 08:49:37 GMT'))\nprint(datetime.datetime.utcfromtimestamp(parse_http_date('Sunday, 06-Nov-99 08:49:37 GMT')))\n# year 20 -> candidate 2020, in past relative to now? currently 2025-ish, fine\nprint(datetime.datetime.utcfromtimestamp(parse_http_date('Sunday, 06-Nov-20 08:49:37 GMT')))\n# ASCTIME with two-digit-ish year 0037\nprint(datetime.datetime.utcfromtimestamp(parse_http_date('Sun Nov  6 08:49:37 0037')))\nEOF\npython /tmp/repro.py\n```
````

The harness replied:

````
Format error:

<error>
Expected exactly 1 action, found 0.
</error>

Here is general guidance on how to format your response:

Please always provide EXACTLY ONE action in triple backticks, found 0 actions.

Please format your action in triple backticks as shown in <response_example>.

<response_example>
Here are some thoughts about why you want to perform the action.

```mswea_bash_command
<action>
```
</response_example>

If you have completed your assignment, please consult the first message about how to
submit your solution (you will not be able to continue working on this task after that).
````

## Step 11: format error

The model wrote:

````
THOUGHT: I'm on Django 3.1 with Python 3.11. Let me create a reproduction script demonstrating the two-digit year bug and run it.```mswea_bash_command
cat > /tmp/repro.py << 'EOF'\nimport datetime\nfrom django.utils.http import parse_http_date\n\n# Current year context: test various two-digit years\nnow = datetime.datetime.now()\nprint('current year:', now.year)\nfor y in ['20', '40', '70', '75', '80', '90', '99']:\n    try:\n        parsed = parse_http_date('Sunday, 06-Nov-%s 08:49:37 GMT' % y)\n        print(y, '->', datetime.datetime.utcfromtimestamp(parsed))\n    except Exception as e:\n        print(y, 'ERROR', e)\nEOF\npython /tmp/repro.py\n```
````

The harness replied:

````
Format error:

<error>
Expected exactly 1 action, found 0.
</error>

Here is general guidance on how to format your response:

Please always provide EXACTLY ONE action in triple backticks, found 0 actions.

Please format your action in triple backticks as shown in <response_example>.

<response_example>
Here are some thoughts about why you want to perform the action.

```mswea_bash_command
<action>
```
</response_example>

If you have completed your assignment, please consult the first message about how to
submit your solution (you will not be able to continue working on this task after that).
````

## No patch submitted
