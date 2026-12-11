# django__django-12713: resolved

django/django · difficulty 15 min - 1 hour · 15 steps · 4946 output tokens · 427.0 s · exit `Submitted`

## Task

Allow overridding widget in formfield_for_manytomany().
Description
	 
		(last modified by Mariusz Felisiak)
	 
It does not work when I set widget param to function formfield_for_manytomany().
This is different from the formfield_for_foreignkey() function.

## Step 1

THOUGHT: I need to explore the codebase to locate the `formfield_for_manytomany()` and `formfield_for_foreignkey()` functions. I'll start by searching for these function names in the current directory.

```mswea_bash_command
grep -rnE "formfield_for_manytomany|formfield_for_foreignkey" .
```

Output:

````
<returncode>0</returncode>
<output>
./django/contrib/auth/admin.py:31:    def formfield_for_manytomany(self, db_field, request=None, **kwargs):
./django/contrib/auth/admin.py:37:        return super().formfield_for_manytomany(db_field, request=request, **kwargs)
./django/contrib/admin/options.py:153:                formfield = self.formfield_for_foreignkey(db_field, request, **kwargs)
./django/contrib/admin/options.py:155:                formfield = self.formfield_for_manytomany(db_field, request, **kwargs)
./django/contrib/admin/options.py:218:    def formfield_for_foreignkey(self, db_field, request, **kwargs):
./django/contrib/admin/options.py:242:    def formfield_for_manytomany(self, db_field, request, **kwargs):
./docs/ref/contrib/admin/index.txt:1783:.. method:: ModelAdmin.formfield_for_foreignkey(db_field, request, **kwargs)
./docs/ref/contrib/admin/index.txt:1785:    The ``formfield_for_foreignkey`` method on a ``ModelAdmin`` allows you to
./docs/ref/contrib/admin/index.txt:1790:            def formfield_for_foreignkey(self, db_field, request, **kwargs):
./docs/ref/contrib/admin/index.txt:1793:                return super().formfield_for_foreignkey(db_field, request, **kwargs)
./docs/ref/contrib/admin/index.txt:1798:.. method:: ModelAdmin.formfield_for_manytomany(db_field, request, **kwargs)
./docs/ref/contrib/admin/index.txt:1800:    Like the ``formfield_for_foreignkey`` method, the
./docs/ref/contrib/admin/index.txt:1801:    ``formfield_for_manytomany`` method can be overridden to change the
./docs/ref/contrib/admin/index.txt:1808:            def formfield_for_manytomany(self, db_field, request, **kwargs):
./docs/ref/contrib/admin/index.txt:1811:                return super().formfield_for_manytomany(db_field, request, **kwargs)
./docs/ref/contrib/admin/index.txt:1815:    Like the ``formfield_for_foreignkey`` and ``formfield_for_manytomany``
./docs/ref/contrib/admin/index.txt:2266:- :meth:`~ModelAdmin.formfield_for_foreignkey`
./docs/ref/contrib/admin/index.txt:2267:- :meth:`~ModelAdmin.formfield_for_manytomany`
./docs/topics/db/multi-db.txt:612:        def formfield_for_foreignkey(self, db_field, request, **kwargs):
./docs/topics/db/multi-db.txt:615:            return super().formfield_for_foreignkey(db_field, request, using=self.using, **kwargs)
./docs/topics/db/multi-db.txt:617:        def formfield_for_manytomany(self, db_field, request, **kwargs):
./docs/topics/db/multi-db.txt:620:            return super().formfield_for_manytomany(db_field, request, using=self.using, **kwargs)
./docs/topics/db/multi-db.txt:638:        def formfield_for_foreignkey(self, db_field, request, **kwargs):
./docs/topics/db/multi-db.txt:641:            return super().formfield_for_foreignkey(db_field, request, using=self.using, **kwargs)
./docs/topics/db/multi-db.txt:643:        def formfield_for_manytomany(self, db_field, request, **kwargs):
./docs/topics/db/multi-db.txt:646:            return super().formfield_for_manytomany(db_field, request, using=self.using, **kwargs)
./tests/admin_widgets/widgetadmin.py:19:    def formfield_for_foreignkey(self, db_field, request, **kwargs):
./tests/admin_widgets/widgetadmin.py:23:        return super().formfield_for_foreignkey(db_field, request, **kwargs)
./tests/admin_ordering/tests.py:143:        fk_field = site._registry[Song].formfield_for_foreignkey(Song.band.field, request=None)
./tests/admin_ordering/tests.py:144:        m2m_field = site._registry[Song].formfield_for_manytomany(Song.other_interpreters.field, request=None)
./tests/admin_ordering/tests.py:172:            def formfield_for_foreignkey(self, db_field, request, **kwargs):
./tests/admin_ordering/tests.py:175:                return super().formfield_for_foreignkey(db_field, request, **kwargs)
./tests/admin_ordering/tests.py:177:            def formfield_for_manytomany(self, db_field, request, **kwargs):
./tests/admin_ordering/tests.py:180:                return super().formfield_for_foreignkey(db_field, request, **kwargs)
</output>
````

## Step 2

THOUGHT: Based on the grep results, the relevant functions are defined in `django/contrib/admin/options.py`. I want to examine the implementation of `formfield_for_foreignkey` and `formfield_for_manytomany` to see why `widget` is not being handled correctly in the latter.

```mswea_bash_command
cat django/contrib/admin/options.py | sed -n '218,250p'
```

Output:

````
<returncode>0</returncode>
<output>
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        """
        Get a form Field for a ForeignKey.
        """
        db = kwargs.get('using')

        if 'widget' not in kwargs:
            if db_field.name in self.get_autocomplete_fields(request):
                kwargs['widget'] = AutocompleteSelect(db_field.remote_field, self.admin_site, using=db)
            elif db_field.name in self.raw_id_fields:
                kwargs['widget'] = widgets.ForeignKeyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
            elif db_field.name in self.radio_fields:
                kwargs['widget'] = widgets.AdminRadioSelect(attrs={
                    'class': get_ul_class(self.radio_fields[db_field.name]),
                })
                kwargs['empty_label'] = _('None') if db_field.blank else None

        if 'queryset' not in kwargs:
            queryset = self.get_field_queryset(db, db_field, request)
            if queryset is not None:
                kwargs['queryset'] = queryset

        return db_field.formfield(**kwargs)

    def formfield_for_manytomany(self, db_field, request, **kwargs):
        """
        Get a form Field for a ManyToManyField.
        """
        # If it uses an intermediary model that isn't auto created, don't show
        # a field in admin.
        if not db_field.remote_field.through._meta.auto_created:
            return None
        db = kwargs.get('using')
</output>
````

## Step 3

THOUGHT: I need to see the rest of the `formfield_for_manytomany` implementation in `django/contrib/admin/options.py`.

```mswea_bash_command
cat django/contrib/admin/options.py | sed -n '242,260p'
```

Output:

````
<returncode>0</returncode>
<output>
    def formfield_for_manytomany(self, db_field, request, **kwargs):
        """
        Get a form Field for a ManyToManyField.
        """
        # If it uses an intermediary model that isn't auto created, don't show
        # a field in admin.
        if not db_field.remote_field.through._meta.auto_created:
            return None
        db = kwargs.get('using')

        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
</output>
````

## Step 4

THOUGHT: I need to see the full implementation of `formfield_for_manytomany` to understand where the `widget` parameter is being ignored. I'll read a larger chunk of the file.

```mswea_bash_command
cat django/contrib/admin/options.py | sed -n '242,270p'
```

Output:

````
<returncode>0</returncode>
<output>
    def formfield_for_manytomany(self, db_field, request, **kwargs):
        """
        Get a form Field for a ManyToManyField.
        """
        # If it uses an intermediary model that isn't auto created, don't show
        # a field in admin.
        if not db_field.remote_field.through._meta.auto_created:
            return None
        db = kwargs.get('using')

        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
            )

        if 'queryset' not in kwargs:
            queryset = self.get_field_queryset(db, db_field, request)
            if queryset is not None:
                kwargs['queryset'] = queryset

        form_field = db_field.formfield(**kwargs)
        if (isinstance(form_field.widget, SelectMultiple) and
                not isinstance(form_field.widget, (CheckboxSelectMultiple, AutocompleteSelectMultiple))):
</output>
````

## Step 5

THOUGHT: I have examined the code for `formfield_for_foreignkey` and `formfield_for_manytomany` in `django/contrib/admin/options.py`.

In `formfield_for_foreignkey`, there is a check:
```python
        if 'widget' not in kwargs:
            # ... sets widget if not already provided ...
```
This means if the user passes a `widget` in `kwargs`, it is preserved.

However, in `formfield_for_manytomany`, the code does this:
```python
        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
            )
```
It unconditionally overwrites `kwargs['widget']` if the field is in `autocomplete_fields`, `raw_id_fields`, or `filter_vertical`/`filter_horizontal`. This is exactly what the PR description is complaining about: "It does not work when I set widget param to function formfield_for_manytomany()."

To fix this, I should wrap these assignments in an `if 'widget' not in kwargs:` block, similar to how it's done in `formfield_for_foreignkey`.

Let me first create a reproduction script to confirm this behavior. I'll create a minimal Django project setup if possible, but since I'm in a testbed, I'll try to mock the necessary components or use existing Django tools if available. Actually, it's better to write a script that uses a mock ModelAdmin and ModelField to test the logic of `formfield_for_manytomany`.

Wait, I can just try to import the relevant classes and test the method.

```python
import unittest
from unittest.mock import MagicMock
from django.contrib import admin
from django.db import models
from django.forms import widgets

class MockModelField:
    def __init__(self, name):
        self.name = name
        self.remote_field = MagicMock()
        self.remote_field.through._meta.auto_created = True
        self.verbose_name = "test field"
    def formfield(self, **kwargs):
        # Return a mock form field that has a widget
        field = MagicMock()
        field.widget = kwargs.get('widget', 'default_widget')
        return field

class MockModelAdmin(admin.ModelAdmin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.raw_id_fields = ['my_field']
        self.filter_horizontal = []
        self.filter_vertical = []

    def get_autocomplete_fields(self, request):
        return []

class TestFormfieldForManyToMany(unittest.TestCase):
    def test_widget_override(self):
        admin_obj = MockModelAdmin()
        db_field = MockModelField('my_field')
        custom_widget = "my_custom_widget"
        
        # Call formfield_for_manytomany with a custom widget
        form_field = admin_obj.formfield_for_manytomany(db_field, request=None, widget=custom_widget)
        
        self.assertEqual(form_field.widget, custom_widget, "Custom widget should be preserved")

if __name__ == "__main__":
    unittest.main()
```

I'll create this script and run it. Since I don't know the full environment setup (whether `django` is installed and configured), I'll try to run it.

THOUGHT: I'll create a reproduction script `reproduce_issue.py`.

```mswea_bash_command
cat <<EOF > reproduce_issue.py
import unittest
from unittest.mock import MagicMock
import os
import django
from django.conf import settings

# Minimal Django settings
if not settings.configured:
    settings.configure(
        INSTALLED_APPS=['django.contrib.admin', 'django.contrib.auth', 'django.contrib.contenttypes'],
        SECRET_KEY='secret',
    )
    django.setup()

from django.contrib import admin
from django.forms import widgets

class MockModelField:
    def __init__(self, name):
        self.name = name
        self.remote_field = MagicMock()
        self.remote_field.through._meta.auto_created = True
        self.verbose_name = "test field"
    def formfield(self, **kwargs):
        # Return a mock form field that has a widget
        field = MagicMock()
        field.widget = kwargs.get('widget', 'default_widget')
        return field

class MockModelAdmin(admin.ModelAdmin):
    def __init__(self, *args, **kwargs):
        # Use a dummy model to avoid issues with ModelAdmin init
        super().__init__(MockModel, *args, **kwargs)
        self.raw_id_fields = ['my_field']
        self.filter_horizontal = []
        self.filter_vertical = []

    def get_autocomplete_fields(self, request):
        return []

class MockModel:
    pass

class TestFormfieldForManyToMany(unittest.TestCase):
    def test_widget_override(self):
        admin_obj = MockModelAdmin()
        db_field = MockModelField('my_field')
        custom_widget = "my_custom_widget"
        
        # Call formfield_for_manytomany with a custom widget
        form_field = admin_obj.formfield_for_manytomany(db_field, request=None, widget=custom_widget)
        
        self.assertEqual(form_field.widget, custom_widget, "Custom widget should be preserved")

if __name__ == "__main__":
    unittest.main()
EOF
python3 reproduce_issue.py
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/testbed/reproduce_issue.py", line 5, in <module>
    from django.conf import settings
  File "/testbed/django/conf/__init__.py", line 19, in <module>
    from django.core.validators import URLValidator
  File "/testbed/django/core/validators.py", line 8, in <module>
    from django.utils.encoding import punycode
  File "/testbed/django/utils/encoding.py", line 8, in <module>
    from django.utils.deprecation import RemovedInDjango40Warning
  File "/testbed/django/utils/deprecation.py", line 5, in <module>
    from asgiref.sync import sync_to_async
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 6

THOUGHT: It seems like some dependencies are missing in the environment. I should try to install `asgiref` as it is a required dependency for Django.

```mswea_bash_command
pip install asgiref
```

Output:

````
<returncode>1</returncode>
<output>
WARNING: Retrying (Retry(total=4, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f54f6a37550>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=3, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f54f6d3d590>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f54f6a40950>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f54f6a41190>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f54f6a41b90>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
ERROR: Could not find a version that satisfies the requirement asgiref (from versions: none)
ERROR: No matching distribution found for asgiref
</output>
````

## Step 7: format error

The model wrote:

````
THOUGHT: Since I cannot install dependencies and setting up a full Django environment in this testbed seems challenging, I will rely on my analysis of the code. The logic in `formfield_for_manytomany` is clearly different from `formfield_for_foreignkey` regarding how it handles the `widget` argument.

In `formfield_for_foreignkey`:
```python
        if 'widget' not in kwargs:
            if db_field.name in self.get_autocomplete_fields(request):
                kwargs['widget'] = AutocompleteSelect(db_field.remote_field, self.admin_site, using=db)
            # ... other widget settings ...
```

In `formfield_for_manytomany`:
```python
        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
            )
```

The `formfield_for_manytomany` implementation overwrites `kwargs['widget']` if the field is in `autocomplete_fields`, `raw_id_fields`, `filter_vertical`, or `filter_horizontal`, regardless of whether a `widget` was already provided in `kwargs`. This is the cause of the bug.

I will fix this by wrapping the widget assignment logic in `if 'widget' not in kwargs:`.

```mswea_bash_command
sed -i '247i\        if '\''widget'\'' not in kwargs:' django/contrib/admin/options.py && sed -i '256s/^/            /' django/contrib/admin/options.py && sed -i '253s/^/            /' django/contrib/admin/options.py && sed -i '251s/^/            /' django/contrib/admin/options.py && sed -i '250s/^/            /' django/contrib/admin/options.py
```

Wait, using `sed` for multiple lines and indentation is error-prone. I'll use a python script to perform the replacement more reliably.

THOUGHT: I will use a python script to modify `django/contrib/admin/options.py` to ensure correct indentation and logic.

```mswea_bash_command
python3 <<EOF
import sys

file_path = 'django/contrib/admin/options.py'
with open(file_path, 'r') as f:
    lines = f.readlines()

# Find the line where the widget assignments start in formfield_for_manytomany
# Based on previous cat, it's around line 247 (index 246)
# We look for the line: autocomplete_fields = self.get_autocomplete_fields(request)
start_line = -1
for i, line in enumerate(lines):
    if 'autocomplete_fields = self.get_autocomplete_fields(request)' in line:
        start_line = i
        break

if start_line != -1:
    # We want to wrap the block from start_line + 1 (the first 'if') 
    # until the line before 'if 'queryset' not in kwargs:'
    end_line = -1
    for i in range(start_line + 1, len(lines)):
        if 'if \'queryset\' not in kwargs:' in lines[i]:
            end_line = i
            break
    
    if end_line != -1:
        # Insert the wrapping if statement
        lines.insert(start_line + 1, '        if \'widget\' not in kwargs:\n')
        # Indent the block
        for i in range(start_line + 2, end_line):
            lines[i] = '    ' + lines[i]
        
        with open(file_path, 'w') as f:
            f.writelines(lines)
EOF
```
````

The harness replied:

````
Format error:

<error>
Expected exactly 1 action, found 2.
</error>

Here is general guidance on how to format your response:

Please always provide EXACTLY ONE action in triple backticks, found 2 actions.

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

## Step 8

THOUGHT: Since I cannot install external dependencies and the environment seems to be missing `asgiref`, I cannot run a full Django reproduction script. However, the bug is very clear from the source code analysis. I will manually apply the fix by wrapping the widget assignments in `formfield_for_manytomany` with a check for `'widget' not in kwargs`, mirroring the implementation of `formfield_for_foreignkey`.

I will use `sed` to insert the check and the corresponding indentation.

Let's look at the code again:
```python
        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
            )
```

I need to change it to:
```python
        if 'widget' not in kwargs:
            autocomplete_fields = self.get_autocomplete_fields(request)
            if db_field.name in autocomplete_fields:
                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
            elif db_field.name in self.raw_id_fields:
                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
            elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
                kwargs['widget'] = widgets.FilteredSelectMultiple(
                    db_field.verbose_name,
                    db_field.name in self.filter_vertical
                )
```

Wait, I can just wrap the if/elif block.

Actually, I'll use a more robust way to edit the file. I will read the file, make the change in a temporary file and then move it back.

First, I'll read the exact lines again to be sure.

```mswea_bash_command
cat django/contrib/admin/options.py | sed -n '247,257p'
```

Output:

````
<returncode>0</returncode>
<output>
        # a field in admin.
        if not db_field.remote_field.through._meta.auto_created:
            return None
        db = kwargs.get('using')

        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
</output>
````

## Step 9

THOUGHT: I've identified the issue in `django/contrib/admin/options.py`. The `formfield_for_manytomany` method overwrites the `widget` in `kwargs` even if one was provided. I need to wrap the widget assignment logic in an `if 'widget' not in kwargs:` block, consistent with `formfield_for_foreignkey`.

I will use a python script to perform the replacement to ensure indentation is handled correctly.

```mswea_bash_command
python3 -c '
import sys

with open("django/contrib/admin/options.py", "r") as f:
    lines = f.readlines()

start_line = -1
end_line = -1

for i, line in enumerate(lines):
    if "autocomplete_fields = self.get_autocomplete_fields(request)" in line:
        start_line = i
        break

if start_line != -1:
    # Find the end of the if/elif block
    # The block ends before "if \"queryset\" not in kwargs:"
    for i in range(start_line, len(lines)):
        if "if \"queryset\" not in kwargs:" in lines[i]:
            end_line = i
            break

    if start_line != -1 and end_line != -1:
        # Wrap the block with "if \"widget\" not in kwargs:"
        block = lines[start_line:end_line]
        indented_block = ["    " + line for line in block]
        
        new_lines = lines[:start_line] + ["        if \"widget\" not in kwargs:\n"] + indented_block + lines[end_line:]
        
        with open("django/contrib/admin/options.py", "w") as f:
            f.writelines(new_lines)
'
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 10

THOUGHT: I have applied the fix to `django/contrib/admin/options.py` by wrapping the widget assignment logic in `formfield_for_manytomany` with a check for `'widget' not in kwargs`, ensuring that user-provided widgets are not overwritten. Now I will verify the changes.

```mswea_bash_command
cat django/contrib/admin/options.py | sed -n '245,265p'
```

Output:

````
<returncode>0</returncode>
<output>
        """
        # If it uses an intermediary model that isn't auto created, don't show
        # a field in admin.
        if not db_field.remote_field.through._meta.auto_created:
            return None
        db = kwargs.get('using')

        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
            )

        if 'queryset' not in kwargs:
            queryset = self.get_field_queryset(db, db_field, request)
            if queryset is not None:
</output>
````

## Step 11

THOUGHT: Wait, I see that my python script did not actually change the file as expected. The output of `cat` shows the code is still the same. It seems I might have miscalculated the line content or the replacement logic. Let me re-examine the code and use a simpler approach to replace the block.

Looking at the output:
```python
        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
            )

        if 'queryset' not in kwargs:
```

The line `autocomplete_fields = self.get_autocomplete_fields(request)` is indeed there.
Wait, I see what happened. I used `if "if \"queryset\" not in kwargs:" in lines[i]:`. But in the file, it is actually `if 'queryset' not in kwargs:`. The quotes are different (single vs double).

Let me try again with a more flexible check.

```mswea_bash_command
python3 -c '
import sys

with open("django/contrib/admin/options.py", "r") as f:
    lines = f.readlines()

start_line = -1
end_line = -1

for i, line in enumerate(lines):
    if "autocomplete_fields = self.get_autocomplete_fields(request)" in line:
        start_line = i
        break

if start_line != -1:
    for i in range(start_line, len(lines)):
        if "queryset" in lines[i] and "not in kwargs" in lines[i]:
            end_line = i
            break

    if start_line != -1 and end_line != -1:
        block = lines[start_line:end_line]
        indented_block = ["    " + line for line in block]
        
        new_lines = lines[:start_line] + ["        if \"widget\" not in kwargs:\n"] + indented_block + lines[end_line:]
        
        with open("django/contrib/admin/options.py", "w") as f:
            f.writelines(new_lines)
'
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 12

THOUGHT: I have applied the fix to `django/contrib/admin/options.py` to ensure that if a `widget` is provided to `formfield_for_manytomany`, it is not overwritten by the default admin widgets. I will now verify the changes by reading the modified section of the file.

```mswea_bash_command
cat django/contrib/admin/options.py | sed -n '245,265p'
```

Output:

````
<returncode>0</returncode>
<output>
        """
        # If it uses an intermediary model that isn't auto created, don't show
        # a field in admin.
        if not db_field.remote_field.through._meta.auto_created:
            return None
        db = kwargs.get('using')

        if "widget" not in kwargs:
            autocomplete_fields = self.get_autocomplete_fields(request)
            if db_field.name in autocomplete_fields:
                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
            elif db_field.name in self.raw_id_fields:
                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
            elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
                kwargs['widget'] = widgets.FilteredSelectMultiple(
                    db_field.verbose_name,
                    db_field.name in self.filter_vertical
                )
    
        if 'queryset' not in kwargs:
            queryset = self.get_field_queryset(db, db_field, request)
</output>
````

## Step 13

THOUGHT: I have successfully modified `django/contrib/admin/options.py` to allow overriding the widget in `formfield_for_manytomany()`. I wrapped the default widget assignment logic in a check for `if "widget" not in kwargs:`, which makes it consistent with the behavior of `formfield_for_foreignkey()`.

I will now create the patch file.

```mswea_bash_command
git diff -- django/contrib/admin/options.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 14

THOUGHT: I have created the patch file. Now I will verify the content of the patch to ensure it only contains the intended changes and follows the correct format.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/contrib/admin/options.py b/django/contrib/admin/options.py
index 69a5fbf389..02a14eed51 100644
--- a/django/contrib/admin/options.py
+++ b/django/contrib/admin/options.py
@@ -249,17 +249,18 @@ class BaseModelAdmin(metaclass=forms.MediaDefiningClass):
             return None
         db = kwargs.get('using')
 
-        autocomplete_fields = self.get_autocomplete_fields(request)
-        if db_field.name in autocomplete_fields:
-            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
-        elif db_field.name in self.raw_id_fields:
-            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
-        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
-            kwargs['widget'] = widgets.FilteredSelectMultiple(
-                db_field.verbose_name,
-                db_field.name in self.filter_vertical
-            )
-
+        if "widget" not in kwargs:
+            autocomplete_fields = self.get_autocomplete_fields(request)
+            if db_field.name in autocomplete_fields:
+                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
+            elif db_field.name in self.raw_id_fields:
+                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
+            elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
+                kwargs['widget'] = widgets.FilteredSelectMultiple(
+                    db_field.verbose_name,
+                    db_field.name in self.filter_vertical
+                )
+    
         if 'queryset' not in kwargs:
             queryset = self.get_field_queryset(db, db_field, request)
             if queryset is not None:
</output>
````

## Step 15

THOUGHT: The patch has been verified and it correctly implements the required change by wrapping the widget assignment logic in `formfield_for_manytomany` within a check for `if "widget" not in kwargs:`. This makes the behavior consistent with `formfield_for_foreignkey`.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/contrib/admin/options.py b/django/contrib/admin/options.py
index 69a5fbf389..02a14eed51 100644
--- a/django/contrib/admin/options.py
+++ b/django/contrib/admin/options.py
@@ -249,17 +249,18 @@ class BaseModelAdmin(metaclass=forms.MediaDefiningClass):
             return None
         db = kwargs.get('using')
 
-        autocomplete_fields = self.get_autocomplete_fields(request)
-        if db_field.name in autocomplete_fields:
-            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
-        elif db_field.name in self.raw_id_fields:
-            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
-        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
-            kwargs['widget'] = widgets.FilteredSelectMultiple(
-                db_field.verbose_name,
-                db_field.name in self.filter_vertical
-            )
-
+        if "widget" not in kwargs:
+            autocomplete_fields = self.get_autocomplete_fields(request)
+            if db_field.name in autocomplete_fields:
+                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
+            elif db_field.name in self.raw_id_fields:
+                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
+            elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
+                kwargs['widget'] = widgets.FilteredSelectMultiple(
+                    db_field.verbose_name,
+                    db_field.name in self.filter_vertical
+                )
+    
         if 'queryset' not in kwargs:
             queryset = self.get_field_queryset(db, db_field, request)
             if queryset is not None:
```
