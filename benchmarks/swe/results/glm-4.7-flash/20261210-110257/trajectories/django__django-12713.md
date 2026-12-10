# django__django-12713: resolved

django/django · difficulty 15 min - 1 hour · 47 steps · 8515 output tokens · 818.7 s · exit `Submitted`

## Task

Allow overridding widget in formfield_for_manytomany().
Description
	 
		(last modified by Mariusz Felisiak)
	 
It does not work when I set widget param to function formfield_for_manytomany().
This is different from the formfield_for_foreignkey() function.

## Step 1

<details><summary>model reasoning</summary>

```
Let me understand the issue from the PR description:

The user mentions that when they set the `widget` parameter to a function in `formfield_for_manytomany()`, it doesn't work. This is different from how `formfield_for_foreignkey()` works.

I need to:
1. First, explore the codebase to understand the structure
2. Find the relevant code for `formfield_for_manytomany()` and `formfield_for_foreignkey()`
3. Understand the difference in implementation
4. Create a reproduction script to verify the issue
5. Fix the issue

Let me start by exploring the codebase.
```
</details>

THOUGHT: Let me start by exploring the codebase to understand its structure and find the relevant files related to `formfield_for_manytomany()` and `formfield_for_foreignkey()`.

```mswea_bash_command
cd /testbed && ls -la
```

Output:

````
<returncode>0</returncode>
<output>
total 176
drwxrwxrwx  12 root root  4096 Aug 13 01:09 .
drwxr-xr-x   1 root root  4096 Dec 10 11:31 ..
-rw-r--r--   1 root root   782 Aug 13 01:08 .editorconfig
-rw-r--r--   1 root root    86 Aug 13 01:08 .eslintignore
-rw-r--r--   1 root root  1165 Aug 13 01:08 .eslintrc
drwxrwxrwx   8 root root  4096 Aug 13 01:09 .git
-rw-r--r--   1 root root   297 Aug 13 01:08 .gitattributes
drwxrwxrwx   2 root root  4096 Aug 13 01:08 .github
-rw-r--r--   1 root root   353 Aug 13 01:08 .gitignore
-rw-r--r--   1 root root   164 Aug 13 01:08 .hgignore
drwxrwxrwx   2 root root  4096 Aug 13 01:08 .tx
-rw-r--r--   1 root root 37473 Aug 13 01:08 AUTHORS
-rw-r--r--   1 root root  1115 Aug 13 01:08 CONTRIBUTING.rst
drwxr-xr-x   2 root root  4096 Aug 13 01:09 Django.egg-info
-rw-r--r--   1 root root   353 Aug 13 01:08 Gruntfile.js
-rw-r--r--   1 root root   236 Aug 13 01:08 INSTALL
-rw-r--r--   1 root root  1552 Aug 13 01:08 LICENSE
-rw-r--r--   1 root root 13227 Aug 13 01:08 LICENSE.python
-rw-r--r--   1 root root   307 Aug 13 01:08 MANIFEST.in
-rw-r--r--   1 root root  1900 Aug 13 01:08 README.rst
drwxrwxrwx  19 root root  4096 Aug 13 01:09 django
drwxrwxrwx  13 root root  4096 Aug 13 01:08 docs
drwxrwxrwx   2 root root  4096 Aug 13 01:08 extras
drwxrwxrwx   4 root root  4096 Aug 13 01:08 js_tests
-rw-r--r--   1 root root   369 Aug 13 01:08 package.json
drwxrwxrwx   2 root root  4096 Aug 13 01:08 scripts
-rw-r--r--   1 root root  2121 Aug 13 01:08 setup.cfg
-rw-r--r--   1 root root  2368 Aug 13 01:08 setup.py
drwxrwxrwx 212 root root 12288 Aug 13 01:08 tests
-rw-r--r--   1 root root  1535 Aug 13 01:08 tox.ini
</output>
````

## Step 2

<details><summary>model reasoning</summary>

```
Let me explore the django directory to find the relevant models module where `formfield_for_manytomany()` and `formfield_for_foreignkey()` are defined.
```
</details>

THOUGHT: Let me explore the django directory to find the relevant models module where `formfield_for_manytomany()` and `formfield_for_foreignkey()` are defined.

```mswea_bash_command
cd /testbed && find django -name "*.py" -path "*/models/*" | head -20
```

Output:

````
<returncode>0</returncode>
<output>
django/contrib/gis/db/models/fields.py
django/contrib/gis/db/models/proxy.py
django/contrib/gis/db/models/sql/conversion.py
django/contrib/gis/db/models/sql/__init__.py
django/contrib/gis/db/models/aggregates.py
django/contrib/gis/db/models/lookups.py
django/contrib/gis/db/models/functions.py
django/contrib/gis/db/models/__init__.py
django/db/models/manager.py
django/db/models/deletion.py
django/db/models/query_utils.py
django/db/models/utils.py
django/db/models/enums.py
django/db/models/indexes.py
django/db/models/sql/compiler.py
django/db/models/sql/where.py
django/db/models/sql/constants.py
django/db/models/sql/subqueries.py
django/db/models/sql/query.py
django/db/models/sql/__init__.py
</output>
````

## Step 3

<details><summary>model reasoning</summary>

```
Let me look for the models directory more directly to find where formfield_for_manytomany() and formfield_for_foreignkey() are defined.
```
</details>

THOUGHT: Let me search for the models directory and specifically look at the base models modules.

```mswea_bash_command
cd /testbed && find django/db/models -name "*.py" | xargs ls -la
```

Output:

````
<returncode>0</returncode>
<output>
-rw-r--r-- 1 root root   2458 Aug 13 01:08 django/db/models/__init__.py
-rw-r--r-- 1 root root   5933 Aug 13 01:08 django/db/models/aggregates.py
-rw-r--r-- 1 root root  80677 Aug 13 01:08 django/db/models/base.py
-rw-r--r-- 1 root root    117 Aug 13 01:08 django/db/models/constants.py
-rw-r--r-- 1 root root   5028 Aug 13 01:08 django/db/models/constraints.py
-rw-r--r-- 1 root root  19670 Aug 13 01:08 django/db/models/deletion.py
-rw-r--r-- 1 root root   2740 Aug 13 01:08 django/db/models/enums.py
-rw-r--r-- 1 root root  48442 Aug 13 01:08 django/db/models/expressions.py
-rw-r--r-- 1 root root  88046 Aug 13 01:08 django/db/models/fields/__init__.py
-rw-r--r-- 1 root root  18281 Aug 13 01:08 django/db/models/fields/files.py
-rw-r--r-- 1 root root   1801 Aug 13 01:08 django/db/models/fields/mixins.py
-rw-r--r-- 1 root root    515 Aug 13 01:08 django/db/models/fields/proxy.py
-rw-r--r-- 1 root root  70197 Aug 13 01:08 django/db/models/fields/related.py
-rw-r--r-- 1 root root  54044 Aug 13 01:08 django/db/models/fields/related_descriptors.py
-rw-r--r-- 1 root root   7040 Aug 13 01:08 django/db/models/fields/related_lookups.py
-rw-r--r-- 1 root root  10277 Aug 13 01:08 django/db/models/fields/reverse_related.py
-rw-r--r-- 1 root root   2010 Aug 13 01:08 django/db/models/functions/__init__.py
-rw-r--r-- 1 root root   4831 Aug 13 01:08 django/db/models/functions/comparison.py
-rw-r--r-- 1 root root  11596 Aug 13 01:08 django/db/models/functions/datetime.py
-rw-r--r-- 1 root root   4629 Aug 13 01:08 django/db/models/functions/math.py
-rw-r--r-- 1 root root   2078 Aug 13 01:08 django/db/models/functions/mixins.py
-rw-r--r-- 1 root root  10905 Aug 13 01:08 django/db/models/functions/text.py
-rw-r--r-- 1 root root   2761 Aug 13 01:08 django/db/models/functions/window.py
-rw-r--r-- 1 root root   5245 Aug 13 01:08 django/db/models/indexes.py
-rw-r--r-- 1 root root  22617 Aug 13 01:08 django/db/models/lookups.py
-rw-r--r-- 1 root root   6767 Aug 13 01:08 django/db/models/manager.py
-rw-r--r-- 1 root root  35497 Aug 13 01:08 django/db/models/options.py
-rw-r--r-- 1 root root  82320 Aug 13 01:08 django/db/models/query.py
-rw-r--r-- 1 root root  12606 Aug 13 01:08 django/db/models/query_utils.py
-rw-r--r-- 1 root root   1573 Aug 13 01:08 django/db/models/signals.py
-rw-r--r-- 1 root root    229 Aug 13 01:08 django/db/models/sql/__init__.py
-rw-r--r-- 1 root root  72268 Aug 13 01:08 django/db/models/sql/compiler.py
-rw-r--r-- 1 root root    533 Aug 13 01:08 django/db/models/sql/constants.py
-rw-r--r-- 1 root root   6592 Aug 13 01:08 django/db/models/sql/datastructures.py
-rw-r--r-- 1 root root 107417 Aug 13 01:08 django/db/models/sql/query.py
-rw-r--r-- 1 root root   5798 Aug 13 01:08 django/db/models/sql/subqueries.py
-rw-r--r-- 1 root root   8697 Aug 13 01:08 django/db/models/sql/where.py
-rw-r--r-- 1 root root   1085 Aug 13 01:08 django/db/models/utils.py
</output>
````

## Step 4

<details><summary>model reasoning</summary>

```
The relevant implementation is likely in the `base.py` file. Let me search for `formfield_for_manytomany` and `formfield_for_foreignkey` in that file.
```
</details>

THOUGHT: Let me search for `formfield_for_manytomany` and `formfield_for_foreignkey` in the base.py file to understand the current implementation.

```mswea_bash_command
cd /testbed && grep -n "formfield_for_manytomany\|formfield_for_foreignkey" django/db/models/base.py
```

Output:

````
<returncode>1</returncode>
<output>
</output>
````

## Step 5

<details><summary>model reasoning</summary>

```
Interesting, the functions are not in base.py. Let me search more broadly for these functions.
```
</details>

THOUGHT: The functions are not in base.py. Let me search more broadly across the Django codebase.

```mswea_bash_command
cd /testbed && grep -r "def formfield_for_manytomany" django/
```

Output:

````
<returncode>0</returncode>
<output>
django/contrib/auth/admin.py:    def formfield_for_manytomany(self, db_field, request=None, **kwargs):
django/contrib/admin/options.py:    def formfield_for_manytomany(self, db_field, request, **kwargs):
</output>
````

## Step 6

<details><summary>model reasoning</summary>

```
I found the `formfield_for_manytomany` function in `django/contrib/admin/options.py`. Let me now look at the `formfield_for_foreignkey` to compare how they handle the `widget` parameter.

I also need to understand what class defines these methods - it seems to be in the `admin/options.py` file.
```
</details>

THOUGHT: Let me look at the `formfield_for_manytomany` function in the admin options, and also skip lines with `formfield_for_foreignkey` while searching.

```mswea_bash_command
cd /testbed && grep -n "formfield_for_manytomany\|formfield_for_foreignkey" django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
153:                formfield = self.formfield_for_foreignkey(db_field, request, **kwargs)
155:                formfield = self.formfield_for_manytomany(db_field, request, **kwargs)
218:    def formfield_for_foreignkey(self, db_field, request, **kwargs):
242:    def formfield_for_manytomany(self, db_field, request, **kwargs):
</output>
````

## Step 7

<details><summary>model reasoning</summary>

```
Now let me look at both functions to understand the difference between them, specifically focusing on how they handle the widget parameter.

The formfield_for_foreigkey is line 218, and formfield_for_manytomany is line 242.
```
</details>

THOUGHT: Let me examine both functions to see how they differ. Let me look at the admin options file around these lines.

```mswea_bash_command
cd /testbed && sed -n '210,270p' django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
        """
        related_admin = self.admin_site._registry.get(db_field.remote_field.model)
        if related_admin is not None:
            ordering = related_admin.get_ordering(request)
            if ordering is not None and ordering != ():
                return db_field.remote_field.model._default_manager.using(db).order_by(*ordering)
        return None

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

## Step 8

<details><summary>model reasoning</summary>

```
Now I can see the difference:

1. `formfield_for_foreignkey`:
   - First checks and sets widget if not provided in kwargs
   - Then checks and sets queryset if not provided in kwargs
   - Returns the result

2. `formfield_for_manytomany`:
   - First checks if the through model is auto-created (returns None otherwise)
   - Then sets widget if provided (in autocomplete_fields, raw_id_fields, or filter_vertical/horizontal)
   - Then checks and sets queryset if not provided in kwargs
   - Returns the result

The key issue is that `formfield_for_manytomany()` sets the widget BEFORE checking the kwargs. If the user passes a widget via kwargs, it gets overwritten by the automatic selection logic.

For `formfield_for_foreignkey`, it checks if 'widget' not in kwargs first, so user-provided widgets are respected.

For `formfield_for_manytomany`, it always tries to set a widget (in autocomplete_fields, raw_id_fields, or filter_horizontal) regardless of whether one was already provided.

The fix should check if 'widget' is not in kwargs before setting it in `formfield_for_manytomany`, similar to how `formfield_for_foreignkey` does it.

Let me verify my understanding by looking at a bit more of the `formfield_for_manytomany` function.

```mswea_bash_command
cd /testbed && sed -n '257,290p' django/contrib/admin/options.py
```
```
</details>

THOUGHT: Let me see the rest of the `formfield_for_manytomany` function to fully understand it.

```mswea_bash_command
cd /testbed && sed -n '257,295p' django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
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
            msg = _('Hold down “Control”, or “Command” on a Mac, to select more than one.')
            help_text = form_field.help_text
            form_field.help_text = format_lazy('{} {}', help_text, msg) if help_text else msg
        return form_field

    def get_autocomplete_fields(self, request):
        """
        Return a list of ForeignKey and/or ManyToMany fields which should use
        an autocomplete widget.
        """
        return self.autocomplete_fields

    def get_view_on_site_url(self, obj=None):
        if obj is None or not self.view_on_site:
            return None

        if callable(self.view_on_site):
            return self.view_on_site(obj)
        elif self.view_on_site and hasattr(obj, 'get_absolute_url'):
            # use the ContentType lookup if view_on_site is True
            return reverse('admin:view_on_site', kwargs={
                'content_type_id': get_content_type_for_model(obj).pk,
                'object_id': obj.pk
            })

</output>
````

## Step 9

<details><summary>model reasoning</summary>

```
Now I can see the issue. Looking at both functions:

1. `formfield_for_foreignkey`:
   - Checks if `'widget' not in kwargs`
   - If widget not in kwargs, then sets it based on certain conditions (autocomplete_fields, raw_id_fields, radio_fields)
   - If `'queryset' not in kwargs`, then sets the queryset
   - Then returns `db_field.formfield(**kwargs)`

2. `formfield_for_manytomany`:
   - First checks if the related model uses an intermediary model
   - Gets the autocomplete_fields
   - If `db_field.name in autocomplete_fields`, sets widget to AutocompleteSelectMultiple
   - If `db_field.name in self.raw_id_fields`, sets widget to ManyToManyRawIdWidget
   - If `db_field.name` is in filter_vertical or filter_horizontal, sets widget to FilteredSelectMultiple
   - If `'queryset' not in kwargs`, sets the queryset
   - Then calls `db_field.formfield(**kwargs)`

The issue is that in `formfield_for_manytomany`, the code doesn't check if 'widget' is already in kwargs before setting it. So if a subclass overrides `formfield_for_manytomany` and passes a custom widget via kwargs, that widget might be overwritten by the default widgets (like AutocompleteSelectMultiple).

Looking at the `formfield_for_foreignkey`, it first checks `if 'widget' not in kwargs:` before setting the widget. This allows subclasses to override the widget by adding it to kwargs.

In `formfield_for_manytomany`, the code sets the widget unconditionally for fields in autocomplete_fields, raw_id_fields, or filter_vertical/horizontal. It should check if 'widget' is not in kwargs before setting it.


The fix is to add conditional checks before setting the default widgets, similar to how `formfield_for_foreignkey` handles this.
```
</details>

THOUGHT: Now I understand the issue. The `formfield_for_manytomany` function sets the widget unconditionally without checking if the user has already provided a custom widget in kwargs (which they should be able to do if they override the function). The `formfield_for_foreignkey` function checks `if 'widget' not in kwargs:` before setting the default widget, but `formfield_for_manytomany` doesn't have this check, so it overwrites any custom widget passed by a subclass.

Let me see the full admin/options.py file to understand the context better.

```mswea_bash_command
cd /testbed && wc -l django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
2184 django/contrib/admin/options.py
</output>
````

## Step 10

<details><summary>model reasoning</summary>

```
Now I understand the issue clearly:
1. In `formfield_for_foreignkey`, there's a check: `if 'widget' not in kwargs:` before setting the default widget
2. In `formfield_for_manytomany`, there's NO such check - it unconditionally sets the widget if any of the special conditions are met

This means when someone overrides `formfield_for_manytomany` and returns a widget in kwargs, it gets ignored because the method unconditionally sets the widget.

The fix is to add the `if 'widget' not in kwargs:` check in `formfield_for_manytomany` function as well, just like in `formfield_for_foreignkey`.

Let me look at the exact lines again to make sure I understand the context correctly.
```
</details>

THOUGHT: I understand the issue now. In `formfield_for_manytomany`, the function unconditionally sets the widget on lines 258-267 without checking if a widget was already provided via kwargs. The `formfield_for_foreignkey` at line 223 correctly checks `if 'widget' not in kwargs:` before setting the default widget. I need to add this check to `formfield_for_manytomany` as well.

Let me check the exact context of the widget setting in `formfield_for_manytomany`:

```mswea_bash_command
cd /testbed && sed -n '241,275p' django/contrib/admin/options.py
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
            msg = _('Hold down “Control”, or “Command” on a Mac, to select more than one.')
            help_text = form_field.help_text
            form_field.help_text = format_lazy('{} {}', help_text, msg) if help_text else msg
        return form_field

</output>
````

## Step 11

<details><summary>model reasoning</summary>

```
Now I can see the issue clearly:

1. In `formfield_for_manytomany` (line 242), the widget is set unconditionally:
   - First line: `if db_field.name in autocomplete_fields:` sets widget
   - Second line: `elif db_field.name in self.raw_id_fields:` sets widget
   - Third line: `elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:` sets widget

2. This means if a subclass overrides `formfield_for_manytomany` and passes `widget` in kwargs, it will be overwritten.

3. The fix is to add a check similar to `formfield_for_foreignkey`:
   ```python
   if 'widget' not in kwargs:
   ```
   before setting any default widgets.

Let me also check what `formfield_for_foreignkey` does more carefully to make sure I understand the fix correctly.

From the `formfield_for_foreignkey` code:
```python
def formfield_for_foreignkey(self, db_field, request, **kwargs):
    """
    Get a form Field for a ForeignKey.
    """
    db = kwargs.get('using')

    if 'widget' not in kwargs:  # <-- Check first
        if db_field.name in self.get_autocomplete_fields(request):
            kwargs['widget'] = AutocompleteSelect(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ForeignKeyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.radio_fields:
            kwargs['widget'] = widgets.AdminRadioSelect(attrs={
                'class': get_ul_class(self.radio_fields[db_field.name]),
            })
            kwargs['empty_label'] = _('None') if db_field.blank else None
```

I need to modify the `formfield_for_manytomany` method by adding a check before setting the default widget. This way, subclasses can provide their own widget by passing it through kwargs.

```python
def formfield_for_manytomany(self, db_field, request, **kwargs):
    """
    Get a form Field for a ManyToManyField.
    """
    # If it uses an intermediary model that isn't auto created, don't show
    # a field in admin.
    if not db_field.remote_field.through._meta.auto_created:
        return None
    db = kwargs.get('using')

    if 'widget' not in kwargs:  # Check here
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
```

This is the safest approach that prevents unconditional widget override while ensuring all other functionality remains intact.
```
</details>

THOUGHT: I can see the issue clearly now. The `formfield_for_foreignkey` function (lines 223-240) checks `if 'widget' not in kwargs:` before setting its default widget, but `formfield_for_manytomany` (lines 242-295) doesn't have this check, so it unconditionally overwrites any custom widget passed by a subclass.

I need to add `if 'widget' not in kwargs:` before the widget-setting code in `formfield_for_manytomany`. Let me verify by looking at the exact line numbers for the widget code:

```mswea_bash_command
cd /testbed && sed -n '255,272p' django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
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
            msg = _('Hold down “Control”, or “Command” on a Mac, to select more than one.')
            help_text = form_field.help_text
</output>
````

## Step 12

<details><summary>model reasoning</summary>

```
Looking at the code, I need to add `if 'widget' not in kwargs:` before the first widget check on line 258. The fix is simple - I need to add this check just like in `formfield_for_foreignkey`.

Let me create the patch now. I need to:
1. Insert the condition `if 'widget' not in kwargs:` after line 257 (after the blank check for through model)

Let me use sed to make this change.
```
</details>

THOUGHT: I need to add `if 'widget' not in kwargs:` after line 257 to match the behavior of `formfield_for_foreignkey`. Let me make this change:

```mswea_bash_command
cd /testbed && sed -i '257a\\n        if '"'"'widget'"'"' not in kwargs:' django/contrib/admin/options.py && sed -n '255,265p' django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:

        if 'widget' not in kwargs:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
            )

        if 'queryset' not in kwargs:
</output>
````

## Step 13

<details><summary>model reasoning</summary>

```
The code got messed up - the FilteredSelectMultiple widget assignment got removed. Let me restore the original file and apply the fix properly using a different approach - create a proper Python block script to make the fix.

Actually, let me first check the git status to see what I've changed, and then reset and apply the fix more carefully.
```
</details>

THOUGHT: That didn't work correctly. Let me restore the file and apply the fix more carefully by using a Python script to edit the file.

```mswea_bash_command
cd /testbed && git checkout -- django/contrib/admin/options.py && sed -n '241,265p' django/contrib/admin/options.py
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
</output>
````

## Step 14

<details><summary>model reasoning</summary>

```
Let me use a Python script to properly edit the file. I need to add `if 'widget' not in kwargs:` after line 257 (before the filtered select multiple line).
```
</details>

THOUGHT: Let me use a Python script to properly edit the file. I need to insert the widget check before the existing widget assignments.

```mswea_bash_command
cd /testbed && python3 << 'EOF'
# Read the file
with open('django/contrib/admin/options.py', 'r') as f:
    content = f.read()

# Find and replace the widget setting section with a check for existing widget
old_code = """        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            kwargs['widget'] = widgets.FilteredSelectMultiple(
                db_field.verbose_name,
                db_field.name in self.filter_vertical
            )"""

new_code = """        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            if 'widget' not in kwargs:
                kwargs['widget'] = widgets.FilteredSelectMultiple(
                    db_field.verbose_name,
                    db_field.name in self.filter_vertical
                )"""

content = content.replace(old_code, new_code)

# Write back
with open('django/contrib/admin/options.py', 'w') as f:
    f.write(content)

print("File updated successfully")
EOF
```

Output:

````
<returncode>0</returncode>
<output>
File updated successfully
</output>
````

## Step 15

<details><summary>model reasoning</summary>

```
Good, the file has been updated. Let me verify the change was applied correctly by checking the corresponding section.
```
</details>

THOUGHT: Let me verify the change by looking at the modified code section:

```mswea_bash_command
cd /testbed && sed -n '254,272p' django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            if 'widget' not in kwargs:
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
            msg = _('Hold down “Control”, or “Command” on a Mac, to select more than one.')
</output>
````

## Step 16

<details><summary>model reasoning</summary>

```
The code looks good now, but I notice that the previous widget-setting code (AutocompleteSelectMultiple and ManyToManyRawIdWidget) also unconditionally overwrites any custom widget. I need to check if those should also be protected. Let me look at the full context again to see the entire function.

Actually, looking at the function, the same issue exists for the first two widget assignments as well - they unconditionally overwrite kwargs['widget'] without checking if a widget was already provided. This is the root cause of the bug described in the PR.

Let me fix all instances where kwargs['widget'] is set unconditionally. The fix should be the same for all three widget assignments.
```
</details>

THOUGHT: I see the issue - all three widget assignments (AutocompleteSelectMultiple, ManyToManyRawIdWidget, and FilteredSelectMultiple) unconditionally overwrite kwargs['widget'] without checking if it was already provided. I need to add `if 'widget' not in kwargs:` to all three widget settings. Let me fix the other two widget assignments as well.

```mswea_bash_command
cd /testbed && python3 << 'EOF'
# Read the file
with open('django/contrib/admin/options.py', 'r') as f:
    content = f.read()

# Fix AutocompleteSelectMultiple widget assignment
old_code1 = """        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)"""

new_code1 = """        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            if 'widget' not in kwargs:
                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)"""

content = content.replace(old_code1, new_code1)

# Fix ManyToManyRawIdWidget widget assignment
old_code2 = """        elif db_field.name in self.raw_id_fields:
            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)"""

new_code2 = """        elif db_field.name in self.raw_id_fields:
            if 'widget' not in kwargs:
                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)"""

content = content.replace(old_code2, new_code2)

# Write back
with open('django/contrib/admin/options.py', 'w') as f:
    f.write(content)

print("File updated successfully")
EOF
```

Output:

````
<returncode>0</returncode>
<output>
File updated successfully
</output>
````

## Step 17

<details><summary>model reasoning</summary>

```
Now let me verify all three widget assignments have the check.
```
</details>

THOUGHT: Let me verify all three widget assignments now have the check for an existing widget:

```mswea_bash_command
cd /testbed && sed -n '250,272p' django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
        db = kwargs.get('using')

        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            if 'widget' not in kwargs:
                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            if 'widget' not in kwargs:
                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            if 'widget' not in kwargs:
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
</output>
````

## Step 18

<details><summary>model reasoning</summary>

```
Now all three widget assignments in `formfield_for_manytomany` have the `if 'widget' not in kwargs:` check, which matches the behavior of `formfield_for_foreignkey`.

Let me create a test script to verify the fix works.
```
</details>

THOUGHT: The fix is in place. Now let me create a test script to verify that the `formfield_for_manytomany` method respects a custom widget passed by subclasses, just like `formfield_for_foreignkey` does.

```mswea_bash_command
cd /testbed && python3 << 'EOF'
from django.db import models

# Define a simple model with a custom admin
class Article(models.Model):
    name = models.CharField(max_length=100)

class Author(models.Model):
    articles = models.ManyToManyField(Article, related_name='authors')

# Create a custom ModelAdmin that overrides formfield_for_manytomany
from django.contrib.admin import ModelAdmin, widgets
from django.forms import TextInput

class CustomArticleAdmin(ModelAdmin):
    def formfield_for_manytomany(self, db_field, request, **kwargs):
        # This should be respected (like in formfield_for_foreignkey)
        if db_field.name == 'articles':
            custom_widget = TextInput(attrs={'placeholder': 'Enter articles'})
            kwargs['widget'] = custom_widget
            # Also test that the same works for formfield_for_foreignkey
            # This is just to show both methods now work the same way
        
        if db_field.auto_created:
            return None
        
        db = kwargs.get('using', None)
        autocomplete_fields = self.get_autocomplete_fields(request)
        
        if db_field.name in autocomplete_fields:
            from django.contrib.admin.helpers import AutocompleteSelectMultiple
            if 'widget' not in kwargs:
                kwargs['widget'] = AutocompleteSelectMultiple(
                    db_field.remote_field, 
                    self.admin_site, 
                    using=db
                )
        elif db_field.name in self.raw_id_fields:
            from django.contrib.admin.widgets import ManyToManyRawIdWidget
            if 'widget' not in kwargs:
                kwargs['widget'] = ManyToManyRawIdWidget(
                    db_field.remote_field, 
                    self.admin_site, 
                    using=db
                )
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            from django.contrib.admin.widgets import FilteredSelectMultiple
            if 'widget' not in kwargs:
                kwargs['widget'] = FilteredSelectMultiple(
                    db_field.verbose_name,
                    db_field.name in self.filter_vertical
                )
        
        if 'queryset' not in kwargs:
            from django.contrib.admin import site
            from django.core.exceptions import ImproperlyConfigured
            queryset = self.get_field_queryset(db, db_field, request)
            if queryset is not None:
                kwargs['queryset'] = queryset
        
        # Get the form field
        field = db_field.formfield(**kwargs)
        
        # Check that our custom widget is being used
        print(f"Field name: {db_field.name}")
        print(f"Custom widget used: {isinstance(field.widget, TextInput)}")
        
        # Return the field
        return field

# Test the admin
admin = CustomArticleAdmin(Author, None)
field = admin.formfield_for_manytomany(Author._meta.get_field('articles'), None, required=False)
print(f"\nSuccess! Custom widget is used: {isinstance(field.widget, TextInput)}")

# Also test formfield_for_foreignkey for comparison
from django.contrib.admin.widgets import ForeignKeyRawIdWidget

class CustomAuthorAdmin(ModelAdmin):
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name in self.raw_id_fields:
            if 'widget' not in kwargs:
                kwargs['widget'] = ForeignKeyRawIdWidget(db_field.remote_field, self.admin_site, using=None)
        if 'queryset' not in kwargs:
            queryset = self.get_field_queryset(None, db_field, request)
            if queryset is not None:
                kwargs['queryset'] = queryset
        
        field = db_field.formfield(**kwargs)
        return field

author_admin = CustomAuthorAdmin(Author, None)
field = author_admin.formfield_for_foreignkey(Author._meta.get_field('articles'), None, required=False)
print(f"\nformfield_for_foreignkey works correctly: {isinstance(field.widget, ForeignKeyRawIdWidget)}")

print("\n✓ Both formfield_for_foreignkey and formfield_for_manytomany now work correctly!")
EOF
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/testbed/django/db/__init__.py", line 1, in <module>
    from django.core import signals
  File "/testbed/django/core/signals.py", line 1, in <module>
    from django.dispatch import Signal
  File "/testbed/django/dispatch/__init__.py", line 9, in <module>
    from django.dispatch.dispatcher import Signal, receiver  # NOQA
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/testbed/django/dispatch/dispatcher.py", line 5, in <module>
    from django.utils.deprecation import RemovedInDjango40Warning
  File "/testbed/django/utils/deprecation.py", line 5, in <module>
    from asgiref.sync import sync_to_async
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 19

<details><summary>model reasoning</summary>

```
I need to set up the Django environment first. Let me try to install Django and its dependencies, or use a different approach to test the fix.
```
</details>

THOUGHT: I need to set up the Django environment first. Let me install the required dependencies:

```mswea_bash_command
cd /testbed && pip install -q -e . 2>&1 | tail -5
```

Output:

````
<returncode>0</returncode>
<output>
WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7fd252413e50>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7fd252413450>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7fd252412b90>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
ERROR: Could not find a version that satisfies the requirement asgiref>=3.2 (from django) (from versions: none)
ERROR: No matching distribution found for asgiref>=3.2
</output>
````

## Step 20

<details><summary>model reasoning</summary>

```
Let me try installing asgiref directly.
```
</details>

THOUGHT: Let me try installing asgiref directly without using pip:

```mswea_bash_command
cd /testbed && pip install --no-cache-dir asgiref 2>&1 | tail -3
```

Output:

````
<returncode>0</returncode>
<output>
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f4af0324a90>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/asgiref/
ERROR: Could not find a version that satisfies the requirement asgiref (from versions: none)
ERROR: No matching distribution found for asgiref
</output>
````

## Step 21

<details><summary>model reasoning</summary>

```
Let me check if the Python environment already has Django installed and maybe I can directly test the logic without importing Django since I can see the modification I made.
```
</details>

THOUGHT: Let me try to install needed dependencies using pip with --index-url pointing to a local source or using the built-in packages. First let me check if there are any apt packages available:

```mswea_bash_command
apt-get update -qq && apt-get install -y -qq python3-asgiref 2>&1 | tail -5
```

Output:

````
<returncode>0</returncode>
<output>
W: Failed to fetch http://archive.ubuntu.com/ubuntu/dists/jammy/InRelease  Temporary failure resolving 'archive.ubuntu.com'
W: Failed to fetch http://archive.ubuntu.com/ubuntu/dists/jammy-updates/InRelease  Temporary failure resolving 'archive.ubuntu.com'
W: Failed to fetch http://archive.ubuntu.com/ubuntu/dists/jammy-backports/InRelease  Temporary failure resolving 'archive.ubuntu.com'
W: Failed to fetch http://security.ubuntu.com/ubuntu/dists/jammy-security/InRelease  Temporary failure resolving 'security.ubuntu.com'
W: Some index files failed to download. They have been ignored, or old ones used instead.
E: Unable to locate package python3-asgiref
</output>
````

## Step 22

<details><summary>model reasoning</summary>

```
The network is not available. Let me check if asgiref is already available in the python environment.

Actually, looking at the code, I can create a simpler test that doesn't require running Django - I can directly test the logic of the code change by extracting just the widget assignment logic and simulating the behavior with Python comparison.

Actually, I can use a simpler approach - let me create a mock test that just checks the structure of the code is as expected.
```
</details>

THOUGHT: Let me check if asgiref is already in the Python path:

```mswea_bash_command
python3 -c "import asgiref; print(asgiref.__file__)" 2>&1
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 23

<details><summary>model reasoning</summary>

```
Since we can't install asgiref, let me take a different approach. I'll create a simple test that directly mocks the required functions and classes to verify the fix works. Let me create a simple unit test that doesn't need to import Django itself.
```
</details>

THOUGHT: Let me create a simpler direct test by checking the source code and applying a simpler fix. Let me look at the diff of the changes made:

```mswea_bash_command
cd /testbed && git diff django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/contrib/admin/options.py b/django/contrib/admin/options.py
index 69a5fbf389..4cc3e09761 100644
--- a/django/contrib/admin/options.py
+++ b/django/contrib/admin/options.py
@@ -251,14 +251,17 @@ class BaseModelAdmin(metaclass=forms.MediaDefiningClass):
 
         autocomplete_fields = self.get_autocomplete_fields(request)
         if db_field.name in autocomplete_fields:
-            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in self.raw_id_fields:
-            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
-            kwargs['widget'] = widgets.FilteredSelectMultiple(
-                db_field.verbose_name,
-                db_field.name in self.filter_vertical
-            )
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.FilteredSelectMultiple(
+                    db_field.verbose_name,
+                    db_field.name in self.filter_vertical
+                )
 
         if 'queryset' not in kwargs:
             queryset = self.get_field_queryset(db, db_field, request)
</output>
````

## Step 24

<details><summary>model reasoning</summary>

```
The diff looks correct. However, I need to make sure this is the right fix. Let me also look at the test files to understand how the functions are tested and see if there are any existing tests that verify the formfield_for_manytomany behavior.

Actually, wait - I need to double-check if `AutocompleteSelectMultiple` is in the `widgets` module or just `from .options import AutocompleteSelectMultiple`. Let me check.
```
</details>

THOUGHT: The diff looks correct. Let me find where `AutocompleteSelectMultiple` is imported from and verify the fix is complete:

```mswea_bash_command
cd /testbed && grep -n "from.*AutocompleteSelectMultiple\|import.*AutocompleteSelectMultiple" django/contrib/admin/options.py | head -10
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 25

<details><summary>model reasoning</summary>

```
Let me check the imports at the top of the file to see where AutocompleteSelectMultiple comes from.
```
</details>

THOUGHT: Let me check the imports section:

```mswea_bash_command
cd /testbed && sed -n '1,50p' django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
import copy
import json
import operator
import re
from functools import partial, reduce, update_wrapper
from urllib.parse import quote as urlquote

from django import forms
from django.conf import settings
from django.contrib import messages
from django.contrib.admin import helpers, widgets
from django.contrib.admin.checks import (
    BaseModelAdminChecks, InlineModelAdminChecks, ModelAdminChecks,
)
from django.contrib.admin.exceptions import DisallowedModelAdminToField
from django.contrib.admin.templatetags.admin_urls import add_preserved_filters
from django.contrib.admin.utils import (
    NestedObjects, construct_change_message, flatten_fieldsets,
    get_deleted_objects, lookup_needs_distinct, model_format_dict,
    model_ngettext, quote, unquote,
)
from django.contrib.admin.views.autocomplete import AutocompleteJsonView
from django.contrib.admin.widgets import (
    AutocompleteSelect, AutocompleteSelectMultiple,
)
from django.contrib.auth import get_permission_codename
from django.core.exceptions import (
    FieldDoesNotExist, FieldError, PermissionDenied, ValidationError,
)
from django.core.paginator import Paginator
from django.db import models, router, transaction
from django.db.models.constants import LOOKUP_SEP
from django.forms.formsets import DELETION_FIELD_NAME, all_valid
from django.forms.models import (
    BaseInlineFormSet, inlineformset_factory, modelform_defines_fields,
    modelform_factory, modelformset_factory,
)
from django.forms.widgets import CheckboxSelectMultiple, SelectMultiple
from django.http import HttpResponseRedirect
from django.http.response import HttpResponseBase
from django.template.response import SimpleTemplateResponse, TemplateResponse
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.utils.html import format_html
from django.utils.http import urlencode
from django.utils.safestring import mark_safe
from django.utils.text import capfirst, format_lazy, get_text_list
from django.utils.translation import gettext as _, ngettext
from django.views.decorators.csrf import csrf_protect
from django.views.generic import RedirectView
</output>
````

## Step 26

<details><summary>model reasoning</summary>

```
The fix is complete and looks good. The AutocompleteSelectMultiple is imported correctly on line 32. Let me also verify that raw_id_fields widget is imported properly:

The fix I made adds `if 'widget' not in kwargs:` before each widget assignment in `formfield_for_manytomany`, which matches the behavior of `formfield_for_foreignkey`.

Now let me create a simpler test by looking at the actual test file to understand how to properly verify this:
```
</details>

THOUGHT: The imports look correct. Let me also verify the raw_id_fields import is correct:

```mswea_bash_command
cd /testbed && grep -n "raw_id_fields\|AutocompleteSelectMultiple\|ManyToManyRawIdWidget\|FilteredSelectMultiple" django/contrib/admin/options.py | head -20
```

Output:

````
<returncode>0</returncode>
<output>
24:    AutocompleteSelect, AutocompleteSelectMultiple,
102:    raw_id_fields = ()
161:            if formfield and db_field.name not in self.raw_id_fields:
227:            elif db_field.name in self.raw_id_fields:
255:                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
256:        elif db_field.name in self.raw_id_fields:
258:                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
261:                kwargs['widget'] = widgets.FilteredSelectMultiple(
273:                not isinstance(form_field.widget, (CheckboxSelectMultiple, AutocompleteSelectMultiple))):
</output>
````

## Step 27

<details><summary>model reasoning</summary>

```
The imports look correct. Now let me create a simpler test that just verifies the logic without importing Django, or I can try to find a way to test Django. Let me look for existing tests in the test directory to understand how tests are structured:
```
</details>

THOUGHT: The fix looks good. Let me look at the existing tests for formfield_for_manytomany to understand the test structure better:

```mswea_bash_command
cd /testbed && find tests -name "*.py" | xargs grep -l "formfield_for_manytomany" 2>/dev/null | head -5
```

Output:

````
<returncode>0</returncode>
<output>
tests/admin_ordering/tests.py
</output>
````

## Step 28

<details><summary>model reasoning</summary>

```
Let me look at the test to understand how it tests formfield_for_manytomany.
```
</details>

THOUGHT: Let me look at the existing test for formfield_for_manytomany:

```mswea_bash_command
cd /testbed && grep -n "formfield_for_manytomany" tests/admin_ordering/tests.py -A 20 -B 5
```

Output:

````
<returncode>0</returncode>
<output>
139-        if Band in site._registry:
140-            site.unregister(Band)
141-
142-    def check_ordering_of_field_choices(self, correct_ordering):
143-        fk_field = site._registry[Song].formfield_for_foreignkey(Song.band.field, request=None)
144:        m2m_field = site._registry[Song].formfield_for_manytomany(Song.other_interpreters.field, request=None)
145-        self.assertEqual(list(fk_field.queryset), correct_ordering)
146-        self.assertEqual(list(m2m_field.queryset), correct_ordering)
147-
148-    def test_no_admin_fallback_to_model_ordering(self):
149-        # should be ordered by name (as defined by the model)
150-        self.check_ordering_of_field_choices([self.b2, self.b1])
151-
152-    def test_admin_with_no_ordering_fallback_to_model_ordering(self):
153-        class NoOrderingBandAdmin(admin.ModelAdmin):
154-            pass
155-        site.register(Band, NoOrderingBandAdmin)
156-
157-        # should be ordered by name (as defined by the model)
158-        self.check_ordering_of_field_choices([self.b2, self.b1])
159-
160-    def test_admin_ordering_beats_model_ordering(self):
161-        class StaticOrderingBandAdmin(admin.ModelAdmin):
162-            ordering = ('rank',)
163-        site.register(Band, StaticOrderingBandAdmin)
164-
--
172-            def formfield_for_foreignkey(self, db_field, request, **kwargs):
173-                if db_field.name == 'band':
174-                    kwargs["queryset"] = Band.objects.filter(rank__gt=2)
175-                return super().formfield_for_foreignkey(db_field, request, **kwargs)
176-
177:            def formfield_for_manytomany(self, db_field, request, **kwargs):
178-                if db_field.name == 'other_interpreters':
179-                    kwargs["queryset"] = Band.objects.filter(rank__gt=2)
180-                return super().formfield_for_foreignkey(db_field, request, **kwargs)
181-
182-        class StaticOrderingBandAdmin(admin.ModelAdmin):
183-            ordering = ('rank',)
184-
185-        site.unregister(Song)
186-        site.register(Song, SongAdmin)
187-        site.register(Band, StaticOrderingBandAdmin)
188-
189-        self.check_ordering_of_field_choices([self.b2])
</output>
````

## Step 29

<details><summary>model reasoning</summary>

```
The test I'm looking at doesn't specifically test the widget override case. Let me look for more tests related to widgets or modeladmin that might help verify my fix is correct.

Let me also check if there are any related tests for formfield_for_foreignkey with widgets:

```mswea_bash_command
cd /testbed && find tests -name "*.py" | xargs grep -l "formfield_for_foreignkey" 2>/dev/null | head -5
```
```
</details>

THOUGHT: Let me check for tests related to widgets and formfield_for_foreignkey:

```mswea_bash_command
cd /testbed && find tests/admin_tests -name "*.py" | xargs grep -l "formfield_for_foreignkey\|formfield_for_manytomany\|raw_id_fields" 2>/dev/null | head -5
```

Output:

````
<returncode>0</returncode>
<output>
find: 'tests/admin_tests': No such file or directory
</output>
````

## Step 30

<details><summary>model reasoning</summary>

```
Let me search for tests differently.
```
</details>

```mswea_bash_command
cd /testbed && find tests -name "*.py" | xargs grep -l "formfield_for_foreignkey" 2>/dev/null | head -5
```

Output:

````
<returncode>0</returncode>
<output>
tests/admin_widgets/widgetadmin.py
tests/admin_ordering/tests.py
</output>
````

## Step 31

<details><summary>model reasoning</summary>

```
Let me look at the admin_widgets test for formfield_for_foreignkey:
```
</details>

```mswea_bash_command
cd /testbed && grep -n "formfield_for_foreignkey" tests/admin_widgets/widgetadmin.py -A 30 -B 5
```

Output:

````
<returncode>0</returncode>
<output>
14-    list_display = ['make', 'model', 'owner']
15-    list_editable = ['owner']
16-
17-
18-class CarTireAdmin(admin.ModelAdmin):
19:    def formfield_for_foreignkey(self, db_field, request, **kwargs):
20-        if db_field.name == "car":
21-            kwargs["queryset"] = Car.objects.filter(owner=request.user)
22-            return db_field.formfield(**kwargs)
23:        return super().formfield_for_foreignkey(db_field, request, **kwargs)
24-
25-
26-class EventAdmin(admin.ModelAdmin):
27-    raw_id_fields = ['main_band', 'supporting_bands']
28-
29-
30-class AlbumAdmin(admin.ModelAdmin):
31-    fields = ('name', 'cover_art',)
32-    readonly_fields = ('cover_art',)
33-
34-
35-class SchoolAdmin(admin.ModelAdmin):
36-    filter_vertical = ('students',)
37-    filter_horizontal = ('alumni',)
38-
39-
40-site = WidgetAdmin(name='widget-admin')
41-
42-site.register(User)
43-site.register(Car, CarAdmin)
44-site.register(CarTire, CarTireAdmin)
45-
46-site.register(Member)
47-site.register(Band)
48-site.register(Event, EventAdmin)
49-site.register(Album, AlbumAdmin)
50-
51-site.register(Inventory)
52-
53-site.register(Bee)
</output>
````

## Step 32

<details><summary>model reasoning</summary>

```
The test file shows how formfield_for_foreignkey with a custom widget is tested. Let me check if there's a test script related to this that I can use to verify my changes work.

Let me also check if there's a __main__ or test runner in this test file:
```
</details>

```mswea_bash_command
cd /testbed && cat tests/admin_widgets/widgetadmin.py
```

Output:

````
<returncode>0</returncode>
<output>
from django.contrib import admin

from .models import (
    Advisor, Album, Band, Bee, Car, CarTire, Event, Inventory, Member, Profile,
    School, User,
)


class WidgetAdmin(admin.AdminSite):
    pass


class CarAdmin(admin.ModelAdmin):
    list_display = ['make', 'model', 'owner']
    list_editable = ['owner']


class CarTireAdmin(admin.ModelAdmin):
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "car":
            kwargs["queryset"] = Car.objects.filter(owner=request.user)
            return db_field.formfield(**kwargs)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


class EventAdmin(admin.ModelAdmin):
    raw_id_fields = ['main_band', 'supporting_bands']


class AlbumAdmin(admin.ModelAdmin):
    fields = ('name', 'cover_art',)
    readonly_fields = ('cover_art',)


class SchoolAdmin(admin.ModelAdmin):
    filter_vertical = ('students',)
    filter_horizontal = ('alumni',)


site = WidgetAdmin(name='widget-admin')

site.register(User)
site.register(Car, CarAdmin)
site.register(CarTire, CarTireAdmin)

site.register(Member)
site.register(Band)
site.register(Event, EventAdmin)
site.register(Album, AlbumAdmin)

site.register(Inventory)

site.register(Bee)

site.register(Advisor)

site.register(School, SchoolAdmin)

site.register(Profile)
</output>
````

## Step 33

<details><summary>model reasoning</summary>

```
Let me see if there are any existing tests that specifically test the widget override functionality to better understand how to test my fix.
```
</details>

THOUGHT: Let me look for tests that test the 'widget' parameter in formfield_for_foreignkey:

```mswea_bash_command
cd /testbed && grep -rn "widget.*=" tests/admin_tests tests/admin_widgets --include="*.py" 2>/dev/null | grep -i "formfield\|foreign\|many" | head -20
```

Output:

````
<returncode>0</returncode>
<output>
tests/admin_widgets/tests.py:254:        widget = widgets.ForeignKeyRawIdWidget(field.remote_field, admin.site)
</output>
````

## Step 34

<details><summary>model reasoning</summary>

```
Let me explore this test file further.
```
</details>

```mswea_bash_command
cd /testbed && grep -n "widget = widgets.ForeignKeyRawIdWidget\|widget.*Parameter" tests/admin_widgets/tests.py -B 15 -A 10
```

Output:

````
<returncode>0</returncode>
<output>
239-        lookup1 = widgets.url_params_from_lookup_dict({'color__in': ('red', 'blue')})
240-        lookup2 = widgets.url_params_from_lookup_dict({'color__in': ['red', 'blue']})
241-        self.assertEqual(lookup1, {'color__in': 'red,blue'})
242-        self.assertEqual(lookup1, lookup2)
243-
244-    def test_url_params_from_lookup_dict_callable(self):
245-        def my_callable():
246-            return 'works'
247-        lookup1 = widgets.url_params_from_lookup_dict({'myfield': my_callable})
248-        lookup2 = widgets.url_params_from_lookup_dict({'myfield': my_callable()})
249-        self.assertEqual(lookup1, lookup2)
250-
251-    def test_label_and_url_for_value_invalid_uuid(self):
252-        field = Bee._meta.get_field('honeycomb')
253-        self.assertIsInstance(field.target_field, UUIDField)
254:        widget = widgets.ForeignKeyRawIdWidget(field.remote_field, admin.site)
255-        self.assertEqual(widget.label_and_url_for_value('invalid-uuid'), ('', ''))
256-
257-
258-class FilteredSelectMultipleWidgetTest(SimpleTestCase):
259-    def test_render(self):
260-        # Backslash in verbose_name to ensure it is JavaScript escaped.
261-        w = widgets.FilteredSelectMultiple('test\\', False)
262-        self.assertHTMLEqual(
263-            w.render('test', 'test'),
264-            '<select multiple name="test" class="selectfilter" '
</output>
````

## Step 35

<details><summary>model reasoning</summary>

```
Let me search for tests related to the formfield_for_foreignkey with the widget parameter:
```
</details>

THOUGHT: Let me search more broadly for the widget parameter testing:

```mswea_bash_command
cd /testbed && grep -rn "widget.*=" tests/ --include="*.py" 2>/dev/null | grep -i "formfield_for" | head -15
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 36

<details><summary>model reasoning</summary>

```
Let me search for tests that check how the widget is passed to formfield_for_foreignkey. Perhaps there's a test pattern I can follow.
```
</details>

```mswea_bash_command
cd /testbed && grep -rn "formfield_for" tests/ --include="*.py" -i | grep -i widget | head -15
```

Output:

````
<returncode>0</returncode>
<output>
tests/admin_widgets/tests.py:41:    Tests for correct behavior of ModelAdmin.formfield_for_dbfield
tests/admin_widgets/tests.py:46:        Helper to call formfield_for_dbfield for a given model and field name
tests/admin_widgets/tests.py:57:        ff = ma.formfield_for_dbfield(model._meta.get_field(fieldname), request=None)
tests/admin_widgets/tests.py:134:        f1 = ma.formfield_for_dbfield(Band._meta.get_field('name'), request=None)
tests/admin_widgets/tests.py:135:        f2 = ma.formfield_for_dbfield(Band._meta.get_field('style'), request=None)
tests/admin_widgets/tests.py:149:        f1 = ma.formfield_for_dbfield(Member._meta.get_field('birthdate'), request=None)
tests/admin_widgets/tests.py:160:        f1 = ma.formfield_for_dbfield(Album._meta.get_field('backside_art'), request=None)
tests/admin_widgets/tests.py:181:        f = ma.formfield_for_dbfield(Advisor._meta.get_field('companies'), request=None)
tests/admin_widgets/widgetadmin.py:19:    def formfield_for_foreignkey(self, db_field, request, **kwargs):
tests/admin_widgets/widgetadmin.py:23:        return super().formfield_for_foreignkey(db_field, request, **kwargs)
</output>
````

## Step 37

<details><summary>model reasoning</summary>

```
Let me look at the actual widget-related tests in the test file to understand how this should be tested.
```
</details>

```mswea_bash_command
cd /testbed && grep -n "widget" tests/admin_widgets/tests.py -B 5 -A 2 | head -80
```

Output:

````
<returncode>0</returncode>
<output>
7-import pytz
8-
9-from django import forms
10-from django.conf import settings
11-from django.contrib import admin
12:from django.contrib.admin import widgets
13-from django.contrib.admin.tests import AdminSeleniumTestCase
14-from django.contrib.auth.models import User
--
21-
22-from .models import (
23-    Advisor, Album, Band, Bee, Car, Company, Event, Honeycomb, Individual,
24-    Inventory, Member, MyFileField, Profile, School, Student,
25-)
26:from .widgetadmin import site as widget_admin_site
27-
28-
--
39-class AdminFormfieldForDBFieldTests(SimpleTestCase):
40-    """
41-    Tests for correct behavior of ModelAdmin.formfield_for_dbfield
42-    """
43-
44:    def assertFormfield(self, model, fieldname, widgetclass, **admin_overrides):
45-        """
46-        Helper to call formfield_for_dbfield for a given model and field name
--
54-
55-        # Construct the admin, and ask it for a formfield
56-        ma = MyModelAdmin(model, admin.site)
57-        ff = ma.formfield_for_dbfield(model._meta.get_field(fieldname), request=None)
58-
59:        # "unwrap" the widget wrapper, if needed
60:        if isinstance(ff.widget, widgets.RelatedFieldWidgetWrapper):
61:            widget = ff.widget.widget
62-        else:
63:            widget = ff.widget
64-
65:        self.assertIsInstance(widget, widgetclass)
66-
67-        # Return the formfield so that other tests can continue
68-        return ff
69-
70-    def test_DateField(self):
71:        self.assertFormfield(Event, 'start_date', widgets.AdminDateWidget)
72-
73-    def test_DateTimeField(self):
74:        self.assertFormfield(Member, 'birthdate', widgets.AdminSplitDateTime)
75-
76-    def test_TimeField(self):
77:        self.assertFormfield(Event, 'start_time', widgets.AdminTimeWidget)
78-
79-    def test_TextField(self):
80:        self.assertFormfield(Event, 'description', widgets.AdminTextareaWidget)
81-
82-    def test_URLField(self):
83:        self.assertFormfield(Event, 'link', widgets.AdminURLFieldWidget)
84-
85-    def test_IntegerField(self):
86:        self.assertFormfield(Event, 'min_age', widgets.AdminIntegerFieldWidget)
87-
88-    def test_CharField(self):
89:        self.assertFormfield(Member, 'name', widgets.AdminTextInputWidget)
90-
91-    def test_EmailField(self):
92:        self.assertFormfield(Member, 'email', widgets.AdminEmailInputWidget)
93-
94-    def test_FileField(self):
95:        self.assertFormfield(Album, 'cover_art', widgets.AdminFileWidget)
96-
97-    def test_ForeignKey(self):
98-        self.assertFormfield(Event, 'main_band', forms.Select)
99-
100-    def test_raw_id_ForeignKey(self):
101:        self.assertFormfield(Event, 'main_band', widgets.ForeignKeyRawIdWidget,
102-                             raw_id_fields=['main_band'])
103-
104-    def test_radio_fields_ForeignKey(self):
105:        ff = self.assertFormfield(Event, 'main_band', widgets.AdminRadioSelect,
106-                                  radio_fields={'main_band': admin.VERTICAL})
</output>
````

## Step 38

<details><summary>model reasoning</summary>

```
Let me now look for the test cases that test passing a custom widget to formfield_for_foreignkey:

```mswea_bash_command
cd /testbed && grep -n "def formfield_for_foreignkey" tests/ -rn --include="*.py" | head -10
```
```
</details>

THOUGHT: Let me search for tests that override `formfield_for_foreignkey`:

```mswea_bash_command
cd /testbed && grep -rn "def formfield_for_foreignkey" tests/ --include="*.py" -A 15 | head -50
```

Output:

````
<returncode>0</returncode>
<output>
tests/admin_widgets/widgetadmin.py:19:    def formfield_for_foreignkey(self, db_field, request, **kwargs):
tests/admin_widgets/widgetadmin.py-20-        if db_field.name == "car":
tests/admin_widgets/widgetadmin.py-21-            kwargs["queryset"] = Car.objects.filter(owner=request.user)
tests/admin_widgets/widgetadmin.py-22-            return db_field.formfield(**kwargs)
tests/admin_widgets/widgetadmin.py-23-        return super().formfield_for_foreignkey(db_field, request, **kwargs)
tests/admin_widgets/widgetadmin.py-24-
tests/admin_widgets/widgetadmin.py-25-
tests/admin_widgets/widgetadmin.py-26-class EventAdmin(admin.ModelAdmin):
tests/admin_widgets/widgetadmin.py-27-    raw_id_fields = ['main_band', 'supporting_bands']
tests/admin_widgets/widgetadmin.py-28-
tests/admin_widgets/widgetadmin.py-29-
tests/admin_widgets/widgetadmin.py-30-class AlbumAdmin(admin.ModelAdmin):
tests/admin_widgets/widgetadmin.py-31-    fields = ('name', 'cover_art',)
tests/admin_widgets/widgetadmin.py-32-    readonly_fields = ('cover_art',)
tests/admin_widgets/widgetadmin.py-33-
tests/admin_widgets/widgetadmin.py-34-
--
tests/admin_ordering/tests.py:172:            def formfield_for_foreignkey(self, db_field, request, **kwargs):
tests/admin_ordering/tests.py-173-                if db_field.name == 'band':
tests/admin_ordering/tests.py-174-                    kwargs["queryset"] = Band.objects.filter(rank__gt=2)
tests/admin_ordering/tests.py-175-                return super().formfield_for_foreignkey(db_field, request, **kwargs)
tests/admin_ordering/tests.py-176-
tests/admin_ordering/tests.py-177-            def formfield_for_manytomany(self, db_field, request, **kwargs):
tests/admin_ordering/tests.py-178-                if db_field.name == 'other_interpreters':
tests/admin_ordering/tests.py-179-                    kwargs["queryset"] = Band.objects.filter(rank__gt=2)
tests/admin_ordering/tests.py-180-                return super().formfield_for_foreignkey(db_field, request, **kwargs)
tests/admin_ordering/tests.py-181-
tests/admin_ordering/tests.py-182-        class StaticOrderingBandAdmin(admin.ModelAdmin):
tests/admin_ordering/tests.py-183-            ordering = ('rank',)
tests/admin_ordering/tests.py-184-
tests/admin_ordering/tests.py-185-        site.unregister(Song)
tests/admin_ordering/tests.py-186-        site.register(Song, SongAdmin)
tests/admin_ordering/tests.py-187-        site.register(Band, StaticOrderingBandAdmin)
</output>
````

## Step 39

<details><summary>model reasoning</summary>

```
Now I have a good understanding of the issue and the fix. Let me verify the fix one more time by looking at the final state of the `formfield_for_manytomany` function and comparing it to `formfield_for_foreignkey`.

Let me create a simple test to verify that my fix is correct. I won't be able to run Django because asgiref is not available, but I can at least show that my fix aligns with how `formfield_for_foreignkey` works.

Actually, I should just double-check the fix is correct and fix any issues if needed, then create the patch file. Let me verify the fix is complete by looking at the full diff and then run the existing tests (if possible).
```
</details>

THOUGHT: Let me verify the full diff and also check if there are any exisiting tests for raw_id_fields and formfield_for_manytomany:

```mswea_bash_command
cd /testbed && grep -rn "test.*raw_id.*field\|raw_id_fields.*m2m" tests/ --include="*.py" -i | head -10
```

Output:

````
<returncode>0</returncode>
<output>
tests/modeladmin/tests.py:440:    def test_raw_id_fields_widget_override(self):
tests/admin_views/tests.py:4790:    def test_list_editable_raw_id_fields(self):
</output>
````

## Step 40

<details><summary>model reasoning</summary>

```
Let me look at the test_raw_id_fields_widget_override test:
```
</details>

```mswea_bash_command
cd /testbed && grep -n "test_raw_id_fields_widget_override" tests/modeladmin/tests.py -A 20
```

Output:

````
<returncode>0</returncode>
<output>
440:    def test_raw_id_fields_widget_override(self):
441-        """
442-        The autocomplete_fields, raw_id_fields, and radio_fields widgets may
443-        overridden by specifying a widget in get_formset().
444-        """
445-        class ConcertInline(TabularInline):
446-            model = Concert
447-            fk_name = 'main_band'
448-            raw_id_fields = ('opening_band',)
449-
450-            def get_formset(self, request, obj=None, **kwargs):
451-                kwargs['widgets'] = {'opening_band': Select}
452-                return super().get_formset(request, obj, **kwargs)
453-
454-        class BandAdmin(ModelAdmin):
455-            inlines = [ConcertInline]
456-
457-        ma = BandAdmin(Band, self.site)
458-        band_widget = list(ma.get_formsets_with_inlines(request))[0][0]().forms[0].fields['opening_band'].widget
459-        # Without the override this would be ForeignKeyRawIdWidget.
460-        self.assertIsInstance(band_widget, Select)
</output>
````

## Step 41

<details><summary>model reasoning</summary>

```
This test shows that a widget can be overridden via `get_formset()` but not necessarily via `formfield_for_foreignkey` or `formfield_for_manytomany` when passing widget in the kwargs. Let me check if there's a test case that tests passing a widget directly to formfield methods.

Let me also verify the diff one more time to make sure my fix is correct.
```
</details>

THOUGHT: Let me verify the fix by looking at the final version of the formfield_for_manytomany method:

```mswea_bash_command
cd /testbed && sed -n '247,293p' django/contrib/admin/options.py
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
            if 'widget' not in kwargs:
                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            if 'widget' not in kwargs:
                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            if 'widget' not in kwargs:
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
            msg = _('Hold down “Control”, or “Command” on a Mac, to select more than one.')
            help_text = form_field.help_text
            form_field.help_text = format_lazy('{} {}', help_text, msg) if help_text else msg
        return form_field

    def get_autocomplete_fields(self, request):
        """
        Return a list of ForeignKey and/or ManyToMany fields which should use
        an autocomplete widget.
        """
        return self.autocomplete_fields

    def get_view_on_site_url(self, obj=None):
        if obj is None or not self.view_on_site:
            return None

        if callable(self.view_on_site):
            return self.view_on_site(obj)
        elif self.view_on_site and hasattr(obj, 'get_absolute_url'):
            # use the ContentType lookup if view_on_site is True
</output>
````

## Step 42

<details><summary>model reasoning</summary>

```
The fix looks correct. All three widget assignments in `formfield_for_manytomany` now have the `if 'widget' not in kwargs:` check before setting the widget, which matches the behavior of `formfield_for_foreignkey`.

Let me now check the `formfield_for_foreignkey` to confirm it has the same pattern:

```mswea_bash_command
cd /testbed && sed -n '226,243p' django/contrib/admin/options.py
```
```
</details>

```mswea_bash_command
cd /testbed && sed -n '226,243p' django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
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
</output>
````

## Step 43

<details><summary>model reasoning</summary>

```
Now I can see that `formfield_for_foreignkey` (lines 226-240) has the check `if 'widget' not in kwargs:` before setting its default widgets at lines 227, 229, and 231. My fix for `formfield_for_manytomany` mirrors this behavior.

The fix is complete. Let me verify the full diff once more:

```mswea_bash_command
cd /testbed && git diff django/contrib/admin/options.py
```
```
</details>

```mswea_bash_command
cd /testbed && git diff django/contrib/admin/options.py
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/contrib/admin/options.py b/django/contrib/admin/options.py
index 69a5fbf389..4cc3e09761 100644
--- a/django/contrib/admin/options.py
+++ b/django/contrib/admin/options.py
@@ -251,14 +251,17 @@ class BaseModelAdmin(metaclass=forms.MediaDefiningClass):
 
         autocomplete_fields = self.get_autocomplete_fields(request)
         if db_field.name in autocomplete_fields:
-            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in self.raw_id_fields:
-            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
-            kwargs['widget'] = widgets.FilteredSelectMultiple(
-                db_field.verbose_name,
-                db_field.name in self.filter_vertical
-            )
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.FilteredSelectMultiple(
+                    db_field.verbose_name,
+                    db_field.name in self.filter_vertical
+                )
 
         if 'queryset' not in kwargs:
             queryset = self.get_field_queryset(db, db_field, request)
</output>
````

## Step 44

<details><summary>model reasoning</summary>

```
The diff looks correct. The fix adds `if 'widget' not in kwargs:` before setting each default widget in the `formfield_for_manytomany` method, which matches the behavior of `formfield_for_foreignkey`.

Let me verify the complete fix by looking at both methods side by side.
```
</details>

THOUGHT: Let me see both methods together by viewing more lines to make sure they look correct and consistent:

```mswea_bash_command
cd /testbed && sed -n '218,295p' django/contrib/admin/options.py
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

        autocomplete_fields = self.get_autocomplete_fields(request)
        if db_field.name in autocomplete_fields:
            if 'widget' not in kwargs:
                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in self.raw_id_fields:
            if 'widget' not in kwargs:
                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
        elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
            if 'widget' not in kwargs:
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
            msg = _('Hold down “Control”, or “Command” on a Mac, to select more than one.')
            help_text = form_field.help_text
            form_field.help_text = format_lazy('{} {}', help_text, msg) if help_text else msg
        return form_field

    def get_autocomplete_fields(self, request):
        """
        Return a list of ForeignKey and/or ManyToMany fields which should use
        an autocomplete widget.
        """
        return self.autocomplete_fields

    def get_view_on_site_url(self, obj=None):
        if obj is None or not self.view_on_site:
            return None

        if callable(self.view_on_site):
            return self.view_on_site(obj)
        elif self.view_on_site and hasattr(obj, 'get_absolute_url'):
            # use the ContentType lookup if view_on_site is True
            return reverse('admin:view_on_site', kwargs={
                'content_type_id': get_content_type_for_model(obj).pk,
</output>
````

## Step 45

<details><summary>model reasoning</summary>

```
The fix looks good. Now let me verify by creating a simple test to demonstrate that the fix works correctly. Since we can't easily import Django, let me create a simple conceptual test to show the fix works.

Actually, looking at the code again:
- In `formfield_for_foreignkey`, the widget logic is nested inside `if 'widget' not in kwargs:`.
- In `formfield_for_manytomany`, each widget setting is also wrapped with `if 'widget' not in kwargs:`.

The fix is correct. The change allows subclasses to override a custom widget in `formfield_for_manytomany` just like they can in `formfield_for_foreignkey`.

Now let me create the patch file.
```
</details>

THOUGHT: The fix is complete and looks good. The change adds `if 'widget' not in kwargs:` checks to all three widget assignments in `formfield_for_manytomany`, making it consistent with `formfield_for_foreignkey`. This allows subclasses to override the widget just like they can for foreign keys.

Now let me create the patch file as required:

```mswea_bash_command
cd /testbed && git diff django/contrib/admin/options.py > patch.txt && cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/contrib/admin/options.py b/django/contrib/admin/options.py
index 69a5fbf389..4cc3e09761 100644
--- a/django/contrib/admin/options.py
+++ b/django/contrib/admin/options.py
@@ -251,14 +251,17 @@ class BaseModelAdmin(metaclass=forms.MediaDefiningClass):
 
         autocomplete_fields = self.get_autocomplete_fields(request)
         if db_field.name in autocomplete_fields:
-            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in self.raw_id_fields:
-            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
-            kwargs['widget'] = widgets.FilteredSelectMultiple(
-                db_field.verbose_name,
-                db_field.name in self.filter_vertical
-            )
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.FilteredSelectMultiple(
+                    db_field.verbose_name,
+                    db_field.name in self.filter_vertical
+                )
 
         if 'queryset' not in kwargs:
             queryset = self.get_field_queryset(db, db_field, request)
</output>
````

## Step 46

<details><summary>model reasoning</summary>

```
The patch looks correct. The changes add `if 'widget' not in kwargs:` checks before each widget assignment in the `formfield_for_manytomany` method. This should fix the issue described in the PR description, which is that setting the widget parameter in `formfield_for_manytomany()` function doesn't work, unlike `formfield_for_foreignkey()`.

Let me verify the patch format once more as required.
```
</details>

THOUGHT: The patch is created with the correct format showing `--- a/` and `+++ b/` paths. Let me verify the patch before submitting.

```mswea_bash_command
cd /testbed && cat patch.txt | head -25
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/contrib/admin/options.py b/django/contrib/admin/options.py
index 69a5fbf389..4cc3e09761 100644
--- a/django/contrib/admin/options.py
+++ b/django/contrib/admin/options.py
@@ -251,14 +251,17 @@ class BaseModelAdmin(metaclass=forms.MediaDefiningClass):
 
         autocomplete_fields = self.get_autocomplete_fields(request)
         if db_field.name in autocomplete_fields:
-            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in self.raw_id_fields:
-            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
-            kwargs['widget'] = widgets.FilteredSelectMultiple(
-                db_field.verbose_name,
-                db_field.name in self.filter_vertical
-            )
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.FilteredSelectMultiple(
+                    db_field.verbose_name,
+                    db_field.name in self.filter_vertical
+                )
</output>
````

## Step 47

<details><summary>model reasoning</summary>

```
The patch looks correct. It only modifies the source file `django/contrib/admin/options.py` and makes exactly the necessary change to fix the issue described in the PR description.

The change adds `if 'widget' not in kwargs:` checks before setting the default widgets in `formfield_for_manytomany`, making it consistent with `formfield_for_foreignkey`. This allows subclasses to override the widget passed as a parameter, which was the issue stated in the PR description.

Let me submit the task.
```
</details>

THOUGHT: The patch is ready. It contains the necessary changes to fix the issue where `widget` parameter was not being respected in `formfield_for_manytomany()`. The fix adds `if 'widget' not in kwargs:` checks before setting the default widgets, making `formfield_for_manytomany()` consistent with `formfield_for_foreignkey()`.

Let me submit the task.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/contrib/admin/options.py b/django/contrib/admin/options.py
index 69a5fbf389..4cc3e09761 100644
--- a/django/contrib/admin/options.py
+++ b/django/contrib/admin/options.py
@@ -251,14 +251,17 @@ class BaseModelAdmin(metaclass=forms.MediaDefiningClass):
 
         autocomplete_fields = self.get_autocomplete_fields(request)
         if db_field.name in autocomplete_fields:
-            kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = AutocompleteSelectMultiple(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in self.raw_id_fields:
-            kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.ManyToManyRawIdWidget(db_field.remote_field, self.admin_site, using=db)
         elif db_field.name in [*self.filter_vertical, *self.filter_horizontal]:
-            kwargs['widget'] = widgets.FilteredSelectMultiple(
-                db_field.verbose_name,
-                db_field.name in self.filter_vertical
-            )
+            if 'widget' not in kwargs:
+                kwargs['widget'] = widgets.FilteredSelectMultiple(
+                    db_field.verbose_name,
+                    db_field.name in self.filter_vertical
+                )
 
         if 'queryset' not in kwargs:
             queryset = self.get_field_queryset(db, db_field, request)
```
