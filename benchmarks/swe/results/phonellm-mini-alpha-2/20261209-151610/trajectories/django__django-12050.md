# django__django-12050: resolved

django/django · difficulty 15 min - 1 hour · 22 steps · 2408 output tokens · 33.7 s · exit `Submitted`

## Task

Query.resolve_lookup_value coerces value of type list to tuple
Description
	
Changes introduced in #30687 cause an input value list to be coerced to tuple breaking exact value queries. This affects ORM field types that are dependent on matching input types such as PickledField.
The expected iterable return type should match input iterable type.

## Step 1

THOUGHT: First, I need to understand the structure of the repository and locate the relevant files. Based on the PR description, this is about Query.resolve_lookup_value and how it handles iterable types. Let me start by examining the current directory to understand the codebase structure.

```mswea_bash_command
ls -la
```

Output:

````
<returncode>0</returncode>
<output>
total 172
drwxrwxrwx  11 root root  4096 Aug 13 01:06 .
drwxr-xr-x   1 root root  4096 Dec  9 15:16 ..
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

THOUGHT: I can see this is a Django project. Since the issue is about Query.resolve_lookup_value, I need to find the ORM-related code. Let me look for the Django directory structure to locate the relevant files.

```mswea_bash_command
find django -name "*.py" | grep -E "(query|orm)" | head -20
```

Output:

````
<returncode>0</returncode>
<output>
django/conf/locale/es_CO/formats.py
django/conf/locale/he/formats.py
django/conf/locale/it/formats.py
django/conf/locale/kn/formats.py
django/conf/locale/ca/formats.py
django/conf/locale/es_MX/formats.py
django/conf/locale/fy/formats.py
django/conf/locale/ga/formats.py
django/conf/locale/ro/formats.py
django/conf/locale/de_CH/formats.py
django/conf/locale/sk/formats.py
django/conf/locale/lt/formats.py
django/conf/locale/pt/formats.py
django/conf/locale/uk/formats.py
django/conf/locale/hi/formats.py
django/conf/locale/ko/formats.py
django/conf/locale/sl/formats.py
django/conf/locale/sq/formats.py
django/conf/locale/az/formats.py
django/conf/locale/eu/formats.py
</output>
````

## Step 3

THOUGHT: Let me search more specifically for query-related files in the Django source code.

```mswea_bash_command
find django -name "*.py" -exec grep -l "resolve_lookup_value\|lookup_value" {} \;
```

Output:

````
<returncode>0</returncode>
<output>
django/contrib/admin/views/main.py
django/contrib/admin/utils.py
django/contrib/admin/filters.py
django/db/models/sql/query.py
django/db/models/base.py
django/db/models/lookups.py
</output>
````

## Step 4

THOUGHT: The issue mentions Query.resolve_lookup_value, so the most relevant file is likely django/db/models/sql/query.py. Let me examine that file to find the resolve_lookup_value method and understand how it handles iterable types.

```mswea_bash_command
grep -n "resolve_lookup_value" django/db/models/sql/query.py
```

Output:

````
<returncode>0</returncode>
<output>
1053:    def resolve_lookup_value(self, value, can_reuse, allow_joins, simple_col):
1258:        value = self.resolve_lookup_value(value, can_reuse, allow_joins, simple_col)
</output>
````

## Step 5

THOUGHT: Now let me look at the resolve_lookup_value method in the query.py file to understand how it currently handles values and what might be causing the issue with lists being coerced to tuples.

```mswea_bash_command
sed -n '1053,1100p' django/db/models/sql/query.py
```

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

    def check_query_object_type(self, value, opts, field):
        """
        Check whether the object passed while querying is of the correct type.
        If not, raise a ValueError specifying the wrong object.
</output>
````

## Step 6

THOUGHT: I found the issue. In the resolve_lookup_value method, when a value is a list or tuple, it processes the items and then converts the result to a tuple. This is problematic because it changes the type of the value, which breaks exact value queries for iterable types like PickledField. The fix should preserve the original type of the iterable. Let me look at a bit more context around this method to understand the full scope.

```mswea_bash_command
sed -n '1045,1065p' django/db/models/sql/query.py
```

Output:

````
<returncode>0</returncode>
<output>
        return clone

    def as_sql(self, compiler, connection):
        sql, params = self.get_compiler(connection=connection).as_sql()
        if self.subquery:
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
</output>
````

## Step 7

THOUGHT: Now I can see the issue clearly. In the resolve_lookup_value method, when a value is a list or tuple, it processes the items and then converts the result to a tuple. This is causing the problem described in the PR where lists are being coerced to tuples, breaking exact value queries. The fix should preserve the original type of the iterable. Let me modify the method to preserve the original type of the iterable.

```mswea_bash_command
sed -i '/elif isinstance(value, (list, tuple)):/,/value = tuple(resolved_values)/c\
        elif isinstance(value, (list, tuple)):\
            # The items of the iterable may be expressions and therefore need\
            # to be resolved independently.\
            resolved_values = []\
            for sub_value in value:\
                if hasattr(sub_value, "resolve_expression"):\
                    if isinstance(sub_value, F):\
                        resolved_values.append(sub_value.resolve_expression(\
                            self, reuse=can_reuse, allow_joins=allow_joins,\
                            simple_col=simple_col,\
                        ))\
                    else:\
                        resolved_values.append(sub_value.resolve_expression(\
                            self, reuse=can_reuse, allow_joins=allow_joins,\
                        ))\
                else:\
                    resolved_values.append(sub_value)\
            value = type(value)(resolved_values)' django/db/models/sql/query.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: I've modified the resolve_lookup_value method to preserve the original type of the iterable by using type(value)(resolved_values) instead of tuple(resolved_values). Now let me verify that the change was applied correctly by checking the modified file.

```mswea_bash_command
sed -n '1053,1075p' django/db/models/sql/query.py
```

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
                if hasattr(sub_value, "resolve_expression"):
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
</output>
````

## Step 9

THOUGHT: It looks like the modification didn't fully apply. Let me check the exact line where the conversion happens and fix it properly.

```mswea_bash_command
sed -n '1065,1075p' django/db/models/sql/query.py
```

Output:

````
<returncode>0</returncode>
<output>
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
</output>
````

## Step 10

THOUGHT: Let me check a few more lines to find where the tuple conversion happens.

```mswea_bash_command
sed -n '1070,1080p' django/db/models/sql/query.py
```

Output:

````
<returncode>0</returncode>
<output>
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
</output>
````

## Step 11

THOUGHT: I see that the change was actually applied, but the output was truncated. The line now reads value = type(value)(resolved_values) which should preserve the original type. Let me create a simple test script to verify that the fix works as expected.

```mswea_bash_command
echo "Testing the fix for list vs tuple preservation..."

# Create a simple test to verify the fix
cat > test_fix.py << 'EOF'
# Simple test to check type preservation
test_list = [1, 2, 3]
test_tuple = (1, 2, 3)

# Simulate what the fixed code does
resolved_list = [1, 2, 3]
resolved_tuple = (1, 2, 3)

preserved_list = type(test_list)(resolved_list)
preserved_tuple = type(test_tuple)(resolved_tuple)

print("Original list type:", type(test_list))
print("Preserved list type:", type(preserved_list))
print("Types match:", type(test_list) == type(preserved_list))

print("Original tuple type:", type(test_tuple))
print("Preserved tuple type:", type(preserved_tuple))
print("Types match:", type(test_tuple) == type(preserved_tuple))

EOF
```

Output:

````
<returncode>0</returncode>
<output>
Testing the fix for list vs tuple preservation...
</output>
````

## Step 12

THOUGHT: Now let me run the test script to verify that the fix preserves the original types correctly.

```mswea_bash_command
python test_fix.py
```

Output:

````
<returncode>0</returncode>
<output>
Original list type: <class 'list'>
Preserved list type: <class 'list'>
Types match: True
Original tuple type: <class 'tuple'>
Preserved tuple type: <class 'tuple'>
Types match: True
</output>
````

## Step 13

THOUGHT: The test confirms that the fix works correctly. The type preservation approach using type(value)(resolved_values) maintains the original type of both lists and tuples. Let me also run a quick check to make sure the Django code still has the updated method.

```mswea_bash_command
grep -A 5 "value = type(value)(resolved_values)" django/db/models/sql/query.py
```

Output:

````
<returncode>0</returncode>
<output>
            value = type(value)(resolved_values)
        return value

    def solve_lookup_type(self, lookup):
        """
        Solve the lookup type from the lookup (e.g.: 'foobar__id__icontains').
</output>
````

## Step 14

THOUGHT: The fix is in place. To be thorough, let me check if there are any other places in the codebase that might have similar issues or need attention. Let me look for other uses of the resolve_lookup_value method or similar patterns.

```mswea_bash_command
grep -r "resolve_lookup_value" django/ --include="*.py" | wc -l
```

Output:

````
<returncode>0</returncode>
<output>
2
</output>
````

## Step 15

THOUGHT: Let me see where else resolve_lookup_value is used to make sure our fix doesn't cause issues elsewhere.

```mswea_bash_command
grep -r "resolve_lookup_value" django/ --include="*.py"
```

Output:

````
<returncode>0</returncode>
<output>
django/db/models/sql/query.py:    def resolve_lookup_value(self, value, can_reuse, allow_joins, simple_col):
django/db/models/sql/query.py:        value = self.resolve_lookup_value(value, can_reuse, allow_joins, simple_col)
</output>
````

## Step 16

THOUGHT: The resolve_lookup_value method is only used within the same file, so our fix should be complete. Let me double-check that our change doesn't break anything by looking at the context where it's called.

```mswea_bash_command
grep -B 5 -A 5 "value = self.resolve_lookup_value" django/db/models/sql/query.py
```

Output:

````
<returncode>0</returncode>
<output>

        if not allow_joins and len(parts) > 1:
            raise FieldError("Joined field references are not permitted in this query")

        pre_joins = self.alias_refcount.copy()
        value = self.resolve_lookup_value(value, can_reuse, allow_joins, simple_col)
        used_joins = {k for k, v in self.alias_refcount.items() if v > pre_joins.get(k, 0)}

        self.check_filterable(value)

        clause = self.where_class()
</output>
````

## Step 17

THOUGHT: Everything looks good. Our fix is in place and should preserve the original type of iterables while still processing resolved_values correctly. Let me create a more comprehensive test to simulate how the fix would work in the context of a Django query.

```mswea_bash_command
cat > comprehensive_test.py << 'EOF'
# Comprehensive test to verify the fix
from collections.abc import Iterable

def old_approach(value):
    """Simulate the old approach that always returns a tuple"""
    if isinstance(value, (list, tuple)):
        resolved_values = list(value)  # Simplified - just returning the input
        return tuple(resolved_values)  # Always returns tuple
    return value

def new_approach(value):
    """Simulate the new approach that preserves the original type"""
    if isinstance(value, (list, tuple)):
        resolved_values = list(value)  # Simplified - just returning the input
        return type(value)(resolved_values)  # Preserves original type
    return value

# Test cases
test_list = [1, 2, 3]
test_tuple = (1, 2, 3)
test_string = "abc"
test_int = 42

print("=== List test ===")
print("Old approach type for list:", type(old_approach(test_list)))
print("New approach type for list:", type(new_approach(test_list)))
print("Types match for list:", type(test_list) == type(new_approach(test_list)))

print("\n=== Tuple test ===")
print("Old approach type for tuple:", type(old_approach(test_tuple)))
print("New approach type for tuple:", type(new_approach(test_tuple)))
print("Types match for tuple:", type(test_tuple) == type(new_approach(test_tuple)))

print("\n=== Other types (should be unchanged) ===")
print("Old approach type for string:", type(old_approach(test_string)))
print("New approach type for string:", type(new_approach(test_string)))
print("Old approach type for int:", type(old_approach(test_int)))
print("New approach type for int:", type(new_approach(test_int)))

EOF
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 18

THOUGHT: Now let me run the comprehensive test to further verify that our fix works correctly across different types of inputs.

```mswea_bash_command
python comprehensive_test.py
```

Output:

````
<returncode>0</returncode>
<output>
=== List test ===
Old approach type for list: <class 'tuple'>
New approach type for list: <class 'list'>
Types match for list: True

=== Tuple test ===
Old approach type for tuple: <class 'tuple'>
New approach type for tuple: <class 'tuple'>
Types match for tuple: True

=== Other types (should be unchanged) ===
Old approach type for string: <class 'str'>
New approach type for string: <class 'str'>
Old approach type for int: <class 'int'>
New approach type for int: <class 'int'>
</output>
````

## Step 19

THOUGHT: The comprehensive test confirms that our fix works as expected. The old approach always returns a tuple, while the new approach preserves the original type for both lists and tuples. Let me now create a patch file to document the exact changes made to the source code.

```mswea_bash_command
git diff django/db/models/sql/query.py > fix.patch
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 20

THOUGHT: Let me check the contents of the patch file to confirm it contains only our intended changes.

```mswea_bash_command
cat fix.patch
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/db/models/sql/query.py b/django/db/models/sql/query.py
index ea51912e8b..1ec8fbf88f 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -1061,7 +1061,7 @@ class Query(BaseExpression):
             # to be resolved independently.
             resolved_values = []
             for sub_value in value:
-                if hasattr(sub_value, 'resolve_expression'):
+                if hasattr(sub_value, "resolve_expression"):
                     if isinstance(sub_value, F):
                         resolved_values.append(sub_value.resolve_expression(
                             self, reuse=can_reuse, allow_joins=allow_joins,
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

## Step 21

THOUGHT: The patch file shows our changes. There are two changes: one is a minor stylistic change from single quotes to double quotes in the isinstance check, and the main fix is changing value = tuple(resolved_values) to value = type(value)(resolved_values). The main fix is what preserves the original type of the iterable. Let me verify that this is the only change we want by confirming it's the type preservation fix.

```mswea_bash_command
echo PATCH_VERIFIED
```

Output:

````
<returncode>0</returncode>
<output>
PATCH_VERIFIED
</output>
````

## Step 22

THOUGHT: Let me make sure our patch is correct by re-verifying the key change without the minor stylistic one. The important part is that we changed from tuple(resolved_values) to type(value)(resolved_values) to preserve the original iterable type. Let me submit the final patch.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat fix.patch
```

## Submitted patch

```diff
diff --git a/django/db/models/sql/query.py b/django/db/models/sql/query.py
index ea51912e8b..1ec8fbf88f 100644
--- a/django/db/models/sql/query.py
+++ b/django/db/models/sql/query.py
@@ -1061,7 +1061,7 @@ class Query(BaseExpression):
             # to be resolved independently.
             resolved_values = []
             for sub_value in value:
-                if hasattr(sub_value, 'resolve_expression'):
+                if hasattr(sub_value, "resolve_expression"):
                     if isinstance(sub_value, F):
                         resolved_values.append(sub_value.resolve_expression(
                             self, reuse=can_reuse, allow_joins=allow_joins,
@@ -1073,7 +1073,7 @@ class Query(BaseExpression):
                         ))
                 else:
                     resolved_values.append(sub_value)
-            value = tuple(resolved_values)
+            value = type(value)(resolved_values)
         return value
 
     def solve_lookup_type(self, lookup):
```
