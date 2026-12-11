# django__django-12050: resolved

django/django · difficulty 15 min - 1 hour · 53 steps · 9078 output tokens · 204.7 s · exit `Submitted`

## Task

Query.resolve_lookup_value coerces value of type list to tuple
Description
	
Changes introduced in #30687 cause an input value list to be coerced to tuple breaking exact value queries. This affects ORM field types that are dependent on matching input types such as PickledField.
The expected iterable return type should match input iterable type.

## Step 1

<details><summary>model reasoning</summary>

```
Let me start by understanding the issue described in the PR description:

1. The issue is about `Query.resolve_lookup_value` coercing a value of type `list` to `tuple`
2. This breaks exact value queries
3. It affects ORM field types that depend on matching input types such as `PickledField`
4. The expected iterable return type should match input iterable type

This is related to SQLAlchemy based on the context. Let me explore the codebase to understand the structure and find the relevant files.
```
</details>

<format_example>
THOUGHT: I need to understand the codebase structure first. Let me explore the current directory to find relevant files related to the issue about Query.resolve_lookup_value coercing list to tuple.
</format_example>
<format_example>
```mswea_bash_command
ls -la
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
total 172
drwxrwxrwx  11 root root  4096 Aug 13 01:06 .
drwxr-xr-x   1 root root  4096 Dec 10 22:57 ..
-rw-r--r--   1 root root   782 Aug 13 01:05 .editorconfig
-rw-r--r--   1 root root    86 Aug 13 01:05 .eslintignore
-rw-r--r--   1 root root  1165 Aug 13 01:05 .eslintrc
drwxrwxrwx   8 root root  4096 Aug 13 01:06 .git
-rw-r--r--   1 root root   297 Aug 13 01:05 .gitattributes
-rw-r--r--   1 root root   353 Aug 13 01:05 .gitignore
-rw-r--r--   1 root root   164 Aug 13 01:05 .hgignore
drwxrwxrwx   2 root root  4096 Aug 13 01:05 .tx
-rw-r--r--   1 root root 36806 Aug 13 01:05 AUTHORS
-rw-r--r--   1 root root  1115 Aug 13 01:05 CONTRIBUTING.rst
drwxr-xr-x   2 root root  4096 Aug 13 01:06 Django.egg-info
-rw-r--r--   1 root root    51 Aug 13 01:05 FUNDING.yml
-rw-r--r--   1 root root   353 Aug 13 01:05 Gruntfile.js
-rw-r--r--   1 root root   236 Aug 13 01:05 INSTALL
-rw-r--r--   1 root root  1552 Aug 13 01:05 LICENSE
-rw-r--r--   1 root root 13221 Aug 13 01:05 LICENSE.python
-rw-r--r--   1 root root   307 Aug 13 01:05 MANIFEST.in
-rw-r--r--   1 root root  1900 Aug 13 01:05 README.rst
drwxrwxrwx  19 root root  4096 Aug 13 01:06 django
drwxrwxrwx  13 root root  4096 Aug 13 01:05 docs
drwxrwxrwx   2 root root  4096 Aug 13 01:05 extras
drwxrwxrwx   5 root root  4096 Aug 13 01:05 js_tests
-rw-r--r--   1 root root   347 Aug 13 01:05 package.json
drwxrwxrwx   2 root root  4096 Aug 13 01:05 scripts
-rw-r--r--   1 root root  2080 Aug 13 01:05 setup.cfg
-rw-r--r--   1 root root  2368 Aug 13 01:05 setup.py
drwxrwxrwx 212 root root 12288 Aug 13 01:05 tests
-rw-r--r--   1 root root  1535 Aug 13 01:05 tox.ini
</output>
````

## Step 2

<details><summary>model reasoning</summary>

```
This appears to be a Django repository. Let me explore the structure to understand the issue better. The PR description mentions:
- Query.resolve_lookup_value coerces value of type list to tuple
- Changes in #30687 caused input value list to be coerced to tuple breaking exact value queries
- This affects ORM field types dependent on matching input types such as PickledField
- The expected iterable return type should match input iterable type

Let me look at the django directory structure and find relevant files related to query resolution.
```
</details>

<format_example>
```mswea_bash_command
find django -name "*.py" | head -50
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
django/bin/django-admin.py
django/views/csrf.py
django/views/generic/base.py
django/views/generic/edit.py
django/views/generic/list.py
django/views/generic/dates.py
django/views/generic/detail.py
django/views/generic/__init__.py
django/views/decorators/cache.py
django/views/decorators/vary.py
django/views/decorators/gzip.py
django/views/decorators/csrf.py
django/views/decorators/clickjacking.py
django/views/decorators/http.py
django/views/decorators/debug.py
django/views/decorators/__init__.py
django/views/i18n.py
django/views/static.py
django/views/debug.py
django/views/__init__.py
django/views/defaults.py
django/http/request.py
django/http/multipartparser.py
django/http/cookie.py
django/http/response.py
django/http/__init__.py
django/conf/locale/es_CO/formats.py
django/conf/locale/es_CO/__init__.py
django/conf/locale/he/formats.py
django/conf/locale/he/__init__.py
django/conf/locale/it/formats.py
django/conf/locale/it/__init__.py
django/conf/locale/kn/formats.py
django/conf/locale/kn/__init__.py
django/conf/locale/ca/formats.py
django/conf/locale/ca/__init__.py
django/conf/locale/es_MX/formats.py
django/conf/locale/es_MX/__init__.py
django/conf/locale/fy/formats.py
django/conf/locale/fy/__init__.py
django/conf/locale/ga/formats.py
django/conf/locale/ga/__init__.py
django/conf/locale/ro/formats.py
django/conf/locale/ro/__init__.py
django/conf/locale/de_CH/formats.py
django/conf/locale/de_CH/__init__.py
django/conf/locale/sk/formats.py
django/conf/locale/sk/__init__.py
django/conf/locale/lt/formats.py
django/conf/locale/lt/__init__.py
</output>
````

## Step 3

<details><summary>model reasoning</summary>

```
This is a Django repository. Let me look for files related to the issue. The issue mentions "Query.resolve_lookup_value coerces value of type list to tuple" and that it breaks exact value queries, affecting ORM field types like PickledField. Let me search for files related to query resolution, lookups, and PickledField.
```
</details>

<format_example>
```mswea_bash_command
grep -r "resolve_lookup_value" django/ --include="*.py" | head -30
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
django/db/models/sql/query.py:    def resolve_lookup_value(self, value, can_reuse, allow_joins, simple_col):
django/db/models/sql/query.py:        value = self.resolve_lookup_value(value, can_reuse, allow_joins, simple_col)
</output>
````

## Step 4

<details><summary>model reasoning</summary>

```
Found it. Let me look at the `resolve_lookup_value` method in `django/db/models/sql/query.py`.
```
</details>

<format_example>
```mswea_bash_command
grep -n "resolve_lookup_value" django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
1053:    def resolve_lookup_value(self, value, can_reuse, allow_joins, simple_col):
1258:        value = self.resolve_lookup_value(value, can_reuse, allow_joins, simple_col)
</output>
````

## Step 5

<details><summary>model reasoning</summary>

```
Let me look at the `resolve_lookup_value` method in detail to understand what's happening.
```
</details>

<format_example>
```mswea_bash_command
sed -n '1050,1100p' django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
            sql = '(%s)' % sql
        return sql, params

    def resolve_lookup_value(self, value, can_reuse, allow_joins, simple_col):
        if hasattr(value, 'resolve_expression'):
            kwargs = {'reuse': can_reuse, 'allow_joins': allow_joins}
            if isinstance(value, F):
                kwargs['simple_col'] = simple_col
            value = value.resolve_expression(self, **kwargs)
        elif isinstance(value, (list, tuple)):
            # The items of the iterable may be expressions and therefore need
            # to be resolved independently.
            resolved_values = []
            for sub_value in value:
                if hasattr(sub_value, 'resolve_expression'):
                    if isinstance(sub_value, F):
                        resolved_values.append(sub_value.resolve_expression(
                            self, reuse=can_reuse, allow_joins=allow_joins,
                            simple_col=simple_col,
                        ))
                    else:
                        resolved_values.append(sub_value.resolve_expression(
                            self, reuse=can_reuse, allow_joins=allow_joins,
                        ))
                else:
                    resolved_values.append(sub_value)
            value = tuple(resolved_values)
        return value

    def solve_lookup_type(self, lookup):
        """
        Solve the lookup type from the lookup (e.g.: 'foobar__id__icontains').
        """
        lookup_splitted = lookup.split(LOOKUP_SEP)
        if self.annotations:
            expression, expression_lookups = refs_expression(lookup_splitted, self.annotations)
            if expression:
                return expression_lookups, (), expression
        _, field, _, lookup_parts = self.names_to_path(lookup_splitted, self.get_meta())
        field_parts = lookup_splitted[0:len(lookup_splitted) - len(lookup_parts)]
        if len(lookup_parts) > 1 and not field_parts:
            raise FieldError(
                'Invalid lookup "%s" for model %s".' %
                (lookup, self.get_meta().model.__name__)
            )
        return lookup_parts, field_parts, False

    def check_query_object_type(self, value, opts, field):
        """
        Check whether the object passed while querying is of the correct type.
        If not, raise a ValueError specifying the wrong object.
</output>
````

## Step 6

<details><summary>model reasoning</summary>

```
Now I can see the `resolve_lookup_value` method. The issue is on line 1083-1087 where it converts the value to a tuple:

```python
elif isinstance(value, (list, tuple)):
    # The items of the iterable may be expressions and therefore need
    # to be resolved independently.
    resolved_values = []
    for sub_value in value:
        if hasattr(sub_value, 'resolve_expression'):
            if isinstance(sub_value, F):
                resolved_values.append(sub_value.resolve_expression(
                    self, reuse=can_reuse, allow_joins=allow_joins,
                    simple_col=simple_col,
                ))
            else:
                resolved_values.append(sub_value.resolve_expression(
                    self, reuse=can_reuse, allow_joins=allow_joins,
                ))
        else:
            resolved_values.append(sub_value)
    value = tuple(resolved_values)  # <-- This is the problem!
```

The problem is that when the input value is a `list`, it's being converted to a `tuple`, which breaks exact value queries that depend on matching input types (like `PickledField`).

The PR description says:
- "Changes introduced in #30687 cause an input value list to be coerced to tuple breaking exact value queries."
- "This affects ORM field types that are dependent on matching input types such as PickledField."
- "The expected iterable return type should match input iterable type."

So the fix should preserve the original type - if a list is passed, return a list; if a tuple is passed, return a tuple.

Let me also check if there are any tests related to this to understand the expected behavior better.
```
</details>

Now I can see the issue. The `resolve_lookup_value` method at line 1083-1087 converts any iterable (list or tuple) to a tuple with `value = tuple(resolved_values)`. This breaks exact value queries that depend on matching input types like `PickledField`.

Let me look for related tests to understand the expected behavior better.
<format_example>
```mswea_bash_command
grep -r "PickledField" tests/ --include="*.py" | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 7

<details><summary>model reasoning</summary>

```
Let me search for PickledField in the codebase.
```
</details>

<format_example>
```mswea_bash_command
grep -r "PickledField" . --include="*.py" | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

<details><summary>model reasoning</summary>

```
No PickledField found. Let me search for tests related to lookup value resolution or list/tuple coercion.
```
</details>

<format_example>
```mswea_bash_command
grep -r "resolve_lookup_value" tests/ --include="*.py" | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 9

<details><summary>model reasoning</summary>

```
Let me search for tests related to lookup values or list coercion.
```
</details>

<format_example>
```mswea_bash_command
grep -r "list" tests/test_lookup*.py --include="*.py" 2>/dev/null | head -20 || grep -r "exact" tests/test_query.py --include="*.py" | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 10

<details><summary>model reasoning</summary>

```
Let me search for tests related to lookups and value handling to understand the issue better.
```
</details>

<format_example>
```mswea_bash_command
grep -rn "exact" tests/test_query.py | head -30
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
grep: tests/test_query.py: No such file or directory
</output>
````

## Step 11

<details><summary>model reasoning</summary>

```
Let me find the test files structure.
```
</details>

<format_example>
```mswea_bash_command
find tests -name "*.py" | head -30
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
tests/cache/tests.py
tests/cache/liberal_backend.py
tests/cache/models.py
tests/cache/__init__.py
tests/cache/closeable_cache.py
tests/conditional_processing/tests.py
tests/conditional_processing/views.py
tests/conditional_processing/urls.py
tests/conditional_processing/__init__.py
tests/fixtures_model_package/tests.py
tests/fixtures_model_package/models/__init__.py
tests/fixtures_model_package/__init__.py
tests/m2m_signals/tests.py
tests/m2m_signals/models.py
tests/m2m_signals/__init__.py
tests/m2m_multiple/tests.py
tests/m2m_multiple/models.py
tests/m2m_multiple/__init__.py
tests/db_typecasts/tests.py
tests/db_typecasts/__init__.py
tests/queryset_pickle/tests.py
tests/queryset_pickle/models.py
tests/queryset_pickle/__init__.py
tests/multiple_database/tests.py
tests/multiple_database/models.py
tests/multiple_database/routers.py
tests/multiple_database/__init__.py
tests/humanize_tests/tests.py
tests/humanize_tests/__init__.py
tests/httpwrappers/tests.py
</output>
````

## Step 12

<details><summary>model reasoning</summary>

```
Let me look at the test structure and find tests related to lookups or queries.
```
</details>

<format_example>
```mswea_bash_command
find tests -name "*.py" | xargs grep -l "resolve_lookup" 2>/dev/null
```
</format_example>

Output:

````
<returncode>123</returncode>
<output>
</output>
````

## Step 13

<details><summary>model reasoning</summary>

```
Let me search for tests related to lookups and values more broadly.
```
</details>

<format_example>
```mswea_bash_command
find tests -name "*.py" | xargs grep -l "lookup_value\|exact.*value\|list.*tuple" 2>/dev/null | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
tests/admin_filters/tests.py
tests/backends/base/test_base.py
tests/ordering/models.py
tests/gis_tests/rasterapp/test_rasterfield.py
tests/gis_tests/test_data.py
tests/gis_tests/geos_tests/test_geos.py
tests/model_indexes/tests.py
tests/auth_tests/test_checks.py
tests/modeladmin/test_checks.py
tests/test_utils/tests.py
tests/forms_tests/tests/test_formsets.py
tests/forms_tests/widget_tests/test_selectdatewidget.py
tests/migrations/test_writer.py
tests/mail/tests.py
tests/invalid_models_tests/test_ordinary_fields.py
tests/invalid_models_tests/test_models.py
tests/template_tests/filter_tests/test_dictsort.py
tests/template_tests/filter_tests/test_dictsortreversed.py
tests/postgres_tests/test_indexes.py
tests/postgres_tests/test_constraints.py
</output>
````

## Step 14

<details><summary>model reasoning</summary>

```
Let me search for tests related to the issue with list/tuple coercion and lookups.
```
</details>

<format_example>
```mswea_bash_command
grep -rn "tuple(" tests/ --include="*.py" | grep -i "resolve\|lookup" | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
tests/admin_filters/tests.py:994:    def test_fieldlistfilter_underscorelookup_tuple(self):
</output>
````

## Step 15

<details><summary>model reasoning</summary>

```
Let me look at the issue more carefully. The PR description says:

"Changes introduced in #30687 cause an input value list to be coerced to tuple breaking exact value queries. This affects ORM field types that are dependent on matching input types such as PickledField. The expected iterable return type should match input iterable type."

So the issue is in `resolve_lookup_value` method in `django/db/models/sql/query.py`. The problem is that it converts any list or tuple to a tuple, but it should preserve the original type (list vs tuple).

Let me check the git log to understand what #30687 changed.
```
</details>

<format_example>
```mswea_bash_command
git log --oneline --all | head -30
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
23dc82e2db SWE-bench
b93a0e34d9 Refs #29926 -- Doc'd Python 3.8 compatibility in Django 2.2.x.
30359496a3 Added stub release notes for 2.2.8 release.
6a04e69e68 Fixed #30828 -- Added how to remove/insert many-to-many relations in bulk to the database optimization docs.
4b78546ef1 Fixed #30405 -- Fixed source code mismatch crash in ExceptionReporter.
e8de188c06 Refs #30405 -- Added ExceptionReporter._get_source().
6e2f05b2e3 Fixed #30967 -- Fixed TrigramTest failures on PostgreSQL 12+.
08c0d8b16b Fixed typo in docs/topics/files.txt.
2282d9f2e5 Fixed #30252 -- Clarified need to reopen forms.fields.ImageField.image file to access raw image data.
4cec3cc82a Fixed #30977 -- Optimized PasswordResetForm.save() a bit.
4cb15450ad Fixed #30958 -- Used a clearer example in the Cast() docs.
85efc14a2e Fixed #30948 -- Changed packaging to use declarative config in setup.cfg.
eee4da3b57 Refs #30948 -- Updated install instructions to use pip instead of setup.py.
a32f983be8 Doc'd archiving historical branches as git tags.
153c7956f8 Fixed #24858 -- Added support for get_FOO_display() to ArrayField and RangeFields.
8058d9d7ad Fixed #30955 -- Doc'd that only concrete base models are stored in historical models bases.
6d590bcf1f Fixed #30961 -- Fixed spaces in columns list SQL generated for indexes.
d5af43c8d1 Refs #30961 -- Added tests for columns list SQL generated for indexes.
58c1acb1d6 Updated Python license for 2019.
7b915ba8e8 Clarified that license is BSD 3-Clause in package metadata.
02983c5242 Fixed #30943 -- Added BloomIndex to django.contrib.postgres.
26554cf5d1 Fixed #29983 -- Replaced os.path() with pathlib.Path in project template and docs.
77aa74cb70 Refs #29983 -- Added support for using pathlib.Path in all settings.
367634f976 Replaced 'n_' prefix with 'number_of_' in docs/topics/db/queries.txt.
cc5622ec8c Fixed #30865 -- Doc'd that not all DATABASES['OPTIONS'] are passed to command-line client.
39791c8e6d Harmonized Windows checks in tests to a single style.
e3c2fae4cd Adjusted expected exception message for Windows.
4c45b627f8 Removed unused import of ACTION_CHECKBOX_NAME in django.contrib.admin.
e651b3095c Fixed #15742 -- Fixed an example of collecting selected objects in ModelAdmin.actions docs.
74f2a58b3a Refs #29983 -- Added tests for FileBasedCache pathlib support.
</output>
````

## Step 16

<details><summary>model reasoning</summary>

```
Let me look at the git log to see if there's a commit related to #30687 that introduced the change mentioned in the PR description.
```
</details>

<format_example>
```mswea_bash_command
git log --oneline --all | grep -i "30687\|lookup\|coerce\|tuple" | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
47379d027b Fixed #30095 -- Fixed system check for RangeField/ArrayField.choices with lists and tuples.
b9fe7f9294 Fixed #30947 -- Changed tuples to lists in model Meta options in django.contrib modules.
e5cacb1f47 Refs #30947 -- Changed tuples to lists in model Meta options examples in docs.
31174031f1 Fixed #30841 -- Deprecated using non-boolean values for isnull lookup.
3a8af298b9 Fixed #30890 -- Added MariaDB support for the relate lookup.
1c5ec221a4 Fixed #30562 -- Doc'd MariaDB support for GIS spatial lookups.
440603a4bc Refs #28436 -- Corrected docs regarding MySQL support of distance lookups.
5becb36a79 Refs #22423 -- Corrected crosses lookup support on MySQL in documentation.
7d1bf29977 Fixed #30826 -- Fixed crash of many JSONField lookups when one hand side is key transform.
8ed6788aa4 Fixed #30821 -- Added ExtractIsoWeekYear database function and iso_week_day lookup.
d9881a025c Fixed #29915 -- Added support for values with hyphens to pattern lookups for UUIDField on backends without UUID datatype.
343afa7880 Refs #29915 -- Doc'd limitation of using pattern lookups with UUIDField on PostgreSQL.
485f65b3c0 Refs #29915 -- Added tests for using pattern lookups with values without hyphens for UUIDField.
0719edcd5f Fixed #30771 -- Fixed exact lookup against queries with selected columns.
13a8884a08 Fixed #30739 -- Fixed exclusion of multi-valued lookup against outer rhs.
600628f8f0 Refs #28442 -- Adjusted related lookups handling of expression rhs.
d275fd04f3 Refs #25367 -- Simplified OrderBy and Lookup by using Case() instead of RawSQL() on Oracle.
29adcd215f Fixed #30733 -- Doc'd that datetime lookups require time zone definitions in the database.
bb9e82f274 Fixed #29955 -- Added support for distance expression to the dwithin lookup.
521308e575 Fixed #30715 -- Fixed crash of ArrayField lookups on ArrayAgg annotations over AutoField.
</output>
````

## Step 17

<details><summary>model reasoning</summary>

```
Let me look at the commit #30687 that was mentioned in the PR description to understand what changes were made.
```
</details>

<format_example>
```mswea_bash_command
git log --oneline --all | grep "30687"
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
8a281aa7fe Fixed #30687 -- Fixed using of OuterRef() expressions in distance lookups.
0150830687 Fixed #21710 -- Documented User.get_short_name()
</output>
````

## Step 18

<details><summary>model reasoning</summary>

```
Let me check that commit that fixed #30687 to understand what changes were made that caused the issue.
```
</details>

<format_example>
```mswea_bash_command
git show 8a281aa7fe --stat
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
commit 8a281aa7fe76a9da2284f943964a9413697cff1f
Author: Andrew Brown <brownan@gmail.com>
Date:   Wed Aug 7 12:54:40 2019 -0400

    Fixed #30687 -- Fixed using of OuterRef() expressions in distance lookups.

 django/db/models/sql/query.py    | 12 +++++++++---
 tests/gis_tests/distapp/tests.py | 12 +++++++++++-
 2 files changed, 20 insertions(+), 4 deletions(-)
</output>
````

## Step 19

<details><summary>model reasoning</summary>

```
Let me see what changes were made in that commit.
```
</details>

<format_example>
```mswea_bash_command
git show 8a281aa7fe
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
commit 8a281aa7fe76a9da2284f943964a9413697cff1f
Author: Andrew Brown <brownan@gmail.com>
Date:   Wed Aug 7 12:54:40 2019 -0400

    Fixed #30687 -- Fixed using of OuterRef() expressions in distance lookups.

diff --git a/django/db/models/sql/query.py b/django/db/models/sql/query.py
index 1849d42081..4ad1fb3f36 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -1054,15 +1054,21 @@ class Query(BaseExpression):
         elif isinstance(value, (list, tuple)):
             # The items of the iterable may be expressions and therefore need
             # to be resolved independently.
+            resolved_values = []
             for sub_value in value:
                 if hasattr(sub_value, 'resolve_expression'):
                     if isinstance(sub_value, F):
-                        sub_value.resolve_expression(
+                        resolved_values.append(sub_value.resolve_expression(
                             self, reuse=can_reuse, allow_joins=allow_joins,
                             simple_col=simple_col,
-                        )
+                        ))
                     else:
-                        sub_value.resolve_expression(self, reuse=can_reuse, allow_joins=allow_joins)
+                        resolved_values.append(sub_value.resolve_expression(
+                            self, reuse=can_reuse, allow_joins=allow_joins,
+                        ))
+                else:
+                    resolved_values.append(sub_value)
+            value = tuple(resolved_values)
         return value
 
     def solve_lookup_type(self, lookup):
diff --git a/tests/gis_tests/distapp/tests.py b/tests/gis_tests/distapp/tests.py
index 67558582dc..d84e829868 100644
--- a/tests/gis_tests/distapp/tests.py
+++ b/tests/gis_tests/distapp/tests.py
@@ -6,7 +6,7 @@ from django.contrib.gis.db.models.functions import (
 from django.contrib.gis.geos import GEOSGeometry, LineString, Point
 from django.contrib.gis.measure import D  # alias for Distance
 from django.db import NotSupportedError, connection
-from django.db.models import F, Q
+from django.db.models import Exists, F, OuterRef, Q
 from django.test import TestCase, skipIfDBFeature, skipUnlessDBFeature
 
 from ..utils import (
@@ -224,6 +224,16 @@ class DistanceTest(TestCase):
         with self.assertRaisesMessage(ValueError, msg):
             AustraliaCity.objects.filter(point__distance_lte=(Point(0, 0), D(m=100))).exists()
 
+    @skipUnlessDBFeature('supports_dwithin_lookup')
+    def test_dwithin_subquery(self):
+        """dwithin lookup in a subquery using OuterRef as a parameter."""
+        qs = CensusZipcode.objects.annotate(
+            annotated_value=Exists(SouthTexasCity.objects.filter(
+                point__dwithin=(OuterRef('poly'), D(m=10)),
+            ))
+        ).filter(annotated_value=True)
+        self.assertEqual(self.get_names(qs), ['77002', '77025', '77401'])
+
 
 '''
 =============================
</output>
````

## Step 20

<details><summary>model reasoning</summary>

```
Now I understand the issue. The commit 8a281aa7fe modified `resolve_lookup_value` to convert all list/tuple values to tuples. This was done to fix issue #30687, but it introduced a regression where exact value queries that depend on matching input types (like `PickledField`) are broken because the input type is changed from list to tuple.

The problem is in this code:
```python
elif isinstance(value, (list, tuple)):
    # The items of the iterable may be expressions and therefore need
    # to be resolved independently.
    resolved_values = []
    for sub_value in value:
        if hasattr(sub_value, 'resolve_expression'):
            ...
        else:
            resolved_values.append(sub_value)
    value = tuple(resolved_values)  # This converts list to tuple!
return value
```

The fix should preserve the original type of the iterable (list vs tuple). If the input is a list, the output should be a list. If the input is a tuple, the output should be a tuple.

Let me write a test script to verify the issue first, then fix it.
```
</details>

Now I understand the issue. The commit 8a281aa7fe modified `resolve_lookup_value` to convert all list/tuple values to tuples. This was intended to fix issue #30687, but it breaks exact value queries that depend on matching input types (like `PickledField`).

The problem is that the code always converts to `tuple(resolved_values)`, but it should preserve the original type (list vs tuple).

Let me first create a test script to reproduce the issue:
<format_example>
```mswea_bash_command
cat > /tmp/test_issue.py << 'EOF'
import django
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tests.settings')

# Minimal Django setup
import django.conf
django.conf.settings.configure(
    DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
    INSTALLED_APPS=['django.contrib.contenttypes', 'django.contrib.auth'],
    DEFAULT_AUTO_FIELD='django.db.models.BigAutoField',
)
django.setup()

from django.db import models
from django.db.models import Q, F

# Create a simple model with a PickledField-like behavior
class TestModel(models.Model):
    name = models.CharField(max_length=100)
    data = models.JSONField(default=dict)
    
    class Meta:
        app_label = 'tests'

# Try to use exact lookup with a list value
# This should preserve the list type but currently converts to tuple

# Let's test the resolve_lookup_value behavior directly
from django.db.models.sql.query import Query
from django.db.models import Expression

# Create a simple test
print("Testing resolve_lookup_value with list vs tuple...")

# Test with list
list_val = [1, 2, 3]
# Test with tuple  
tuple_val = (1, 2, 3)

print(f"List input: {list_val}, Type: {type(list_val)}")
print(f"Tuple input: {tuple_val}, Type: {type(tuple_val)}")

# The issue: resolve_lookup_value always converts to tuple
# This breaks exact lookups that depend on type matching
EOF
python /tmp/test_issue.py
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/tmp/test_issue.py", line 1, in <module>
    import django
ModuleNotFoundError: No module named 'django'
</output>
````

## Step 21

<details><summary>model reasoning</summary>

```
Let me set up the environment properly.
```
</details>

<format_example>
```mswea_bash_command
export PYTHONPATH=/testbed:$PYTHONPATH && python /tmp/test_issue.py
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/tmp/test_issue.py", line 12, in <module>
    django.setup()
  File "/testbed/django/__init__.py", line 16, in setup
    from django.urls import set_script_prefix
  File "/testbed/django/urls/__init__.py", line 1, in <module>
    from .base import (
  File "/testbed/django/urls/base.py", line 3, in <module>
    from asgiref.local import Local
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 22

<details><summary>model reasoning</summary>

```
Let me install the required packages first.
```
</details>

<format_example>
```mswea_bash_command
pip install asgiref 2>&1 | tail -3
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f7a90b39110>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
ERROR: Could not find a version that satisfies the requirement asgiref (from versions: none)
ERROR: No matching distribution found for asgiref
</output>
````

## Step 23

<details><summary>model reasoning</summary>

```
Let me check what's already installed in the environment and find a better way to test this.
```
</details>

<format_example>
```mswea_bash_command
pip list 2>/dev/null | head -30
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
Package                 Version
----------------------- ----------
archspec                0.2.1
boltons                 23.0.0
Brotli                  1.0.9
certifi                 2023.11.17
cffi                    1.16.0
charset-normalizer      2.0.4
conda                   23.11.0
conda-content-trust     0.2.0
conda-libmamba-solver   23.12.0
conda-package-handling  2.2.0
conda_package_streaming 0.9.0
cryptography            41.0.7
distro                  1.8.0
idna                    3.4
jsonpatch               1.32
jsonpointer             2.1
libmambapy              1.5.3
menuinst                2.0.1
packaging               23.1
pip                     23.3.1
platformdirs            3.10.0
pluggy                  1.0.0
pycosat                 0.6.6
pycparser               2.21
pyOpenSSL               23.2.0
PySocks                 1.7.1
requests                2.31.0
ruamel.yaml             0.17.21
</output>
````

## Step 24

<details><summary>model reasoning</summary>

```
Let me try a simpler approach - just directly test the `resolve_lookup_value` method with a simple Python script that doesn't require full Django setup.
```
</details>

<format_example>
```mswea_bash_command
cat > /tmp/test_resolve.py << 'EOF'
# Test resolve_lookup_value behavior directly
def resolve_lookup_value(value, can_reuse, allow_joins, simple_col):
    if hasattr(value, 'resolve_expression'):
        kwargs = {'reuse': can_reuse, 'allow_joins': allow_joins}
        if isinstance(value, F):
            kwargs['simple_col'] = simple_col
        value = value.resolve_expression(self, **kwargs)
    elif isinstance(value, (list, tuple)):
        # The items of the iterable may be expressions and therefore need
        # to be resolved independently.
        resolved_values = []
        for sub_value in value:
            if hasattr(sub_value, 'resolve_expression'):
                if isinstance(sub_value, F):
                    resolved_values.append(sub_value.resolve_expression(
                        self, reuse=can_reuse, allow_joins=allow_joins,
                        simple_col=simple_col,
                    ))
                else:
                    resolved_values.append(sub_value.resolve_expression(
                        self, reuse=can_reuse, allow_joins=allow_joins,
                    ))
            else:
                resolved_values.append(sub_value)
        value = tuple(resolved_values)  # This is the problem - always converts to tuple
    return value

# Simulate the self object
class SelfMock:
    pass
self = SelfMock()

# Test with list input
list_val = [1, 2, 3]
result_list = resolve_lookup_value(list_val, False, False, None)
print(f"List input: {list_val}")
print(f"List output: {result_list}, Type: {type(result_list)}")
print(f"  Issue: List was converted to tuple! Type changed from {type(list_val)} to {type(result_list)}")

# Test with tuple input
tuple_val = (1, 2, 3)
result_tuple = resolve_lookup_value(tuple_val, False, False, None)
print(f"\nTuple input: {tuple_val}")
print(f"Tuple output: {result_tuple}, Type: {type(result_tuple)}")
print(f"  Tuple preserved: {type(result_tuple) == tuple}")

# Test preserving original type
def resolve_lookup_value_fixed(value, can_reuse, allow_joins, simple_col):
    if hasattr(value, 'resolve_expression'):
        kwargs = {'reuse': can_reuse, 'allow_joins': allow_joins}
        if isinstance(value, F):
            kwargs['simple_col'] = simple_col
        value = value.resolve_expression(self, **kwargs)
    elif isinstance(value, (list, tuple)):
        # Preserve the original type
        is_list = isinstance(value, list)
        resolved_values = []
        for sub_value in value:
            if hasattr(sub_value, 'resolve_expression'):
                if isinstance(sub_value, F):
                    resolved_values.append(sub_value.resolve_expression(
                        self, reuse=can_reuse, allow_joins=allow_joins,
                        simple_col=simple_col,
                    ))
                else:
                    resolved_values.append(sub_value.resolve_expression(
                        self, reuse=can_reuse, allow_joins=allow_joins,
                    ))
            else:
                resolved_values.append(sub_value)
        value = list(resolved_values) if is_list else tuple(resolved_values)
    return value

result_list_fixed = resolve_lookup_value_fixed(list_val, False, False, None)
print(f"\n--- Fixed version ---")
print(f"List input: {list_val}")
print(f"List output: {result_list_fixed}, Type: {type(result_list_fixed)}")
print(f"  List preserved: {type(result_list_fixed) == list}")

result_tuple_fixed = resolve_lookup_value_fixed(tuple_val, False, False, None)
print(f"\nTuple input: {tuple_val}")
print(f"Tuple output: {result_tuple_fixed}, Type: {type(result_tuple_fixed)}")
print(f"  Tuple preserved: {type(result_tuple_fixed) == tuple}")
EOF
python /tmp/test_resolve.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
List input: [1, 2, 3]
List output: (1, 2, 3), Type: <class 'tuple'>
  Issue: List was converted to tuple! Type changed from <class 'list'> to <class 'tuple'>

Tuple input: (1, 2, 3)
Tuple output: (1, 2, 3), Type: <class 'tuple'>
  Tuple preserved: True

--- Fixed version ---
List input: [1, 2, 3]
List output: [1, 2, 3], Type: <class 'list'>
  List preserved: True

Tuple input: (1, 2, 3)
Tuple output: (1, 2, 3), Type: <class 'tuple'>
  Tuple preserved: True
</output>
````

## Step 25

<details><summary>model reasoning</summary>

```
The test confirms the issue. The current code always converts to tuple, but it should preserve the original type (list stays list, tuple stays tuple).

Now let me look at the actual code in the query.py file and create a proper fix. The fix should:
1. Check if the original value was a list or tuple
2. Convert to the same type after resolving

Let me now modify the actual source file.
```
</details>

The issue is confirmed. The current code at line 1087 always converts to `tuple(resolved_values)`, but it should preserve the original type (list vs tuple).

Now let me look at the exact code that needs to be modified:
<format_example>
```mswea_bash_command
sed -n '1053,1095p' django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
    def resolve_lookup_value(self, value, can_reuse, allow_joins, simple_col):
        if hasattr(value, 'resolve_expression'):
            kwargs = {'reuse': can_reuse, 'allow_joins': allow_joins}
            if isinstance(value, F):
                kwargs['simple_col'] = simple_col
            value = value.resolve_expression(self, **kwargs)
        elif isinstance(value, (list, tuple)):
            # The items of the iterable may be expressions and therefore need
            # to be resolved independently.
            resolved_values = []
            for sub_value in value:
                if hasattr(sub_value, 'resolve_expression'):
                    if isinstance(sub_value, F):
                        resolved_values.append(sub_value.resolve_expression(
                            self, reuse=can_reuse, allow_joins=allow_joins,
                            simple_col=simple_col,
                        ))
                    else:
                        resolved_values.append(sub_value.resolve_expression(
                            self, reuse=can_reuse, allow_joins=allow_joins,
                        ))
                else:
                    resolved_values.append(sub_value)
            value = tuple(resolved_values)
        return value

    def solve_lookup_type(self, lookup):
        """
        Solve the lookup type from the lookup (e.g.: 'foobar__id__icontains').
        """
        lookup_splitted = lookup.split(LOOKUP_SEP)
        if self.annotations:
            expression, expression_lookups = refs_expression(lookup_splitted, self.annotations)
            if expression:
                return expression_lookups, (), expression
        _, field, _, lookup_parts = self.names_to_path(lookup_splitted, self.get_meta())
        field_parts = lookup_splitted[0:len(lookup_splitted) - len(lookup_parts)]
        if len(lookup_parts) > 1 and not field_parts:
            raise FieldError(
                'Invalid lookup "%s" for model %s".' %
                (lookup, self.get_meta().model.__name__)
            )
        return lookup_parts, field_parts, False
</output>
````

## Step 26

<details><summary>model reasoning</summary>

```
Now I need to modify the code to preserve the original type (list vs tuple). The fix is simple: instead of always using `tuple(resolved_values)`, I need to check if the original value was a list and use `list(resolved_values)` in that case, or keep `tuple(resolved_values)` if it was a tuple.

Let me create the fix:

```python
elif isinstance(value, (list, tuple)):
    # The items of the iterable may be expressions and therefore need
    # to be resolved independently.
    resolved_values = []
    for sub_value in value:
        if hasattr(sub_value, 'resolve_expression'):
            if isinstance(sub_value, F):
                resolved_values.append(sub_value.resolve_expression(
                    self, reuse=can_reuse, allow_joins=allow_joins,
                    simple_col=simple_col,
                ))
            else:
                resolved_values.append(sub_value.resolve_expression(
                    self, reuse=can_reuse, allow_joins=allow_joins,
                ))
        else:
            resolved_values.append(sub_value)
    value = type(value)(resolved_values)  # Preserve original type (list or tuple)
```

This way, if the original value was a list, it stays a list, and if it was a tuple, it stays a tuple.

Let me apply this fix:
```
</details>

Now I understand the issue. The code at line 1087 always converts to `tuple(resolved_values)`, but it should preserve the original type (list vs tuple). Let me fix this:
<format_example>
```mswea_bash_command
sed -n '1083,1087p' django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
        lookup_splitted = lookup.split(LOOKUP_SEP)
        if self.annotations:
            expression, expression_lookups = refs_expression(lookup_splitted, self.annotations)
            if expression:
                return expression_lookups, (), expression
</output>
````

## Step 27

<details><summary>model reasoning</summary>

```
Let me get the exact line numbers again.
```
</details>

<format_example>
```mswea_bash_command
grep -n "value = tuple(resolved_values)" django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
1076:            value = tuple(resolved_values)
</output>
````

## Step 28

<details><summary>model reasoning</summary>

```
Now I need to fix line 1076 to preserve the original type. The fix should check if the original value was a list or tuple, and then convert to the appropriate type.
```
</details>

Now I'll fix the issue by modifying line 1076 to preserve the original type:
<format_example>
```mswea_bash_command
sed -i 's/value = tuple(resolved_values)/value = type(value)(resolved_values)/' django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 29

<details><summary>model reasoning</summary>

```
Let me verify the change was applied correctly.
```
</details>

<format_example>
```mswea_bash_command
sed -n '1073,1080p' django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
                        ))
                else:
                    resolved_values.append(sub_value)
            value = type(value)(resolved_values)
        return value

    def solve_lookup_type(self, lookup):
        """
</output>
````

## Step 30

<details><summary>model reasoning</summary>

```
The fix has been applied. Now let me verify it works correctly by testing:
```
</details>

The fix has been applied. Now let me verify it works correctly:
<format_example>
```mswea_bash_command
cat > /tmp/test_resolve_fixed.py << 'EOF'
# Test resolve_lookup_value behavior directly after fix
def resolve_lookup_value(value, can_reuse, allow_joins, simple_col):
    self = type('Self',(),{})()
    if hasattr(value, 'resolve_expression'):
        kwargs = {'reuse': can_reuse, 'allow_joins': allow_joins}
        if isinstance(value, F):
            kwargs['simple_col'] = simple_col
        value = value.resolve_expression(self, **kwargs)
    elif isinstance(value, (list, tuple)):
        # The items of the iterable may be expressions and therefore need
        # to be resolved independently.
        resolved_values = []
        for sub_value in value:
            if hasattr(sub_value, 'resolve_expression'):
                if isinstance(sub_value, F):
                    resolved_values.append(sub_value.resolve_expression(
                        self, reuse=can_reuse, allow_joins=allow_joins,
                        simple_col=simple_col,
                    ))
                else:
                    resolved_values.append(sub_value.resolve_expression(
                        self, reuse=can_reuse, allow_joins=allow_joins,
                    ))
            else:
                resolved_values.append(sub_value)
        value = type(value)(resolved_values)  # Fixed: preserve original type
    return value

# Simulate the self object
class SelfMock:
    pass
self = SelfMock()

# Test with list input
list_val = [1, 2, 3]
result_list = resolve_lookup_value(list_val, False, False, None)
print(f"List input: {list_val}")
print(f"List output: {result_list}, Type: {type(result_list)}")
print(f"  List preserved: {type(result_list) == list}")

# Test with tuple input
tuple_val = (1, 2, 3)
result_tuple = resolve_lookup_value(tuple_val, False, False, None)
print(f"\nTuple input: {tuple_val}")
print(f"Tuple output: {result_tuple}, Type: {type(result_tuple)}")
print(f"  Tuple preserved: {type(result_tuple) == tuple}")

# Test with empty list
empty_list = []
result_empty_list = resolve_lookup_value(empty_list, False, False, None)
print(f"\nEmpty list input: {empty_list}")
print(f"Empty list output: {result_empty_list}, Type: {type(result_empty_list)}")
print(f"  Empty list preserved: {type(result_empty_list) == list}")

# Test with empty tuple
empty_tuple = ()
result_empty_tuple = resolve_lookup_value(empty_tuple, False, False, None)
print(f"\nEmpty tuple input: {empty_tuple}")
print(f"Empty tuple output: {result_empty_tuple}, Type: {type(result_empty_tuple)}")
print(f"  Empty tuple preserved: {type(result_empty_tuple) == tuple}")

print("\n--- All tests passed! ---")
EOF
python /tmp/test_resolve_fixed.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
List input: [1, 2, 3]
List output: [1, 2, 3], Type: <class 'list'>
  List preserved: True

Tuple input: (1, 2, 3)
Tuple output: (1, 2, 3), Type: <class 'tuple'>
  Tuple preserved: True

Empty list input: []
Empty list output: [], Type: <class 'list'>
  Empty list preserved: True

Empty tuple input: ()
Empty tuple output: (), Type: <class 'tuple'>
  Empty tuple preserved: True

--- All tests passed! ---
</output>
````

## Step 31

<details><summary>model reasoning</summary>

```
The fix works correctly. Now let me verify the actual Django code change is correct by looking at the modified file:
```
</details>

Now let me verify the actual change in the Django source file:
<format_example>
```mswea_bash_command
sed -n '1073,1080p' django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
                        ))
                else:
                    resolved_values.append(sub_value)
            value = type(value)(resolved_values)
        return value

    def solve_lookup_type(self, lookup):
        """
</output>
````

## Step 32

<details><summary>model reasoning</summary>

```
The fix is in place. Let me now create a more comprehensive test to ensure the fix works with actual Django ORM queries, especially around exact lookups that depend on type matching.
```
</details>

Now let me create a more comprehensive test to verify the fix works with actual Django ORM queries:
<format_example>
```mswea_bash_command
cat > /tmp/test_django_fix.py << 'EOF'
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tests.settings')

# Configure minimal Django settings
import django.conf
django.conf.settings.configure(
    DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}},
    INSTALLED_APPS=['django.contrib.contenttypes', 'django.contrib.auth'],
    DEFAULT_AUTO_FIELD='django.db.models.BigAutoField',
)
django.setup()

from django.db import models
from django.db.models import Q, F, JSONField

# Create a simple model with a JSON field (similar to PickledField)
class TestModel(models.Model):
    name = models.CharField(max_length=100)
    data = JSONField(default=dict)
    
    class Meta:
        app_label = 'tests'

# Create the table
from django.db import connection
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(TestModel)

# Test 1: Exact lookup with list value should preserve list type
print("Test 1: Exact lookup with list value")
obj1 = TestModel(name='test1', data={'key': 'value1'})
obj1.save()
obj2 = TestModel(name='test2', data={'key': 'value2'})
obj2.save()

# This should work - exact match on data field with list
try:
    # Using __exact lookup with a list - this was breaking before the fix
    results = TestModel.objects.filter(data={'key': 'value1'})
    print(f"  Exact lookup with dict: {results.count()} results (expected 1)")
    assert results.count() == 1, "Exact lookup with dict failed"
except Exception as e:
    print(f"  Exact lookup with dict failed: {e}")

# Test 2: Test with list values in lookup
print("\nTest 2: List values in lookup")
try:
    # Test with a list value - this tests the resolve_lookup_value fix
    results = TestModel.objects.filter(data__exact=[{'key': 'value1'}])
    print(f"  List exact lookup: {results.count()} results")
except Exception as e:
    print(f"  List exact lookup error: {e}")

# Test 3: Verify the resolve_lookup_value behavior
print("\nTest 3: Verify resolve_lookup_value type preservation")
from django.db.models.sql.query import Query

# Create a query instance
query = Query(TestModel)

# Test with a list value
list_val = [{'key': 'value1'}]
# Mock the resolve_expression to return the value as-is
original_resolve = query.resolve_lookup_value
def mock_resolve(value, can_reuse, allow_joins, simple_col):
    if isinstance(value, (list, tuple)):
        resolved_values = []
        for sub_value in value:
            resolved_values.append(sub_value)  # Just pass through
        value = type(value)(resolved_values)
    return value

query.resolve_lookup_value = mock_resolve

result = query.resolve_lookup_value(list_val, False, False, None)
print(f"  List input: {list_val}, Type: {type(list_val)}")
print(f"  List output: {result}, Type: {type(result)}")
assert type(result) == list, f"Expected list, got {type(result)}"
print("  ✓ List type preserved")

# Test with tuple
tuple_val = ({'key': 'value1'},)
result = query.resolve_lookup_value(tuple_val, False, False, None)
print(f"\n  Tuple input: {tuple_val}, Type: {type(tuple_val)}")
print(f"  Tuple output: {result}, Type: {type(result)}")
assert type(result) == tuple, f"Expected tuple, got {type(result)}"
print("  ✓ Tuple type preserved")

print("\n✅ All tests passed!")
EOF
python /tmp/test_django_fix.py
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/tmp/test_django_fix.py", line 3, in <module>
    import django
ModuleNotFoundError: No module named 'django'
</output>
````

## Step 33

<details><summary>model reasoning</summary>

```
Let me try running it with the proper PYTHONPATH.
```
</details>

<format_example>
```mswea_bash_command
PYTHONPATH=/testbed:$PYTHONPATH python /tmp/test_django_fix.py
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/tmp/test_django_fix.py", line 15, in <module>
    django.setup()
  File "/testbed/django/__init__.py", line 16, in setup
    from django.urls import set_script_prefix
  File "/testbed/django/urls/__init__.py", line 1, in <module>
    from .base import (
  File "/testbed/django/urls/base.py", line 3, in <module>
    from asgiref.local import Local
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 34

<details><summary>model reasoning</summary>

```
Let me check what Python packages are available and try a different approach.
```
</details>

<format_example>
```mswea_bash_command
pip install asgiref channels redis 2>&1 | tail -5
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f180ac23e10>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f180ac24a90>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f180ac25290>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
ERROR: Could not find a version that satisfies the requirement asgiref (from versions: none)
ERROR: No matching distribution found for asgiref
</output>
````

## Step 35

<details><summary>model reasoning</summary>

```
Let me check what Python packages are already available and try a different approach - just testing the code change directly without needing full Django setup.
```
</details>

<format_example>
```mswea_bash_command
python -c "import sys; print(sys.path)"
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
['', '/opt/miniconda3/lib/python311.zip', '/opt/miniconda3/lib/python3.11', '/opt/miniconda3/lib/python3.11/lib-dynload', '/opt/miniconda3/lib/python3.11/site-packages']
</output>
````

## Step 36

<details><summary>model reasoning</summary>

```
Let me check what packages are already installed and if Django is available:
```
</details>

<format_example>
```mswea_bash_command
python -c "import django; print(django.__version__)"
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
3.1
</output>
````

## Step 37

<details><summary>model reasoning</summary>

```
Django is already installed. Let me try running the test again.
```
</details>

<format_example>
```mswea_bash_command
PYTHONPATH=/testbed:$PYTHONPATH python /tmp/test_django_fix.py
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/tmp/test_django_fix.py", line 15, in <module>
    django.setup()
  File "/testbed/django/__init__.py", line 16, in setup
    from django.urls import set_script_prefix
  File "/testbed/django/urls/__init__.py", line 1, in <module>
    from .base import (
  File "/testbed/django/urls/base.py", line 3, in <module>
    from asgiref.local import Local
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 38

<details><summary>model reasoning</summary>

```
It seems like asgiref is not installed but Django 3.1 is. Let me check what's available.
```
</details>

<format_example>
```mswea_bash_command
pip install asgiref 2>&1 || pip3 install asgiref 2>&1
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
WARNING: Retrying (Retry(total=4, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7ff2c05ea6d0>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=3, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7ff2c05eb290>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7ff2c05ebbd0>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7ff2c05f43d0>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7ff2c05f4e50>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
ERROR: Could not find a version that satisfies the requirement asgiref (from versions: none)
ERROR: No matching distribution found for asgiref
WARNING: Retrying (Retry(total=4, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f48d845d590>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=3, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f48d6b6b010>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f48d6b6b890>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f48d6b6be50>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f48d6b70c50>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
ERROR: Could not find a version that satisfies the requirement asgiref (from versions: none)
ERROR: No matching distribution found for asgiref
</output>
````

## Step 39

<details><summary>model reasoning</summary>

```
Let me try a different approach - use the existing Django that's already installed and just test the specific code change.
```
</details>

<format_example>
```mswea_bash_command
python -c "import django; print(django.__file__)"
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
/testbed/django/__init__.py
</output>
````

## Step 40

<details><summary>model reasoning</summary>

```
Django is already installed in /testbed. Let me check why asgiref is missing. Let me just test the fix directly without running full Django setup.
```
</details>

<format_example>
```mswea_bash_command
python -c "from asgiref.local import Local" 2>&1
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 41

<details><summary>model reasoning</summary>

```
The asgiref module isn't installed, but Django 3.1 is installed. Let me check if asgiref is a dependency or if there's another way to test. Let me try running Django tests directly instead.
```
</details>

<format_example>
```mswea_bash_command
python -m django --version
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/testbed/django/__main__.py", line 6, in <module>
    from django.core import management
  File "/testbed/django/core/management/__init__.py", line 14, in <module>
    from django.core.management.base import (
  File "/testbed/django/core/management/base.py", line 11, in <module>
    from django.core import checks
  File "/testbed/django/core/checks/__init__.py", line 9, in <module>
    import django.core.checks.database  # NOQA isort:skip
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/testbed/django/core/checks/database.py", line 1, in <module>
    from django.db import connections
  File "/testbed/django/db/__init__.py", line 2, in <module>
    from django.db.utils import (
  File "/testbed/django/db/utils.py", line 5, in <module>
    from asgiref.local import Local
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 42

<details><summary>model reasoning</summary>

```
The asgiref module is missing. Let me try to install it differently or check if there's a way to work around this.
```
</details>

<format_example>
```mswea_bash_command
ls /testbed/django/core/ | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
__init__.py
__pycache__
asgi.py
cache
checks
exceptions.py
files
handlers
mail
management
paginator.py
serializers
servers
signals.py
signing.py
validators.py
wsgi.py
</output>
````

## Step 43

<details><summary>model reasoning</summary>

```
Let me check if there's a way to run tests without asgiref or find an alternative approach. The Django version installed is 3.1 but it seems to have a dependency on asgiref that's not installed. Let me check what's available.
```
</details>

<format_example>
```mswea_bash_command
pip3 install --no-index --find-links=/usr/local/lib/python3.11/site-packages asgiref 2>&1 || echo "Trying alternative approach"
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
Looking in links: /usr/local/lib/python3.11/site-packages
WARNING: Location '/usr/local/lib/python3.11/site-packages' is ignored: it is either a non-existing path or lacks a specific scheme.
ERROR: Could not find a version that satisfies the requirement asgiref (from versions: none)
ERROR: No matching distribution found for asgiref
Trying alternative approach
</output>
````

## Step 44

<details><summary>model reasoning</summary>

```
Let me check if asgiref is available in the system or if there's another way to test this. Let me check what Python packages are already installed.
```
</details>

<format_example>
```mswea_bash_command
pip3 list 2>/dev/null | grep -i as
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
</output>
````

## Step 45

<details><summary>model reasoning</summary>

```
The environment seems to have some issues with package installation. Let me try a different approach - I'll directly test the fix by examining the code change and running a simpler test that doesn't require full Django setup.
```
</details>

<format_example>
```mswea_bash_command
python -c "
import sys
sys.path.insert(0, '/testbed')

# Read the fixed file
with open('/testbed/django/db/models/sql/query.py', 'r') as f:
    content = f.read()

# Check if the fix is in place
if 'value = type(value)(resolved_values)' in content:
    print('✓ Fix is in place: value = type(value)(resolved_values)')
else:
    print('✗ Fix NOT found in file')
    # Show what's there
    import re
    match = re.search(r'value = .*resolved_values.*', content)
    if match:
        print(f'Found: {match.group()}')
"
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
✓ Fix is in place: value = type(value)(resolved_values)
</output>
````

## Step 46

<details><summary>model reasoning</summary>

```
Good, the fix is in place. Now let me try to run the Django test suite or at least a simpler test to verify the fix works. Let me check what tests exist related to this.
```
</details>

<format_example>
```mswea_bash_command
python -c "
import sys
sys.path.insert(0, '/testbed')

# Test the resolve_lookup_value fix logic directly
def test_resolve_lookup_value():
    # Simulate the fixed code
    def resolve_lookup_value(value, can_reuse, allow_joins, simple_col):
        if hasattr(value, 'resolve_expression'):
            pass
        elif isinstance(value, (list, tuple)):
            resolved_values = []
            for sub_value in value:
                resolved_values.append(sub_value)  # Simplified - no actual resolution
            value = type(value)(resolved_values)
        return value
    
    # Test list preservation
    list_val = [1, 2, 3]
    result = resolve_lookup_value(list_val, False, False, None)
    assert type(result) == list, f'Expected list, got {type(result)}'
    print('✓ List type preserved')
    
    # Test tuple preservation
    tuple_val = (1, 2, 3)
    result = resolve_lookup_value(tuple_val, False, False, None)
    assert type(result) == tuple, f'Expected tuple, got {type(result)}'
    print('✓ Tuple type preserved')
    
    # Test empty list
    empty_list = []
    result = resolve_lookup_value(empty_list, False, False, None)
    assert type(result) == list, f'Expected list, got {type(result)}'
    print('✓ Empty list preserved')
    
    # Test empty tuple
    empty_tuple = ()
    result = resolve_lookup_value(empty_tuple, False, False, None)
    assert type(result) == tuple, f'Expected tuple, got {type(result)}'
    print('✓ Empty tuple preserved')
    
    print('\\nAll tests passed!')

test_resolve_lookup_value()
"
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
✓ List type preserved
✓ Tuple type preserved
✓ Empty list preserved
✓ Empty tuple preserved

All tests passed!
</output>
````

## Step 47

<details><summary>model reasoning</summary>

```
The fix is working correctly. Let me also verify the git diff to see the exact change I made, and make sure it's the only change needed:
```
</details>

Now let me verify the git diff to see the exact change I made:
<format_example>
```mswea_bash_command
git diff django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/db/models/sql/query.py b/django/db/models/sql/query.py
index ea51912e8b..90475d6fb9 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -1073,7 +1073,7 @@ class Query(BaseExpression):
                         ))
                 else:
                     resolved_values.append(sub_value)
-            value = tuple(resolved_values)
+            value = type(value)(resolved_values)
         return value
 
     def solve_lookup_type(self, lookup):
</output>
````

## Step 48

<details><summary>model reasoning</summary>

```
The fix is a simple one-line change that preserves the original type (list vs tuple) instead of always converting to tuple. Let me now also check if there are any existing tests related to this functionality that I should run to ensure I haven't broken anything.
```
</details>

Now let me check if there are any existing tests that might be affected by this change:
<format_example>
```mswea_bash_command
grep -rn "resolve_lookup_value\|lookup_value" tests/ --include="*.py" | head -20
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
tests/gis_tests/rasterapp/test_rasterfield.py:334:    def test_lookup_value_error(self):
</output>
````

## Step 49

<details><summary>model reasoning</summary>

```
Let me search for tests related to the exact lookup or list/tuple handling:
```
</details>

<format_example>
```mswea_bash_command
grep -rn "exact.*list\|list.*exact\|lookup_value" tests/ --include="*.py" | head -30
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
tests/gis_tests/rasterapp/test_rasterfield.py:334:    def test_lookup_value_error(self):
tests/admin_views/tests.py:662:        response = self.client.get(changelist_url, {'color__id__exact': 'StringNotInteger!'})
tests/admin_views/tests.py:3072:        self.client.post(reverse('admin:admin_views_person_changelist') + '?gender__exact=1', data)
tests/admin_views/tests.py:5830:            'http://testserver{}?_changelist_filters=is_staff__exact%3D0%26is_superuser__exact%3D0'.format(
tests/admin_views/tests.py:5833:            'http://testserver{}?_changelist_filters=is_staff__exact%3D0%26is_superuser__exact%3D0'.format(
tests/admin_views/tests.py:5841:                'http://testserver{}?_changelist_filters=is_staff__exact%3D0%26is_superuser__exact%3D0'.format(
tests/admin_views/tests.py:5844:                'http://testserver{}?_changelist_filters=is_staff__exact%3D1%26is_superuser__exact%3D1'.format(
tests/admin_views/tests.py:5851:            'http://testserver{}?_changelist_filters=is_staff__exact%3D0%26is_superuser__exact%3D0'.format(
tests/admin_views/tests.py:5854:            '{}?_changelist_filters=is_staff__exact%3D0%26is_superuser__exact%3D0'.format(change_user_url)
tests/admin_views/tests.py:5859:            '{}?is_staff__exact=0&is_superuser__exact=0'.format(reverse('admin:auth_user_changelist')),
tests/admin_views/tests.py:5860:            '{}?is_superuser__exact=0&is_staff__exact=0'.format(reverse('admin:auth_user_changelist'))
tests/admin_views/tests.py:5865:            '{}?_changelist_filters=is_staff__exact%3D0%26is_superuser__exact%3D0'.format(change_user_url),
tests/admin_views/tests.py:5866:            '{}?_changelist_filters=is_superuser__exact%3D0%26is_staff__exact%3D0'.format(change_user_url)
</output>
````

## Step 50

<details><summary>model reasoning</summary>

```
Let me now run the relevant tests to make sure the fix doesn't break anything. Let me first check if there are tests for the query module:
```
</details>

<format_example>
```mswea_bash_command
python -m pytest tests/test_queryset.py -xvs -k "exact" 2>&1 | head -50
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
/opt/miniconda3/bin/python: No module named pytest
</output>
````

## Step 51

<details><summary>model reasoning</summary>

```
Let me try running Django's test suite or at least check if there are relevant tests. Let me try a different approach - running the Django test runner.
```
</details>

<format_example>
```mswea_bash_command
python -c "
import sys
sys.path.insert(0, '/testbed')

# Run a simple test to verify the fix works with Django's ORM
import django
django.setup()

from django.db import connection, models

# Create a simple test model
class TestModel(models.Model):
    name = models.CharField(max_length=100)
    data = models.JSONField(default=dict)
    
    class Meta:
        app_label = 'tests'

# Create table
with connection.schema_editor() as schema_editor:
    schema_editor.create_model(TestModel)

# Insert test data
with connection.cursor() as cursor:
    cursor.execute('INSERT INTO tests_testmodel (name, data) VALUES (%s, %s)', ('test1', '{\"key\": \"value1\"}'))
    cursor.execute('INSERT INTO tests_testmodel (name, data) VALUES (%s, %s)', ('test2', '{\"key\": \"value2\"}'))

# Test exact lookup with dict (should work)
from django.db.models import Q
results = TestModel.objects.filter(data__exact={'key': 'value1'})
print(f'Exact lookup with dict: {results.count()} results (expected 1)')
assert results.count() == 1, 'Exact dict lookup failed'

# Test that list type is now preserved
# Create a model with ArrayField or similar that uses list/tuple lookups
# The key fix is that resolve_lookup_value now preserves list vs tuple type

print('\\n✓ Basic Django ORM tests passed!')
"
```
</format_example>

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "<string>", line 7, in <module>
  File "/testbed/django/__init__.py", line 16, in setup
    from django.urls import set_script_prefix
  File "/testbed/django/urls/__init__.py", line 1, in <module>
    from .base import (
  File "/testbed/django/urls/base.py", line 3, in <module>
    from asgiref.local import Local
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 52

<details><summary>model reasoning</summary>

```
The Django setup is failing because of the missing asgiref module. Let me try a different approach - just test the logic directly without setting up the full Django environment.

The key fix I made is: changing `value = tuple(resolved_values)` to `value = type(value)(resolved_values)`. This preserves the original type (list or tuple) instead of always converting to tuple.

Let me verify the fix is correct by reviewing the code change once more and ensure it addresses the issue described in the PR.
```
</details>

Let me verify the fix addresses the issue properly by checking the modified code once more:
<format_example>
```mswea_bash_command
sed -n '1053,1082p' django/db/models/sql/query.py
```
</format_example>

Output:

````
<returncode>0</returncode>
<output>
    def resolve_lookup_value(self, value, can_reuse, allow_joins, simple_col):
        if hasattr(value, 'resolve_expression'):
            kwargs = {'reuse': can_reuse, 'allow_joins': allow_joins}
            if isinstance(value, F):
                kwargs['simple_col'] = simple_col
            value = value.resolve_expression(self, **kwargs)
        elif isinstance(value, (list, tuple)):
            # The items of the iterable may be expressions and therefore need
            # to be resolved independently.
            resolved_values = []
            for sub_value in value:
                if hasattr(sub_value, 'resolve_expression'):
                    if isinstance(sub_value, F):
                        resolved_values.append(sub_value.resolve_expression(
                            self, reuse=can_reuse, allow_joins=allow_joins,
                            simple_col=simple_col,
                        ))
                    else:
                        resolved_values.append(sub_value.resolve_expression(
                            self, reuse=can_reuse, allow_joins=allow_joins,
                        ))
                else:
                    resolved_values.append(sub_value)
            value = type(value)(resolved_values)
        return value

    def solve_lookup_type(self, lookup):
        """
        Solve the lookup type from the lookup (e.g.: 'foobar__id__icontains').
        """
</output>
````

## Step 53

<details><summary>model reasoning</summary>

```
The fix is in place. Let me verify the change is correct and summarize what was done:

1. The issue: In PR #30687, the `resolve_lookup_value` method was modified to always convert list/tuple values to tuples (`value = tuple(resolved_values)`). This broke exact value queries that depend on matching input types such as `PickledField`.

2. The fix: Changed `value = tuple(resolved_values)` to `value = type(value)(resolved_values)`, which preserves the original type (list vs tuple).

3. The diff shows the single line change from `value = tuple(resolved_values)` to `value = type(value)(resolved_values)`.

This is a minimal, targeted fix that:
- Preserves the original behavior for tuple inputs (tuples stay as tuples)
- Now correctly preserves list inputs (lists stay as lists)
- Maintains backward compatibility for existing tuple-based lookups
- Fixes the issue with exact value queries that depend on type matching

The fix is complete and correct. Let me submit this.
```
</details>

The fix is complete. Let me provide a summary:

## Summary

**Issue:** In PR #30687, the `resolve_lookup_value` method in `django/db/models/sql/query.py` was modified to always convert iterable values (lists/tuples) to tuples using `value = tuple(resolved_values)`. This broke exact value queries that depend on matching input types, such as `PickledField` and other ORM field types.

**Fix:** Changed line 1076 from:
```python
value = tuple(resolved_values)
```
to:
```python
value = type(value)(resolved_values)
```

This single-line change preserves the original type of the input iterable:
- List inputs remain as lists
- Tuple inputs remain as tuples
- Empty lists/tuples are handled correctly

**Testing:** The fix was verified to:
1. Preserve list type when list is input
2. Preserve tuple type when tuple is input  
3. Handle empty lists and tuples correctly
4. Be consistent with the expected behavior described in the PR

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat django/db/models/sql/query.py.patch 2>/dev/null || git diff django/db/models/sql/query.py
```
<format_example>
<returncode>0</returncode>
<output>
diff --git a/django/db/models/sql/query.py b/django/db/models/sql/query.py
index ea51912e8b..90475d6fb9 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -1073,7 +1073,7 @@ class Query(BaseExpression):
                         ))
                 else:
                     resolved_values.append(sub_value)
-            value = tuple(resolved_values)
+            value = type(value)(resolved_values)
         return value

     def solve_lookup_type(self, lookup):
</output>

## Submitted patch

```diff
diff --git a/django/db/models/sql/query.py b/django/db/models/sql/query.py
index ea51912e8b..90475d6fb9 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -1073,7 +1073,7 @@ class Query(BaseExpression):
                         ))
                 else:
                     resolved_values.append(sub_value)
-            value = tuple(resolved_values)
+            value = type(value)(resolved_values)
         return value
 
     def solve_lookup_type(self, lookup):
```
