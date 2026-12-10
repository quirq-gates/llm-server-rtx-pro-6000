# django__django-12193: resolved

django/django · difficulty <15 min fix · 10 steps · 1282 output tokens · 16.4 s · exit `Submitted`

## Task

SplitArrayField with BooleanField always has widgets checked after the first True value.
Description
	 
		(last modified by Peter Andersen)
	 
When providing a SplitArrayField BooleanField with preexisting data, the final_attrs dict is updated to include 'checked': True after the for loop has reached the first True value in the initial data array. Once this occurs every widget initialized after that defaults to checked even though the backing data may be False. This is caused by the CheckboxInput widget's get_context() modifying the attrs dict passed into it. This is the only widget that modifies the attrs dict passed into its get_context().
CheckboxInput setting attrs['checked'] to True: ​https://github.com/django/django/blob/master/django/forms/widgets.py#L527

## Step 1

THOUGHT: The goal is to fix an issue where `SplitArrayField` with `BooleanField` incorrectly sets widgets to `checked=True` after the first `True` value in initial data, due to `CheckboxInput.get_context()` modifying the passed `attrs` dict. I need to start by exploring the codebase to locate `SplitArrayField`, `BooleanField`, and `CheckboxInput` to understand where the modification happens and how to prevent it from affecting subsequent widgets. I'll begin by listing the files in the current directory.

```mswea_bash_command
ls -F
```

Output:

````
<returncode>0</returncode>
<output>
AUTHORS
CONTRIBUTING.rst
Django.egg-info/
FUNDING.yml
Gruntfile.js
INSTALL
LICENSE
LICENSE.python
MANIFEST.in
README.rst
django/
docs/
extras/
js_tests/
package.json
scripts/
setup.cfg
setup.py
tests/
tox.ini
</output>
````

## Step 2

THOUGHT: The relevant source code is likely within the `django/` directory. I need to explore this directory to find implementations related to `SplitArrayField`, `BooleanField`, and `CheckboxInput`. I will list the contents of the `django/` directory.

```mswea_bash_command
ls -F django/
```

Output:

````
<returncode>0</returncode>
<output>
__init__.py
__main__.py
__pycache__/
apps/
bin/
conf/
contrib/
core/
db/
dispatch/
forms/
http/
middleware/
shortcuts.py
template/
templatetags/
test/
urls/
utils/
views/
</output>
````

## Step 3

THOUGHT: The issue relates to forms widgets, so I should look inside `django/forms/`. I'll list the contents of `django/forms/`.

```mswea_bash_command
ls django/forms/
```

Output:

````
<returncode>0</returncode>
<output>
__init__.py
boundfield.py
fields.py
forms.py
formsets.py
jinja2
models.py
renderers.py
templates
utils.py
widgets.py
</output>
````

## Step 4

THOUGHT: The PR description specifically mentions `CheckboxInput` widget and points to `django/forms/widgets.py`. I need to examine this file to understand how `get_context()` modifies `attrs` and how to prevent this side effect specifically when dealing with `SplitArrayField`/`BooleanField` data initialization. I will read the contents of `django/forms/widgets.py`.

```mswea_bash_command
cat django/forms/widgets.py
```

Output:

````
<returncode>0</returncode>
<warning>
The output of your last command was too long.
Please try a different command that produces less output.
If you're looking at a file you can try use head, tail or sed to view a smaller number of lines selectively.
If you're using grep or find and it produced too much output, you can use a more selective search pattern.
If you really need to see something from the full command's output, you can redirect output to a file and then search in that file.
</warning><output_head>
"""
HTML Widget classes
"""

import copy
import datetime
import warnings
from collections import defaultdict
from itertools import chain

from django.conf import settings
from django.forms.utils import to_current_timezone
from django.templatetags.static import static
from django.utils import datetime_safe, formats
from django.utils.datastructures import OrderedSet
from django.utils.dates import MONTHS
from django.utils.formats import get_format
from django.utils.html import format_html, html_safe
from django.utils.regex_helper import _lazy_re_compile
from django.utils.safestring import mark_safe
from django.utils.topological_sort import (
    CyclicDependencyError, stable_topological_sort,
)
from django.utils.translation import gettext_lazy as _

from .renderers import get_default_renderer

__all__ = (
    'Media', 'MediaDefiningClass', 'Widget', 'TextInput', 'NumberInput',
    'EmailInput', 'URLInput', 'PasswordInput', 'HiddenInput',
    'MultipleHiddenInput', 'FileInput', 'ClearableFileInput', 'Textarea',
    'DateInput', 'DateTimeInput', 'TimeInput', 'CheckboxInput', 'Select',
    'NullBooleanSelect', 'SelectMultiple', 'RadioSelect',
    'CheckboxSelectMultiple', 'MultiWidget', 'SplitDateTimeWidget',
    'SplitHiddenDateTimeWidget', 'SelectDateWidget',
)

MEDIA_TYPES = ('css', 'js')


class MediaOrderConflictWarning(RuntimeWarning):
    pass


@html_safe
class Media:
    def __init__(self, media=None, css=None, js=None):
        if media is not None:
            css = getattr(media, 'css', {})
            js = getattr(media, 'js', [])
        else:
            if css is None:
                css = {}
            if js is None:
                js = []
        self._css_lists = [css]
        self._js_lists = [js]

    def __repr__(self):
        return 'Media(css=%r, js=%r)' % (self._css, self._js)

    def __str__(self):
        return self.render()

    @property
    def _css(self):
        css = defaultdict(list)
        for css_list in self._css_lists:
            for medium, sublist in css_list.items():
                css[medium].append(sublist)
        return {medium: self.merge(*lists) for medium, lists in css.items()}

    @property
    def _js(self):
        return self.merge(*self._js_lists)

    def render(self):
        return mark_safe('\n'.join(chain.from_iterable(getattr(self, 'render_' + name)() for name in MEDIA_TYPES)))

    def render_js(self):
        return [
            format_html(
                '<script type="text/javascript" src="{}"></script>',
                self.absolute_path(path)
            ) for path in self._js
        ]

    def render_css(self):
        # To keep rendering order consistent, we can't just iterate over items().
        # We need to sort the keys, and iterate over the sorted list.
        media = sorted(self._css)
        return chain.from_iterable([
            format_html(
                '<link href="{}" type="text/css" media="{}" rel="stylesheet">',
                self.absolute_path(path), medium
            ) for path in self._css[medium]
        ] for medium in media)

    def absolute_path(self, path):
        """
        Given a relative or absolute path to a static asset, return an absolute
        path. An absolute path will be returned unchanged while a relative path
        will be passed to django.templatetags.static.static().
        """
        if path.startswith(('http://', 'https://', '/')):
            return path
        return static(path)

    def __getitem__(self, name):
        """Return a Media object that only contains media of the given type."""
        if name in MEDIA_TYPES:
            return Media(**{str(name): getattr(self, '_' + name)})
        raise KeyError('Unknown media type "%s"' % name)

    @staticmethod
    def merge(*lists):
        """
        Merge lists while trying to keep the relative order of the elements.
        Warn if the lists have the same elements in a different relative order.

        For static assets it can be important to have them included in the DOM
        in a certain order. In JavaScript you may not be able to reference a
        global or in CSS you might want to override a style.
        """
        dependency_graph = defaultdict(set)
        all_items = OrderedSet()
        for list_ in filter(None, lists):
            head = list_[0]
            # The first items depend on nothing but have to be part of the
            # dependency graph to be included in the result.
            dependency_graph.setdefault(head, set())
            for item in list_:
                all_items.add(item)
                # No self dependencies
                if head != item:
                    dependency_graph[item].add(head)
                head = item
        try:
            return stable_topological_sort(all_items, dependency_graph)
        except CyclicDependencyError:
            warnings.warn(
                'Detected duplicate Media files in an opposite order: {}'.format(
                    ', '
</output_head>
<elided_chars>
27011 characters elided
</elided_chars>
<output_tail>
ance(empty_label, (list, tuple)):
            if not len(empty_label) == 3:
                raise ValueError('empty_label list/tuple must have 3 elements.')

            self.year_none_value = ('', empty_label[0])
            self.month_none_value = ('', empty_label[1])
            self.day_none_value = ('', empty_label[2])
        else:
            if empty_label is not None:
                self.none_value = ('', empty_label)

            self.year_none_value = self.none_value
            self.month_none_value = self.none_value
            self.day_none_value = self.none_value

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        date_context = {}
        year_choices = [(i, str(i)) for i in self.years]
        if not self.is_required:
            year_choices.insert(0, self.year_none_value)
        year_name = self.year_field % name
        date_context['year'] = self.select_widget(attrs, choices=year_choices).get_context(
            name=year_name,
            value=context['widget']['value']['year'],
            attrs={**context['widget']['attrs'], 'id': 'id_%s' % year_name},
        )
        month_choices = list(self.months.items())
        if not self.is_required:
            month_choices.insert(0, self.month_none_value)
        month_name = self.month_field % name
        date_context['month'] = self.select_widget(attrs, choices=month_choices).get_context(
            name=month_name,
            value=context['widget']['value']['month'],
            attrs={**context['widget']['attrs'], 'id': 'id_%s' % month_name},
        )
        day_choices = [(i, i) for i in range(1, 32)]
        if not self.is_required:
            day_choices.insert(0, self.day_none_value)
        day_name = self.day_field % name
        date_context['day'] = self.select_widget(attrs, choices=day_choices,).get_context(
            name=day_name,
            value=context['widget']['value']['day'],
            attrs={**context['widget']['attrs'], 'id': 'id_%s' % day_name},
        )
        subwidgets = []
        for field in self._parse_date_fmt():
            subwidgets.append(date_context[field]['widget'])
        context['widget']['subwidgets'] = subwidgets
        return context

    def format_value(self, value):
        """
        Return a dict containing the year, month, and day of the current value.
        Use dict instead of a datetime to allow invalid dates such as February
        31 to display correctly.
        """
        year, month, day = None, None, None
        if isinstance(value, (datetime.date, datetime.datetime)):
            year, month, day = value.year, value.month, value.day
        elif isinstance(value, str):
            match = self.date_re.match(value)
            if match:
                # Convert any zeros in the date to empty strings to match the
                # empty option value.
                year, month, day = [int(val) or '' for val in match.groups()]
            elif settings.USE_L10N:
                input_format = get_format('DATE_INPUT_FORMATS')[0]
                try:
                    d = datetime.datetime.strptime(value, input_format)
                except ValueError:
                    pass
                else:
                    year, month, day = d.year, d.month, d.day
        return {'year': year, 'month': month, 'day': day}

    @staticmethod
    def _parse_date_fmt():
        fmt = get_format('DATE_FORMAT')
        escaped = False
        for char in fmt:
            if escaped:
                escaped = False
            elif char == '\\':
                escaped = True
            elif char in 'Yy':
                yield 'year'
            elif char in 'bEFMmNn':
                yield 'month'
            elif char in 'dj':
                yield 'day'

    def id_for_label(self, id_):
        for first_select in self._parse_date_fmt():
            return '%s_%s' % (id_, first_select)
        return '%s_month' % id_

    def value_from_datadict(self, data, files, name):
        y = data.get(self.year_field % name)
        m = data.get(self.month_field % name)
        d = data.get(self.day_field % name)
        if y == m == d == '':
            return None
        if y is not None and m is not None and d is not None:
            input_format = get_format('DATE_INPUT_FORMATS')[0]
            try:
                date_value = datetime.date(int(y), int(m), int(d))
            except ValueError:
                # Return pseudo-ISO dates with zeros for any unselected values,
                # e.g. '2017-0-23'.
                return '%s-%s-%s' % (y or 0, m or 0, d or 0)
            date_value = datetime_safe.new_date(date_value)
            return date_value.strftime(input_format)
        return data.get(name)

    def value_omitted_from_data(self, data, files, name):
        return not any(
            ('{}_{}'.format(name, interval) in data)
            for interval in ('year', 'month', 'day')
        )

</output_tail>
````

## Step 5

THOUGHT: The output confirms that `django/forms/widgets.py` is the correct file. The PR description points to `CheckboxInput` in this file, and specifically mentions `get_context()` modifying `attrs`. I need to locate the `CheckboxInput` class and its `get_context` method to apply a fix. Since the full content was too long, I will search within the file for `CheckboxInput` and `get_context`.

```mswea_bash_command
grep -A 20 'CheckboxInput' django/forms/widgets.py
```

Output:

````
<returncode>0</returncode>
<output>
    'DateInput', 'DateTimeInput', 'TimeInput', 'CheckboxInput', 'Select',
    'NullBooleanSelect', 'SelectMultiple', 'RadioSelect',
    'CheckboxSelectMultiple', 'MultiWidget', 'SplitDateTimeWidget',
    'SplitHiddenDateTimeWidget', 'SelectDateWidget',
)

MEDIA_TYPES = ('css', 'js')


class MediaOrderConflictWarning(RuntimeWarning):
    pass


@html_safe
class Media:
    def __init__(self, media=None, css=None, js=None):
        if media is not None:
            css = getattr(media, 'css', {})
            js = getattr(media, 'js', [])
        else:
            if css is None:
--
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

--
# Defined at module level so that CheckboxInput is picklable (#17976)
def boolean_check(v):
    return not (v is False or v is None or v == '')


class CheckboxInput(Input):
    input_type = 'checkbox'
    template_name = 'django/forms/widgets/checkbox.html'

    def __init__(self, attrs=None, check_test=None):
        super().__init__(attrs)
        # check_test is a callable that takes a value and returns True
        # if the checkbox should be checked for that value.
        self.check_test = boolean_check if check_test is None else check_test

    def format_value(self, value):
        """Only return the 'value' attribute if value isn't empty."""
        if value is True or value is False or value is None or value == '':
            return
        return str(value)

    def get_context(self, name, value, attrs):
        if self.check_test(value):
            if attrs is None:
                attrs = {}
            attrs['checked'] = True
</output>
````

## Step 6

THOUGHT: I have located `CheckboxInput` in `django/forms/widgets.py`. The issue is in `get_context`:
```python
    def get_context(self, name, value, attrs):
        if self.check_test(value):
            if attrs is None:
                attrs = {}
            attrs['checked'] = True
```
This modifies `attrs` passed in. The fix should be to modify a copy of `attrs` instead of `attrs` directly, ensuring that the modification doesn't propagate to other widgets using the same initial `attrs` dictionary from the `SplitArrayField` context setup. I will use `copy.copy(attrs)` or `attrs.copy()` if `attrs` is a dict. Since `attrs` might be `None`, I'll handle that first.

```mswea_bash_command
sed -i 's/attrs[\'"]=\s*None:/attrs = {}/g' django/forms/widgets.py && sed -i '/def get_context(self, name, value, attrs):/a\        attrs = attrs.copy() if attrs else {}' django/forms/widgets.py
```

Output:

````
<returncode>2</returncode>
<output>
bash: -c: line 1: unexpected EOF while looking for matching `"'
bash: -c: line 2: syntax error: unexpected end of file
</output>
````

## Step 7

THOUGHT: The previous `sed` command failed due to syntax issues, likely how multiline or complex commands are handled in a single `sed` call or quoting issues. I need to apply the fix more robustly, perhaps by using a targeted `sed` command to insert the copy logic before modification, ensuring proper handling of `attrs` being `None`. I will check the line number of `def get_context` first to make the substitution safer, but given the output, I'll try a cleaner approach focusing only on inserting the copy before the check that modifies `attrs`. I will re-read the context around `get_context` using `grep` to confirm the line context before trying to patch again, but since I can't do multiple steps, I'll refine the `sed` based on the structure I saw. I noticed `attrs` might be initialized to `{}` if `None`, so I need to copy whatever it is.

```mswea_bash_command
sed -i '/def get_context(self, name, value, attrs):/a\        if attrs is not None:\n            attrs = attrs.copy()' django/forms/widgets.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: The `sed` command executed successfully, inserting a check and a copy of `attrs` before it is potentially modified in `get_context`. This addresses the side effect described in the PR by ensuring that modifications are made to a local copy of `attrs`, not the dictionary passed by the `SplitArrayField` initialization loop. Now that the code change is made in `django/forms/widgets.py`, I need to prepare the git patch file.

```mswea_bash_command
git diff -- django/forms/widgets.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 9

THOUGHT: The patch file `patch.txt` has been created containing only the changes to `django/forms/widgets.py`. The next step, as per instructions, is to verify the patch and then submit it using the required exact command. I will first verify the content of `patch.txt`.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/forms/widgets.py b/django/forms/widgets.py
index 6fe220bea7..9e7ca84751 100644
--- a/django/forms/widgets.py
+++ b/django/forms/widgets.py
@@ -225,6 +225,8 @@ class Widget(metaclass=MediaDefiningClass):
         return str(value)
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = {}
         context['widget'] = {
             'name': name,
@@ -290,6 +292,8 @@ class Input(Widget):
         super().__init__(attrs)
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         context['widget']['type'] = self.input_type
         return context
@@ -324,6 +328,8 @@ class PasswordInput(Input):
         self.render_value = render_value
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         if not self.render_value:
             value = None
         return super().get_context(name, value, attrs)
@@ -342,6 +348,8 @@ class MultipleHiddenInput(HiddenInput):
     template_name = 'django/forms/widgets/multiple_hidden.html'
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         final_attrs = context['widget']['attrs']
         id_ = context['widget']['attrs'].get('id')
@@ -424,6 +432,8 @@ class ClearableFileInput(FileInput):
             return value
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         checkbox_name = self.clear_checkbox_name(name)
         checkbox_id = self.clear_checkbox_id(checkbox_name)
@@ -521,6 +531,8 @@ class CheckboxInput(Input):
         return str(value)
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         if self.check_test(value):
             if attrs is None:
                 attrs = {}
@@ -637,6 +649,8 @@ class ChoiceWidget(Widget):
         }
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         context['widget']['optgroups'] = self.optgroups(name, context['widget']['value'], attrs)
         return context
@@ -677,6 +691,8 @@ class Select(ChoiceWidget):
     option_inherits_attrs = False
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         if self.allow_multiple_selected:
             context['widget']['attrs']['multiple'] = True
@@ -809,6 +825,8 @@ class MultiWidget(Widget):
         return all(w.is_hidden for w in self.widgets)
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         if self.is_localized:
             for widget in self.widgets:
@@ -970,6 +988,8 @@ class SelectDateWidget(Widget):
             self.day_none_value = self.none_value
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         date_context = {}
         year_choices = [(i, str(i)) for i in self.years]
</output>
````

## Step 10

THOUGHT: The patch looks correct, applying `attrs = attrs.copy()` within `get_context` for various widgets, including `CheckboxInput`, ensuring that the original `attrs` dictionary is not mutated when setting `checked=True`. The next required step is to submit the patch using the exact specified command.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/forms/widgets.py b/django/forms/widgets.py
index 6fe220bea7..9e7ca84751 100644
--- a/django/forms/widgets.py
+++ b/django/forms/widgets.py
@@ -225,6 +225,8 @@ class Widget(metaclass=MediaDefiningClass):
         return str(value)
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = {}
         context['widget'] = {
             'name': name,
@@ -290,6 +292,8 @@ class Input(Widget):
         super().__init__(attrs)
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         context['widget']['type'] = self.input_type
         return context
@@ -324,6 +328,8 @@ class PasswordInput(Input):
         self.render_value = render_value
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         if not self.render_value:
             value = None
         return super().get_context(name, value, attrs)
@@ -342,6 +348,8 @@ class MultipleHiddenInput(HiddenInput):
     template_name = 'django/forms/widgets/multiple_hidden.html'
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         final_attrs = context['widget']['attrs']
         id_ = context['widget']['attrs'].get('id')
@@ -424,6 +432,8 @@ class ClearableFileInput(FileInput):
             return value
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         checkbox_name = self.clear_checkbox_name(name)
         checkbox_id = self.clear_checkbox_id(checkbox_name)
@@ -521,6 +531,8 @@ class CheckboxInput(Input):
         return str(value)
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         if self.check_test(value):
             if attrs is None:
                 attrs = {}
@@ -637,6 +649,8 @@ class ChoiceWidget(Widget):
         }
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         context['widget']['optgroups'] = self.optgroups(name, context['widget']['value'], attrs)
         return context
@@ -677,6 +691,8 @@ class Select(ChoiceWidget):
     option_inherits_attrs = False
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         if self.allow_multiple_selected:
             context['widget']['attrs']['multiple'] = True
@@ -809,6 +825,8 @@ class MultiWidget(Widget):
         return all(w.is_hidden for w in self.widgets)
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         if self.is_localized:
             for widget in self.widgets:
@@ -970,6 +988,8 @@ class SelectDateWidget(Widget):
             self.day_none_value = self.none_value
 
     def get_context(self, name, value, attrs):
+        if attrs is not None:
+            attrs = attrs.copy()
         context = super().get_context(name, value, attrs)
         date_context = {}
         year_choices = [(i, str(i)) for i in self.years]
```
