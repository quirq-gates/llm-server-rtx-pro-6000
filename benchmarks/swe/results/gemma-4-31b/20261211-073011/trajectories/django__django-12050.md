# django__django-12050: resolved

django/django · difficulty 15 min - 1 hour · 9 steps · 1941 output tokens · 129.5 s · exit `Submitted`

## Task

Query.resolve_lookup_value coerces value of type list to tuple
Description
	
Changes introduced in #30687 cause an input value list to be coerced to tuple breaking exact value queries. This affects ORM field types that are dependent on matching input types such as PickledField.
The expected iterable return type should match input iterable type.

## Step 1

THOUGHT: I need to start by exploring the codebase to find where `Query.resolve_lookup_value` is defined. I'll use `grep` to search for this method in the current directory.

```mswea_bash_command
grep -r "def resolve_lookup_value" .
```

Output:

````
<returncode>0</returncode>
<output>
./django/db/models/sql/query.py:    def resolve_lookup_value(self, value, can_reuse, allow_joins, simple_col):
</output>
````

## Step 2

THOUGHT: I have found the definition of `resolve_lookup_value` in `./django/db/models/sql/query.py`. I need to examine the implementation of this method to understand how it coerces list types to tuples and how to fix it to preserve the input iterable type.

```mswea_bash_command
sed -n '/def resolve_lookup_value/,/^    def /p' django/db/models/sql/query.py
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
</output>
````

## Step 3

THOUGHT: I see the issue. In `resolve_lookup_value`, when `value` is a `list` or `tuple`, the code iterates through the elements, resolves them if necessary, and then always converts the result to a `tuple` using `value = tuple(resolved_values)`.

To fix this, I should preserve the original type of the iterable. If the input `value` was a `list`, the result should be a `list`.

First, I'll create a reproduction script to confirm the issue.

```mswea_bash_command
cat <<EOF > reproduce_issue.py
from django.db.models.sql.query import Query

class MockQuery(Query):
    def __init__(self):
        # Minimal initialization to avoid errors
        pass

q = MockQuery()
# Testing with a list
input_list = [1, 2, 3]
result_list = q.resolve_lookup_value(input_list, can_reuse=True, allow_joins=True, simple_col=True)
print(f"Input list: {type(input_list)}, Result: {type(result_list)}")
assert isinstance(result_list, list), f"Expected list, got {type(result_list)}"

# Testing with a tuple
input_tuple = (1, 2, 3)
result_tuple = q.resolve_lookup_value(input_tuple, can_reuse=True, allow_joins=True, simple_col=True)
print(f"Input tuple: {type(input_tuple)}, Result: {type(result_tuple)}")
assert isinstance(result_tuple, tuple), f"Expected tuple, got {type(result_tuple)}"
EOF

python3 reproduce_issue.py
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/testbed/reproduce_issue.py", line 1, in <module>
    from django.db.models.sql.query import Query
  File "/testbed/django/db/__init__.py", line 2, in <module>
    from django.db.utils import (
  File "/testbed/django/db/utils.py", line 5, in <module>
    from asgiref.local import Local
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 4

THOUGHT: It seems the environment is missing some dependencies for running Django. I should check what's installed and try to install the missing dependencies or mock them if necessary. However, since I'm just testing `resolve_lookup_value`, I can try to isolate the method or install the requirements. Let me first check if there's a `requirements.txt` or `pyproject.toml` to see the dependencies. Actually, I can just try to install `asgiref` and `sqlparse` which are common Django dependencies.

Alternatively, since I just want to test a single method in `Query`, I can try to avoid importing the whole `Query` class if it's too heavy on dependencies, but `Query` inherits from many things. Let's try installing the basic dependencies first.

```mswea_bash_command
pip install asgiref sqlparse
```

Output:

````
<returncode>1</returncode>
<output>
WARNING: Retrying (Retry(total=4, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f08ff182c90>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=3, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f08ff183850>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f08ff1880d0>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f08ff188b10>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f08ff189590>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
ERROR: Could not find a version that satisfies the requirement asgiref (from versions: none)
ERROR: No matching distribution found for asgiref
</output>
````

## Step 5

THOUGHT: I cannot install external dependencies due to network restrictions. I need to find a way to test `resolve_lookup_value` without importing the entire Django ORM machinery.

Since `resolve_lookup_value` is a method of `Query`, and it mainly handles `list`/`tuple` conversion and `resolve_expression` calls, I can create a mock class that mimics the structure of `Query` but doesn't import all the dependencies.

I'll define a dummy `Query` and `F` class in the reproduction script and manually implement the logic of `resolve_lookup_value` or just import it if possible. However, it's better to just read the function and test the logic.

Wait, I can actually just copy the function logic into my test script to verify the behavior, but that doesn't prove I'm fixing the real file. I should try to import just the parts I need or mock the missing modules.

Let's try mocking `asgiref` in the reproduction script.

```mswea_bash_command
cat <<EOF > reproduce_issue.py
import sys
from unittest.mock import MagicMock

# Mock asgiref.local
mock_asgiref = MagicMock()
sys.modules['asgiref'] = mock_asgiref
sys.modules['asgiref.local'] = mock_asgiref.local

# Now try to import Query
from django.db.models.sql.query import Query

class MockQuery(Query):
    def __init__(self):
        # We need to avoid calling the real __init__ which might have more dependencies
        pass

# We need to bypass the real __init__ and just use the method
q = MockQuery.__new__(MockQuery)

# Testing with a list
input_list = [1, 2, 3]
result_list = q.resolve_lookup_value(input_list, can_reuse=True, allow_joins=True, simple_col=True)
print(f"Input list: {type(input_list)}, Result: {type(result_list)}")
assert isinstance(result_list, list), f"Expected list, got {type(result_list)}"

# Testing with a tuple
input_tuple = (1, 2, 3)
result_tuple = q.resolve_lookup_value(input_tuple, can_reuse=True, allow_joins=True, simple_col=True)
print(f"Input tuple: {type(input_tuple)}, Result: {type(result_tuple)}")
assert isinstance(result_tuple, tuple), f"Expected tuple, got {type(result_tuple)}"
EOF

python3 reproduce_issue.py
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/testbed/reproduce_issue.py", line 10, in <module>
    from django.db.models.sql.query import Query
  File "/testbed/django/db/models/__init__.py", line 3, in <module>
    from django.db.models.aggregates import *  # NOQA
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/testbed/django/db/models/aggregates.py", line 5, in <module>
    from django.db.models.expressions import Case, Func, Star, When
  File "/testbed/django/db/models/expressions.py", line 8, in <module>
    from django.db.models import fields
  File "/testbed/django/db/models/fields/__init__.py", line 11, in <module>
    from django import forms
  File "/testbed/django/forms/__init__.py", line 6, in <module>
    from django.forms.boundfield import *  # NOQA
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/testbed/django/forms/boundfield.py", line 3, in <module>
    from django.forms.utils import flatatt, pretty_name
  File "/testbed/django/forms/utils.py", line 6, in <module>
    from django.utils import timezone
  File "/testbed/django/utils/timezone.py", line 9, in <module>
    import pytz
ModuleNotFoundError: No module named 'pytz'
</output>
````

## Step 6

THOUGHT: I'm running into many missing dependencies. Instead of trying to mock the entire Django environment, I will focus on fixing the logic in `django/db/models/sql/query.py`. The issue is very clear: the code always converts the result to a `tuple` when the input is a `list` or `tuple`.

I will change:
```python
            value = tuple(resolved_values)
```
to:
```python
            value = type(value)(resolved_values)
```
This will preserve the original type (either `list` or `tuple`).

Let me double check the code again to make sure I have the context right.

```python
        elif isinstance(value, (list, tuple)):
            # The items of the iterable may be expressions and therefore need
            # to be resolved independently.
            resolved_values = []
            for sub_value in value:
                # ... resolving sub_value ...
                resolved_values.append(...)
            value = tuple(resolved_values)
```

If `value` is a `list`, `type(value)(resolved_values)` will be `list(resolved_values)`, which is a list. If `value` is a `tuple`, `type(value)(resolved_values)` will be `tuple(resolved_values)`, which is a tuple. This is exactly what is needed.

I will use `sed` to apply this change.

```mswea_bash_command
sed -i 's/value = tuple(resolved_values)/value = type(value)(resolved_values)/' django/db/models/sql/query.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 7

THOUGHT: I have modified `django/db/models/sql/query.py` to preserve the input iterable type (list or tuple) in `resolve_lookup_value`. I'll now create a patch file to submit the changes.

```mswea_bash_command
git diff -- django/db/models/sql/query.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: I have created the patch file. Now I will verify its content to ensure it only contains the intended change.

```mswea_bash_command
cat patch.txt
```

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

## Step 9

THOUGHT: The patch correctly changes `value = tuple(resolved_values)` to `value = type(value)(resolved_values)`, which ensures that if the input `value` was a list, the output remains a list, and if it was a tuple, it remains a tuple. This addresses the issue described in the PR.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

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
