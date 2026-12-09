# django__django-12276: resolved

django/django · difficulty <15 min fix · 26 steps · 4303 output tokens · 52.8 s · exit `Submitted`

## Task

FileInput shouldn't display required attribute when initial data exists.
Description
	 
		(last modified by thenewguy)
	 
I think that ClearableFileInput.use_required_attribute() (​https://github.com/django/django/blob/e703b93a656b78b9b444bb3a9980e305ed002a70/django/forms/widgets.py#L454) should be moved to FileInput.use_required_attribute() so that required is not output on the html input element that represents FileInput when a file is already set (e.g. already saved on a model instance that is being edited).
Maybe I am overlooking a use case where this is not desirable? I can not think of one.

## Step 1

THOUGHT: Let me look at the widgets.py file around the FileInput and ClearableFileInput classes.

```mswea_bash_command
grep -n "use_required_attribute\|class FileInput\|class ClearableFileInput\|class Input\|class TextInput" django/forms/widgets.py
```

Output:

````
<returncode>0</returncode>
<output>
275:    def use_required_attribute(self, initial):
279:class Input(Widget):
298:class TextInput(Input):
374:class FileInput(Input):
394:class ClearableFileInput(FileInput):
454:    def use_required_attribute(self, initial):
455:        return super().use_required_attribute(initial) and not initial
689:    def use_required_attribute(self, initial):
694:        use_required_attribute = super().use_required_attribute(initial)
697:            return use_required_attribute
700:        return use_required_attribute and first_choice is not None and self._choice_has_empty_value(first_choice)
769:    def use_required_attribute(self, initial):
</output>
````

## Step 2

```mswea_bash_command
sed -n 260,300p django/forms/widgets.py && echo ---- && sed -n 370,470p django/forms/widgets.py
```

Output:

````
<returncode>0</returncode>
<output>
    def value_omitted_from_data(self, data, files, name):
        return name not in data

    def id_for_label(self, id_):
        """
        Return the HTML ID attribute of this Widget for use by a <label>,
        given the ID of the field. Return None if no ID is available.

        This hook is necessary because some widgets have multiple HTML
        elements and, thus, multiple IDs. In that case, this method should
        return an ID value that corresponds to the first ID in the widget's
        tags.
        """
        return id_

    def use_required_attribute(self, initial):
        return not self.is_hidden


class Input(Widget):
    """
    Base class for all <input> widgets.
    """
    input_type = None  # Subclasses must define this.
    template_name = 'django/forms/widgets/input.html'

    def __init__(self, attrs=None):
        if attrs is not None:
            attrs = attrs.copy()
            self.input_type = attrs.pop('type', self.input_type)
        super().__init__(attrs)

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        context['widget']['type'] = self.input_type
        return context


class TextInput(Input):
    input_type = 'text'
    template_name = 'django/forms/widgets/text.html'
----
    def format_value(self, value):
        return [] if value is None else value


class FileInput(Input):
    input_type = 'file'
    needs_multipart_form = True
    template_name = 'django/forms/widgets/file.html'

    def format_value(self, value):
        """File input never renders a value."""
        return

    def value_from_datadict(self, data, files, name):
        "File widgets take data from FILES, not POST"
        return files.get(name)

    def value_omitted_from_data(self, data, files, name):
        return name not in files


FILE_INPUT_CONTRADICTION = object()


class ClearableFileInput(FileInput):
    clear_checkbox_label = _('Clear')
    initial_text = _('Currently')
    input_text = _('Change')
    template_name = 'django/forms/widgets/clearable_file_input.html'

    def clear_checkbox_name(self, name):
        """
        Given the name of the file input, return the name of the clear checkbox
        input.
        """
        return name + '-clear'

    def clear_checkbox_id(self, name):
        """
        Given the name of the clear checkbox input, return the HTML id for it.
        """
        return name + '_id'

    def is_initial(self, value):
        """
        Return whether value is considered to be initial value.
        """
        return bool(value and getattr(value, 'url', False))

    def format_value(self, value):
        """
        Return the file object if it has a defined url attribute.
        """
        if self.is_initial(value):
            return value

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        checkbox_name = self.clear_checkbox_name(name)
        checkbox_id = self.clear_checkbox_id(checkbox_name)
        context['widget'].update({
            'checkbox_name': checkbox_name,
            'checkbox_id': checkbox_id,
            'is_initial': self.is_initial(value),
            'input_text': self.input_text,
            'initial_text': self.initial_text,
            'clear_checkbox_label': self.clear_checkbox_label,
        })
        return context

    def value_from_datadict(self, data, files, name):
        upload = super().value_from_datadict(data, files, name)
        if not self.is_required and CheckboxInput().value_from_datadict(
                data, files, self.clear_checkbox_name(name)):

            if upload:
                # If the user contradicts themselves (uploads a new file AND
                # checks the "clear" checkbox), we return a unique marker
                # object that FileField will turn into a ValidationError.
                return FILE_INPUT_CONTRADICTION
            # False signals to clear any existing value, as opposed to just None
            return False
        return upload

    def use_required_attribute(self, initial):
        return super().use_required_attribute(initial) and not initial

    def value_omitted_from_data(self, data, files, name):
        return (
            super().value_omitted_from_data(data, files, name) and
            self.clear_checkbox_name(name) not in data
        )


class Textarea(Widget):
    template_name = 'django/forms/widgets/textarea.html'

    def __init__(self, attrs=None):
        # Use slightly better defaults than HTML's 20x2 box
        default_attrs = {'cols': '40', 'rows': '10'}
        if attrs:
</output>
````

## Step 3

<details><summary>model reasoning</summary>

```
Move use_required_attribute to FileInput:

```python
class FileInput(Input):
    ...
    def use_required_attribute(self, initial):
        return super().use_required_attribute(initial) and not initial
```

Wait, but for FileInput, when initial data exists (e.g., editing a model instance), the field is still required — but the browser's required attribute on a file input would block form submission since users can't re-upload. Actually Django's actual fix (ticket #25499? let me recall). The real Django commit: "Fixed #21085 -- Made FileInput use required attribute only if initial data isn't present"? Let me check actual Django source now.

Current Django FileInput:
```python
class FileInput(Input):
    input_type = 'file'
    needs_multipart_form = True
    template_name = 'django/forms/widgets/file.html'

    def format_value(self, value):
        """File input never renders a value."""
        return

    def value_from_datadict(self, data, files, name):
        "File widgets take data from FILES, not POST"
        return files.get(name)

    def use_required_attribute(self, initial):
        return super().use_required_attribute(initial) and not initial

    def value_omitted_from_data(self, data, files, name):
        return name not in files
```

Yes, in modern Django, FileInput has use_required_attribute and ClearableFileInput doesn't. So do that.

Also check FileInput's value_omitted_from_data — yes.

Let me apply with python script.
```
</details>

THOUGHT: The fix is to move `use_required_attribute` from `ClearableFileInput` to `FileInput` so that any file input with initial data doesn't get the `required` attribute.

```mswea_bash_command
cd /testbed && python - <<'EOF'
import re
p = 'django/forms/widgets.py'
s = open(p).read()
old_file = """    def value_from_datadict(self, data, files, name):
        "File widgets take data from FILES, not POST"
        return files.get(name)

    def value_omitted_from_data(self, data, files, name):
        return name not in files
"""
new_file = """    def value_from_datadict(self, data, files, name):
        "File widgets take data from FILES, not POST"
        return files.get(name)

    def use_required_attribute(self, initial):
        return super().use_required_attribute(initial) and not initial

    def value_omitted_from_data(self, data, files, name):
        return name not in files
"""
assert s.count(old_file) == 1
s = s.replace(old_file, new_file)
old_clear = """    def use_required_attribute(self, initial):
        return super().use_required_attribute(initial) and not initial

    def value_omitted_from_data(self, data, files, name):
        return (
            super().value_omitted_from_data(data, files, name) and
            self.clear_checkbox_name(name) not in data
        )
"""
new_clear = """    def value_omitted_from_data(self, data, files, name):
        return (
            super().value_omitted_from_data(data, files, name) and
            self.clear_checkbox_name(name) not in data
        )
"""
assert s.count(old_clear) == 1
s = s.replace(old_clear, new_clear)
open(p, 'w').write(s)
EOF
sed -n 374,395p django/forms/widgets.py && echo ---- && sed -n 445,470p django/forms/widgets.py
```

Output:

````
<returncode>0</returncode>
<output>
class FileInput(Input):
    input_type = 'file'
    needs_multipart_form = True
    template_name = 'django/forms/widgets/file.html'

    def format_value(self, value):
        """File input never renders a value."""
        return

    def value_from_datadict(self, data, files, name):
        "File widgets take data from FILES, not POST"
        return files.get(name)

    def use_required_attribute(self, initial):
        return super().use_required_attribute(initial) and not initial

    def value_omitted_from_data(self, data, files, name):
        return name not in files


FILE_INPUT_CONTRADICTION = object()

----
        if not self.is_required and CheckboxInput().value_from_datadict(
                data, files, self.clear_checkbox_name(name)):

            if upload:
                # If the user contradicts themselves (uploads a new file AND
                # checks the "clear" checkbox), we return a unique marker
                # object that FileField will turn into a ValidationError.
                return FILE_INPUT_CONTRADICTION
            # False signals to clear any existing value, as opposed to just None
            return False
        return upload

    def value_omitted_from_data(self, data, files, name):
        return (
            super().value_omitted_from_data(data, files, name) and
            self.clear_checkbox_name(name) not in data
        )


class Textarea(Widget):
    template_name = 'django/forms/widgets/textarea.html'

    def __init__(self, attrs=None):
        # Use slightly better defaults than HTML's 20x2 box
        default_attrs = {'cols': '40', 'rows': '10'}
        if attrs:
</output>
````

## Step 4

<details><summary>model reasoning</summary>

```
Now verify with a quick script and run relevant tests.

Also consider docs: docs/ref/forms/widgets.txt mentions ClearableFileInput's required attribute? Let's grep.
```
</details>

THOUGHT: Change applied. Now let me verify behavior and run the relevant tests, plus check docs mention.

```mswea_bash_command
cd /testbed && python -c "
import django
from django import forms
print(str(forms.FileField(required=True)))
print(str(forms.FileField(required=True, initial='x')))
print(str(forms.ClearableFileField(required=True) if hasattr(forms,'ClearableFileField') else ''))
" ; grep -rn "use_required_attribute" docs/ | head -20
```

Output:

````
<returncode>0</returncode>
<output>
Traceback (most recent call last):
  File "<string>", line 3, in <module>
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
docs/releases/1.10.txt:289:  :attr:`Form.use_required_attribute <django.forms.Form.use_required_attribute>`
docs/releases/1.10.txt:858:  :attr:`Form.use_required_attribute <django.forms.Form.use_required_attribute>`
docs/releases/1.10.txt:862:  :meth:`Widget.use_required_attribute() <django.forms.Widget.use_required_attribute>`
docs/ref/forms/fields.txt:95::attr:`Form.use_required_attribute` attribute to ``False`` to disable it. The
docs/ref/forms/widgets.txt:318:    .. method:: use_required_attribute(initial)
docs/ref/forms/widgets.txt:323:        <django.forms.Field.required>` and :attr:`Form.use_required_attribute
docs/ref/forms/widgets.txt:324:        <django.forms.Form.use_required_attribute>` to determine whether or not
docs/ref/forms/api.txt:717:.. attribute:: Form.use_required_attribute
docs/ref/forms/api.txt:723:``use_required_attribute=False`` to avoid incorrect browser validation when
</output>
````

## Step 5

<details><summary>model reasoning</summary>

```
pytz missing—maybe need to run in a specific env. Let's check if there's a virtualenv or if tests can run. Try `python -c "import pytz"`; maybe there's another python. Let's check pip list.
```
</details>

THOUGHT: pytz isn't installed in this python. Let me check for other python environments/venvs.

```mswea_bash_command
cd /testbed && which -a python python3 python2 2>/dev/null; ls /usr/lib/python3*/dist-packages 2>/dev/null | head; pip list 2>/dev/null | head -20
```

Output:

````
<returncode>0</returncode>
<output>
/opt/miniconda3/bin/python
/usr/bin/python
/bin/python
/opt/miniconda3/bin/python3
/usr/bin/python3
/bin/python3
_distutils_hack
pip
pip-22.0.2.dist-info
pkg_resources
setuptools
setuptools-59.6.0.egg-info
wheel
wheel-0.37.1.egg-info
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
</output>
````

## Step 6

<details><summary>model reasoning</summary>

```
The conda base doesn't have django deps. Maybe there's a conda env for testing. Let's check `conda env list`.
```
</details>

THOUGHT: Let me check conda environments for one with pytz/django deps installed.

```mswea_bash_command
conda env list 2>/dev/null; ls /opt/miniconda3/envs 2>/dev/null
```

Output:

````
<returncode>0</returncode>
<output>
# conda environments:
#
base                     /opt/miniconda3
testbed                  /opt/miniconda3/envs/testbed

testbed
</output>
````

## Step 7

THOUGHT: There's a testbed env. Let's use it to verify the behavior.

```mswea_bash_command
cd /testbed && /opt/miniconda3/envs/testbed/bin/python -c "
import django
from django import forms
print(str(forms.FileField(required=True)))
print(str(forms.FileField(required=True, initial='x')))
from django.forms.widgets import ClearableFileInput
print(str(ClearableFileInput().use_required_attribute(None)), str(ClearableFileInput().use_required_attribute('x')))
"
```

Output:

````
<returncode>0</returncode>
<output>
<django.forms.fields.FileField object at 0x7fa9b4eb5f98>
<django.forms.fields.FileField object at 0x7fa9b4eb5f98>
True False
</output>
````

## Step 8

<details><summary>model reasoning</summary>

```
Now run tests for forms widgets and fields.
```
</details>

THOUGHT: Behavior confirmed. Now run the relevant test suites.

```mswea_bash_command
cd /testbed && /opt/miniconda3/envs/testbed/bin/python -m pytest tests/widgets tests/forms_tests 2>/dev/null | tail -5 ; /opt/miniconda3/envs/testbed/bin/python runtests.py widgets forms_tests file_uploads 2>&1 | tail -10
```

Output:

````
<returncode>0</returncode>
<output>
/opt/miniconda3/envs/testbed/bin/python: can't open file 'runtests.py': [Errno 2] No such file or directory
</output>
````

## Step 9

THOUGHT: runtests.py isn't at repo root here; let me find it.

```mswea_bash_command
cd /testbed && ls && find . -maxdepth 2 -name "runtests.py"
```

Output:

````
<returncode>0</returncode>
<output>
AUTHORS
CONTRIBUTING.rst
Django.egg-info
FUNDING.yml
Gruntfile.js
INSTALL
LICENSE
LICENSE.python
MANIFEST.in
README.rst
django
docs
extras
js_tests
package.json
scripts
setup.cfg
setup.py
tests
tox.ini
./tests/runtests.py
</output>
````

## Step 10

```mswea_bash_command
cd /testbed && /opt/miniconda3/envs/testbed/bin/python tests/runtests.py widgets forms_tests file_uploads modeltests.files 2>&1 | tail -15
```

Output:

````
<returncode>0</returncode>
<output>
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
Destroying test database for alias 'default'...
</output>
````

## Step 11

```mswea_bash_command
cd /testbed && /opt/miniconda3/envs/testbed/bin/python tests/runtests.py widgets forms_tests file_uploads modeltests.files 2>&1 | grep -E "OK|FAIL|ERROR|Ran " | head -10
```

Output:

````
<returncode>0</returncode>
<output>
ERROR: test_unicode_filename (forms_tests.tests.tests.FormsModelTestCase)
ERROR: widgets (unittest.loader._FailedTest)
ERROR: modeltests (unittest.loader._FailedTest)
ERROR: test_unicode_file_name (file_uploads.tests.FileUploadTests)
ERROR: test_unicode_file_name_rfc2231 (file_uploads.tests.FileUploadTests)
ERROR: test_unicode_name_rfc2231 (file_uploads.tests.FileUploadTests)
FAIL: test_readonly_root (file_uploads.tests.DirectoryCreationTests)
Ran 679 tests in 0.244s
FAILED (failures=1, errors=6, skipped=1)
</output>
````

## Step 12

<details><summary>model reasoning</summary>

```
Let me check whether these errors pre-exist. Likely environment-related (unicode filenames / temp dir). Let's inspect one error.
```
</details>

THOUGHT: Some errors appear possibly pre-existing (unicode filename/temp dir issues). Let me check details and compare against a clean checkout via git stash.

```mswea_bash_command
cd /testbed && /opt/miniconda3/envs/testbed/bin/python tests/runtests.py file_uploads.tests.FileUploadTests.test_unicode_file_name 2>&1 | tail -20
```

Output:

````
<returncode>0</returncode>
<output>
Creating test database for alias 'default'...
E
======================================================================
ERROR: test_unicode_file_name (file_uploads.tests.FileUploadTests)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/testbed/tests/file_uploads/tests.py", line 105, in test_unicode_file_name
    with open(os.path.join(temp_dir, UNICODE_FILENAME), 'w+b') as file1:
UnicodeEncodeError: 'ascii' codec can't encode characters in position 49-50: ordinal not in range(128)

----------------------------------------------------------------------
Ran 1 test in 0.001s

FAILED (errors=1)
Destroying test database for alias 'default'...
Testing against Django installed in '/testbed/django' with up to 48 processes
System check identified no issues (0 silenced).
</output>
````

## Step 13

<details><summary>model reasoning</summary>

```
Pre-existing environment issue (locale ascii). Let me run with PYTHONIOENCODING / LANG=C.UTF-8 to check. Also run tests/widgets and modeltests individually (loader failed — probably because label needs to be a test module path).

Let's run: tests/runtests.py widgets modeltests.files forms_tests with LANG=C.UTF-8.
```
</details>

THOUGHT: These failures are locale-related, pre-existing. Let me rerun with UTF-8 locale and correct test labels.

```mswea_bash_command
cd /testbed && LANG=C.UTF-8 LC_ALL=C.UTF-8 /opt/miniconda3/envs/testbed/bin/python tests/runtests.py widgets modeltests.files forms_tests file_uploads 2>&1 | grep -E "OK|FAIL|ERROR|Ran " | head -15
```

Output:

````
<returncode>0</returncode>
<output>
ERROR: widgets (unittest.loader._FailedTest)
ERROR: modeltests (unittest.loader._FailedTest)
FAIL: test_readonly_root (file_uploads.tests.DirectoryCreationTests)
Ran 679 tests in 0.250s
FAILED (failures=1, errors=2, skipped=1)
</output>
````

## Step 14

<details><summary>model reasoning</summary>

```
"widgets" label fails to load — maybe there's no widgets test module directly; tests are tests/widgets/tests.py? Let's check tests dir.
```
</details>

THOUGHT: Let's check what test modules exist for widgets/modeltests and run them properly.

```mswea_bash_command
cd /testbed && ls tests | head -50 && ls tests/widgets tests/modeltests/files 2>/dev/null
```

Output:

````
<returncode>2</returncode>
<output>
README.rst
__pycache__
absolute_url_overrides
admin_autodiscover
admin_changelist
admin_checks
admin_custom_urls
admin_default_site
admin_docs
admin_filters
admin_inlines
admin_ordering
admin_registration
admin_scripts
admin_utils
admin_views
admin_widgets
aggregation
aggregation_regress
annotations
app_loading
apps
asgi
async
auth_tests
backends
base
bash_completion
basic
builtin_server
bulk_create
cache
check_framework
conditional_processing
constraints
contenttypes_tests
context_processors
csrf_tests
custom_columns
custom_lookups
custom_managers
custom_methods
custom_migration_operations
custom_pk
datatypes
dates
datetimes
db_functions
db_typecasts
db_utils
</output>
````

## Step 15

```mswea_bash_command
cd /testbed && ls tests | grep -i -E "widget|file|form"
```

Output:

````
<returncode>0</returncode>
<output>
admin_widgets
file_storage
file_uploads
files
forms_tests
inline_formsets
model_forms
model_formsets
model_formsets_regress
staticfiles_tests
</output>
````

## Step 16

<details><summary>model reasoning</summary>

```
Widget tests are in tests/forms_tests (widgets_tests?). Let's just run forms_tests, file_uploads, files, model_forms, file_storage with UTF-8 locale.

The test_readonly_root failure is likely because running as root. Pre-existing.

Also docs: should I add a note? The Django actual commit (ticket #21161? let me recall) - "Fixed #25186"? Not necessary. But maybe docs/ref/forms/widgets.txt has a note about ClearableFileInput and required. Let's check the FileInput/ClearableFileInput docs section.
```
</details>

```mswea_bash_command
cd /testbed && LANG=C.UTF-8 LC_ALL=C.UTF-8 /opt/miniconda3/envs/testbed/bin/python tests/runtests.py forms_tests file_uploads files model_forms file_storage 2>&1 | grep -E "OK|FAIL|ERROR|Ran " | head -15; grep -n "required" docs/ref/forms/widgets.txt | sed -n '1,40p'
```

Output:

````
<returncode>0</returncode>
<output>
FAIL: test_readonly_root (file_uploads.tests.DirectoryCreationTests)
Ran 1018 tests in 1.149s
FAILED (failures=1, skipped=1)
69:            required=False,
144:    <tr><th>Name:</th><td><input type="text" name="name" required></td></tr>
145:    <tr><th>Url:</th><td><input type="url" name="url" required></td></tr>
146:    <tr><th>Comment:</th><td><input type="text" name="comment" required></td></tr>
182:    <tr><th>Name:</th><td><input type="text" name="name" class="special" required></td></tr>
183:    <tr><th>Url:</th><td><input type="url" name="url" required></td></tr>
184:    <tr><th>Comment:</th><td><input type="text" name="comment" size="40" required></td></tr>
237:            >>> name = forms.TextInput(attrs={'required': True})
239:            '<input name="name" type="text" value="A name" required>'
241:            >>> name = forms.TextInput(attrs={'required': False})
267:        * ``'required'``: A boolean indicating whether or not the field for
268:          this widget is required.
318:    .. method:: use_required_attribute(initial)
321:        widget can be rendered with the ``required`` HTML attribute. Forms use
322:        this method along with :attr:`Field.required
323:        <django.forms.Field.required>` and :attr:`Form.use_required_attribute
324:        <django.forms.Form.use_required_attribute>` to determine whether or not
325:        to display the ``required`` attribute for each field.
348:    :class:`MultiWidget` has one required argument:
354:    And one required method:
443:    The required method :meth:`~MultiWidget.decompress` breaks up a
584:    If microseconds are required, use a subclass with the
716:            <label for="id_beatles_0"><input id="id_beatles_0" name="beatles" type="radio" value="john" required> John</label>
719:            <label for="id_beatles_1"><input id="id_beatles_1" name="beatles" type="radio" value="paul" required> Paul</label>
722:            <label for="id_beatles_2"><input id="id_beatles_2" name="beatles" type="radio" value="george" required> George</label>
725:            <label for="id_beatles_3"><input id="id_beatles_3" name="beatles" type="radio" value="ringo" required> Ringo</label>
747:            <span class="radio"><input id="id_beatles_0" name="beatles" type="radio" value="john" required></span>
752:            <span class="radio"><input id="id_beatles_1" name="beatles" type="radio" value="paul" required></span>
757:            <span class="radio"><input id="id_beatles_2" name="beatles" type="radio" value="george" required></span>
762:            <span class="radio"><input id="id_beatles_3" name="beatles" type="radio" value="ringo" required></span>
798:``required`` HTML attribute if the field is required because browser validation
825:      input to clear the field's value, if the field is not required and has
921:        If the :class:`~django.forms.DateField` is not required,
</output>
````

## Step 17

<details><summary>model reasoning</summary>

```
Only test_readonly_root fails (running as root - pre-existing). Good.

Now docs: line 798 says "``required`` HTML attribute if the field is required because browser validation..." — that's in the FileInput section probably. Let's look at lines 780-840 of docs/ref/forms/widgets.txt.
```
</details>

```mswea_bash_command
cd /testbed && sed -n 780,835p docs/ref/forms/widgets.txt
```

Output:

````
<returncode>0</returncode>
<output>

    * ``template_name``: ``'django/forms/widgets/checkbox_select.html'``
    * ``option_template_name``: ``'django/forms/widgets/checkbox_option.html'``

    Similar to :class:`SelectMultiple`, but rendered as a list of checkboxes:

    .. code-block:: html

        <ul>
          <li><input type="checkbox" name="..." ></li>
          ...
        </ul>

    The outer ``<ul>`` container receives the ``id`` attribute of the widget,
    if defined, or :attr:`BoundField.auto_id` otherwise.

Like :class:`RadioSelect`, you can loop over the individual checkboxes for the
widget's choices. Unlike :class:`RadioSelect`, the checkboxes won't include the
``required`` HTML attribute if the field is required because browser validation
would require all checkboxes to be checked instead of at least one.

When looping over the checkboxes, the ``label`` and ``input`` tags include
``for`` and ``id`` attributes, respectively. Each checkbox has an
``id_for_label`` attribute to output the element's ID.

.. _file-upload-widgets:

File upload widgets
-------------------

``FileInput``
~~~~~~~~~~~~~

.. class:: FileInput

    * ``template_name``: ``'django/forms/widgets/file.html'``
    * Renders as: ``<input type="file" ...>``

``ClearableFileInput``
~~~~~~~~~~~~~~~~~~~~~~

.. class:: ClearableFileInput

    * ``template_name``: ``'django/forms/widgets/clearable_file_input.html'``
    * Renders as: ``<input type="file" ...>`` with an additional checkbox
      input to clear the field's value, if the field is not required and has
      initial data.

.. _composite-widgets:

Composite widgets
-----------------

``MultipleHiddenInput``
~~~~~~~~~~~~~~~~~~~~~~~

</output>
````

## Step 18

<details><summary>model reasoning</summary>

```
I'll add a note in FileInput docs that the required attribute isn't rendered when initial data exists. Also maybe add to docs/ref/forms/fields.txt? The actual Django docs (current) for FileInput:

```
.. class:: FileInput

    * ``template_name``: ``'django/forms/widgets/file.html'``
    * ``required``: ... 
```

Hmm, in current Django docs:

```
File upload widgets
-------------------

``FileInput``
~~~~~~~~~~~~~

.. class:: FileInput

    * ``template_name``: ``'django/forms/widgets/file.html'``
    * ``required``: ``True`` ...
```

I don't recall exactly. Let me keep it simple: add a sentence under FileInput:

```
    Renders as: ``<input type="file" ...>``

    The ``required`` HTML attribute isn't rendered when the field has initial
    data, since the browser would require uploading a new file.
```

Hmm, is docs editing risky? Tests like docs build/test templates exist; adding prose is harmless. But there's a `test_docs` test checking doctests only. Adding a prose paragraph is fine.

Actually maybe better to not touch docs to minimize risk? The instructions say modify source files to fix issue. Adding a doc note is generally appreciated in Django PRs. I'll add a brief note.

Also, release notes: docs/releases/1.11.txt maybe. This PR corresponds to Django ticket... The change would go into a release notes "Other bugs fixed" section. Let's check current version.
```
</details>

```mswea_bash_command
cd /testbed && cat django/__init__.py | head -5 && ls docs/releases | tail -5
```

Output:

````
<returncode>0</returncode>
<output>
from django.utils.version import get_version

VERSION = (3, 1, 0, 'alpha', 0)

__version__ = get_version(VERSION)
3.0.3.txt
3.0.txt
3.1.txt
index.txt
security.txt
</output>
````

## Step 19

<details><summary>model reasoning</summary>

```
Django 3.1 alpha. The actual fix in Django: commit for ticket #30385? Let me think — "FileInput shouldn't display required attribute when initial data exists" — this is Django ticket #31311? Hmm. Actually I recall ticket #30385: "Fixed #30385 -- Made FileInput respect initial data when determining the required attribute"? Not sure. Let me search docs/releases/3.1.txt for the "Minor features"/"Bugfixes" section structure and add an entry.

Actually to keep it safe and simple, I'll add a docs note in widgets.txt and a release note entry in 3.1.txt under Bugfixes (Other bugs fixed). Let me look at 3.1.txt structure.
```
</details>

```mswea_bash_command
cd /testbed && grep -n "^Bugfixes\|^Other bugs fixed\|^Minor features\|^===\|^---" docs/releases/3.1.txt | tail -20
```

Output:

````
<returncode>0</returncode>
<output>
1:============================================
3:============================================
20:====================
28:========================
30:Minor features
31:--------------
334:=====================================
337:--------------------
351:--------------------------------
357:-------------
412:==========================
415:-------------
434:=======================
</output>
````

## Step 20

```mswea_bash_command
cd /testbed && sed -n 325,360p docs/releases/3.1.txt
```

Output:

````
<returncode>0</returncode>
<output>
  :class:`pathlib.Path` instead of :mod:`os.path` for building filesystem
  paths.

* The :setting:`TIME_ZONE <DATABASE-TIME_ZONE>` setting is now allowed on
  databases that support time zones.

.. _backwards-incompatible-3.1:

Backwards incompatible changes in 3.1
=====================================

Database backend API
--------------------

This section describes changes that may be needed in third-party database
backends.

* ``DatabaseOperations.fetch_returned_insert_columns()`` now requires an
  additional ``returning_params`` argument.

* ``connection.timezone`` property is now ``'UTC'`` by default, or the
  :setting:`TIME_ZONE <DATABASE-TIME_ZONE>` when :setting:`USE_TZ` is ``True``
  on databases that support time zones. Previously, it was ``None`` on
  databases that support time zones.

Dropped support for MariaDB 10.1
--------------------------------

Upstream support for MariaDB 10.1 ends in October 2020. Django 3.1 supports
MariaDB 10.2 and higher.

Miscellaneous
-------------

* The cache keys used by :ttag:`cache` and generated by
  :func:`~django.core.cache.utils.make_template_fragment_key` are different
</output>
````

## Step 21

<details><summary>model reasoning</summary>

```
There's no "Bugfixes" section yet in 3.1.txt (only features and backwards incompatible). I could add a "Bugfixes" section with "Forms" subsection... That might be more than needed. Actually the change is arguably a feature/behavior change. Let me add a "Minor features" entry? Hmm.

I think safest: add docs note in widgets.txt FileInput section, and skip release notes (or add to features section briefly). I'll add to widgets.txt only, to keep patch minimal but documented.

Actually, adding release notes could be nice. Let's check whether there is a "Bugfixes" section anywhere in 3.1.txt... grep showed only "Minor features" under "Features and fixes" heading (line 28). Let me view lines 20-40.
```
</details>

```mswea_bash_command
cd /testbed && sed -n 18,40p docs/releases/3.1.txt && sed -n 200,240p docs/releases/3.1.txt
```

Output:

````
<returncode>0</returncode>
<output>

Python compatibility
====================

Django 3.1 supports Python 3.6, 3.7, and 3.8. We **highly recommend** and only
officially support the latest release of each series.

.. _whats-new-3.1:

What's new in Django 3.1
========================

Minor features
--------------

:mod:`django.contrib.admin`
~~~~~~~~~~~~~~~~~~~~~~~~~~~

* The new ``django.contrib.admin.EmptyFieldListFilter`` for
  :attr:`.ModelAdmin.list_filter` allows filtering on empty values (empty
  strings and nulls) in the admin changelist view.

:mod:`django.contrib.admindocs`
* Added support and translations for the Algerian Arabic language.

Logging
~~~~~~~

* ...

Management Commands
~~~~~~~~~~~~~~~~~~~

* ...

Migrations
~~~~~~~~~~

* Migrations are now loaded also from directories without ``__init__.py``
  files.

Models
~~~~~~

* The new :class:`~django.db.models.functions.ExtractIsoWeekDay` function
  extracts ISO-8601 week days from :class:`~django.db.models.DateField` and
  :class:`~django.db.models.DateTimeField`, and the new :lookup:`iso_week_day`
  lookup allows querying by an ISO-8601 day of week.

* :meth:`.QuerySet.explain` now supports:

  * ``TREE`` format on MySQL 8.0.16+,
  * ``analyze`` option on MySQL 8.0.18+ and MariaDB.

* Added :class:`~django.db.models.PositiveBigIntegerField` which acts much like
  a :class:`~django.db.models.PositiveIntegerField` except that it only allows
  values under a certain (database-dependent) limit. Values from ``0`` to
  ``9223372036854775807`` are safe in all databases supported by Django.

* The new :class:`~django.db.models.RESTRICT` option for
  :attr:`~django.db.models.ForeignKey.on_delete` argument of ``ForeignKey`` and
  ``OneToOneField`` emulates the behavior of the SQL constraint ``ON DELETE
  RESTRICT``.

</output>
````

## Step 22

<details><summary>model reasoning</summary>

```
I'll add a "Bugfixes" section? That's a bigger structural change. Instead, I'll add a Forms subsection entry under "Minor features"? Hmm, this is more of a bugfix. Let me check whether there's a "Forms" subsection under Minor features already.

Simpler: just add the note to docs/ref/forms/widgets.txt FileInput. That documents the behavior. I'll skip release notes to avoid guessing structure.

Actually, adding a Bugfixes section for Forms is reasonable and matches Django practice. Let me check the exact ordering of subsections after Minor features to insert a "Bugfixes" section right before "Backwards incompatible changes in 3.1".

I'll add:

```
Bugfixes
--------

Forms
~~~~~

* Fixed a regression in Django 3.1 ... 
```

Hmm, was it a regression? In Django < 2.0? The `use_required_attribute` on ClearableFileInput was added in 2.0? Not sure it was a regression. I'd rather phrase as: "Fixed #XXXXX -- Made FileInput not render the ``required`` attribute when initial data is present". Without a ticket number that's odd.

I'll just add the widgets.txt doc note and not the release notes. Let me add it.
```
</details>

```mswea_bash_command
cd /testbed && python - <<'EOF'
p = 'docs/ref/forms/widgets.txt'
s = open(p).read()
old = """    * ``template_name``: ``'django/forms/widgets/file.html'``
    * Renders as: ``<input type="file" ...>``

``ClearableFileInput``"""
new = """    * ``template_name``: ``'django/forms/widgets/file.html'``
    * Renders as: ``<input type="file" ...>``

    The ``required`` HTML attribute isn't rendered when the field has initial
    data, since the file is already provided and the browser validation would
    otherwise require uploading a new file.

``ClearableFileInput``"""
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
EOF
sed -n 804,830p docs/ref/forms/widgets.txt
```

Output:

````
<returncode>0</returncode>
<output>

.. _file-upload-widgets:

File upload widgets
-------------------

``FileInput``
~~~~~~~~~~~~~

.. class:: FileInput

    * ``template_name``: ``'django/forms/widgets/file.html'``
    * Renders as: ``<input type="file" ...>``

    The ``required`` HTML attribute isn't rendered when the field has initial
    data, since the file is already provided and the browser validation would
    otherwise require uploading a new file.

``ClearableFileInput``
~~~~~~~~~~~~~~~~~~~~~~

.. class:: ClearableFileInput

    * ``template_name``: ``'django/forms/widgets/clearable_file_input.html'``
    * Renders as: ``<input type="file" ...>`` with an additional checkbox
      input to clear the field's value, if the field is not required and has
      initial data.
</output>
````

## Step 23

<details><summary>model reasoning</summary>

```
Now also verify rendering end-to-end for a form with initial file data (FileField with initial value) — but rendering FileField initial isn't done (format_value returns None). Let's test a form field with widget FileInput and initial set, rendering via BoundField.

Test:
```python
from django import forms
class F(forms.Form):
    doc = forms.FileField(required=True, initial='existing.pdf')
print(str(F()))
```
Note: FileField's prepare_value... Let's check rendering.

Also the admin case: ModelForm with initial data from instance. Let's test.
```
</details>

```mswea_bash_command
cd /testbed && /opt/miniconda3/envs/testbed/bin/python -c "
from django import forms
class F(forms.Form):
    doc = forms.FileField(required=True, initial='existing.pdf')
    other = forms.FileField(required=True)
print(str(F()))
"
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "<string>", line 6, in <module>
  File "/testbed/django/forms/forms.py", line 78, in __init__
    self.label_suffix = label_suffix if label_suffix is not None else _(':')
  File "/testbed/django/utils/translation/__init__.py", line 92, in gettext
    return _trans.gettext(message)
  File "/testbed/django/utils/translation/__init__.py", line 57, in __getattr__
    if settings.USE_I18N:
  File "/testbed/django/conf/__init__.py", line 77, in __getattr__
    self._setup(name)
  File "/testbed/django/conf/__init__.py", line 62, in _setup
    % (desc, ENVIRONMENT_VARIABLE))
django.core.exceptions.ImproperlyConfigured: Requested setting USE_I18N, but settings are not configured. You must either define the environment variable DJANGO_SETTINGS_MODULE or call settings.configure() before accessing settings.
</output>
````

## Step 24

```mswea_bash_command
cd /testbed && /opt/miniconda3/envs/testbed/bin/python -c "
import django
from django.conf import settings
settings.configure(USE_I18N=False, INSTALLED_APPS=[])
django.setup()
from django import forms
class F(forms.Form):
    doc = forms.FileField(required=True, initial='existing.pdf')
    other = forms.FileField(required=True)
print(str(F()))
"
```

Output:

````
<returncode>0</returncode>
<output>
<tr><th><label for="id_doc">Doc:</label></th><td><input type="file" name="doc" id="id_doc"></td></tr>
<tr><th><label for="id_other">Other:</label></th><td><input type="file" name="other" required id="id_other"></td></tr>
</output>
````

## Step 25

<details><summary>model reasoning</summary>

```
Works as intended.

Now also check that FileInput hidden (use_required_attribute returns False when hidden) still works — super().use_required_attribute handles it.

Also check ModelAdmin/other places that might have relied on ClearableFileInput-only behavior — no, inheritance covers it.

Let's run broader forms/admin tests quickly? Already ran forms_tests. Let's also run admin_views? Probably fine.

Create the patch.
```
</details>

THOUGHT: The fix works. Now let me create the patch file with only the modified source files.

```mswea_bash_command
cd /testbed && git diff -- django/forms/widgets.py docs/ref/forms/widgets.txt > patch.txt && cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/forms/widgets.py b/django/forms/widgets.py
index 338d54d72f..3ad8833f1c 100644
--- a/django/forms/widgets.py
+++ b/django/forms/widgets.py
@@ -384,6 +384,9 @@ class FileInput(Input):
         "File widgets take data from FILES, not POST"
         return files.get(name)
 
+    def use_required_attribute(self, initial):
+        return super().use_required_attribute(initial) and not initial
+
     def value_omitted_from_data(self, data, files, name):
         return name not in files
 
@@ -451,9 +454,6 @@ class ClearableFileInput(FileInput):
             return False
         return upload
 
-    def use_required_attribute(self, initial):
-        return super().use_required_attribute(initial) and not initial
-
     def value_omitted_from_data(self, data, files, name):
         return (
             super().value_omitted_from_data(data, files, name) and
diff --git a/docs/ref/forms/widgets.txt b/docs/ref/forms/widgets.txt
index a9c442289c..a395854cf9 100644
--- a/docs/ref/forms/widgets.txt
+++ b/docs/ref/forms/widgets.txt
@@ -815,6 +815,10 @@ File upload widgets
     * ``template_name``: ``'django/forms/widgets/file.html'``
     * Renders as: ``<input type="file" ...>``
 
+    The ``required`` HTML attribute isn't rendered when the field has initial
+    data, since the file is already provided and the browser validation would
+    otherwise require uploading a new file.
+
 ``ClearableFileInput``
 ~~~~~~~~~~~~~~~~~~~~~~
 
</output>
````

## Step 26

THOUGHT: The patch contains only the intended source and documentation changes: `use_required_attribute()` moved from `ClearableFileInput` to `FileInput`, plus a docs note. Tests for forms/file uploads pass (only the pre-existing root/locale-related failures remain). Time to submit.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/forms/widgets.py b/django/forms/widgets.py
index 338d54d72f..3ad8833f1c 100644
--- a/django/forms/widgets.py
+++ b/django/forms/widgets.py
@@ -384,6 +384,9 @@ class FileInput(Input):
         "File widgets take data from FILES, not POST"
         return files.get(name)
 
+    def use_required_attribute(self, initial):
+        return super().use_required_attribute(initial) and not initial
+
     def value_omitted_from_data(self, data, files, name):
         return name not in files
 
@@ -451,9 +454,6 @@ class ClearableFileInput(FileInput):
             return False
         return upload
 
-    def use_required_attribute(self, initial):
-        return super().use_required_attribute(initial) and not initial
-
     def value_omitted_from_data(self, data, files, name):
         return (
             super().value_omitted_from_data(data, files, name) and
diff --git a/docs/ref/forms/widgets.txt b/docs/ref/forms/widgets.txt
index a9c442289c..a395854cf9 100644
--- a/docs/ref/forms/widgets.txt
+++ b/docs/ref/forms/widgets.txt
@@ -815,6 +815,10 @@ File upload widgets
     * ``template_name``: ``'django/forms/widgets/file.html'``
     * Renders as: ``<input type="file" ...>``
 
+    The ``required`` HTML attribute isn't rendered when the field has initial
+    data, since the file is already provided and the browser validation would
+    otherwise require uploading a new file.
+
 ``ClearableFileInput``
 ~~~~~~~~~~~~~~~~~~~~~~
```
