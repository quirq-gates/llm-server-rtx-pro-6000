# django__django-12304: patch failed to apply

django/django · difficulty <15 min fix · 13 steps · 915 output tokens · 14.7 s · exit `Submitted`

## Task

Enumeration Types are not usable in templates.
Description
	 
		(last modified by Mariusz Felisiak)
	 
The new ​enumeration types are great but can't be used in Django templates due to their being callable. For example this doesn't work:
{% if student.year_in_school == YearInSchool.FRESHMAN %}
This is because YearInSchool, being a class, is callable, and Django Templates always call callables with no arguments. The call fails because the required value argument is missing.
The easy solution would be to declare do_not_call_in_templates = True on the various Choices classes.

## Step 1

THOUGHT: I need to first understand the structure of the repository to locate the relevant files. Let me check what files are in the current directory.

```mswea_bash_command
ls -la
```

Output:

````
<returncode>0</returncode>
<output>
total 176
drwxrwxrwx  11 root root  4096 Aug 13 01:08 .
drwxr-xr-x   1 root root  4096 Dec  9 15:18 ..
-rw-r--r--   1 root root   782 Aug 13 01:07 .editorconfig
-rw-r--r--   1 root root    86 Aug 13 01:07 .eslintignore
-rw-r--r--   1 root root  1165 Aug 13 01:07 .eslintrc
drwxrwxrwx   8 root root  4096 Aug 13 01:08 .git
-rw-r--r--   1 root root   297 Aug 13 01:07 .gitattributes
-rw-r--r--   1 root root   353 Aug 13 01:07 .gitignore
-rw-r--r--   1 root root   164 Aug 13 01:07 .hgignore
drwxrwxrwx   2 root root  4096 Aug 13 01:07 .tx
-rw-r--r--   1 root root 37001 Aug 13 01:07 AUTHORS
-rw-r--r--   1 root root  1115 Aug 13 01:07 CONTRIBUTING.rst
drwxr-xr-x   2 root root  4096 Aug 13 01:08 Django.egg-info
-rw-r--r--   1 root root    51 Aug 13 01:07 FUNDING.yml
-rw-r--r--   1 root root   353 Aug 13 01:07 Gruntfile.js
-rw-r--r--   1 root root   236 Aug 13 01:07 INSTALL
-rw-r--r--   1 root root  1552 Aug 13 01:07 LICENSE
-rw-r--r--   1 root root 13221 Aug 13 01:07 LICENSE.python
-rw-r--r--   1 root root   307 Aug 13 01:07 MANIFEST.in
-rw-r--r--   1 root root  1900 Aug 13 01:07 README.rst
drwxrwxrwx  19 root root  4096 Aug 13 01:08 django
drwxrwxrwx  13 root root  4096 Aug 13 01:07 docs
drwxrwxrwx   2 root root  4096 Aug 13 01:07 extras
drwxrwxrwx   5 root root  4096 Aug 13 01:07 js_tests
-rw-r--r--   1 root root   347 Aug 13 01:07 package.json
drwxrwxrwx   2 root root  4096 Aug 13 01:07 scripts
-rw-r--r--   1 root root  2121 Aug 13 01:07 setup.cfg
-rw-r--r--   1 root root  2368 Aug 13 01:07 setup.py
drwxrwxrwx 212 root root 12288 Aug 13 01:07 tests
-rw-r--r--   1 root root  1535 Aug 13 01:07 tox.ini
</output>
````

## Step 2

THOUGHT: I need to explore the django directory to find where the enumeration types are defined. Based on the PR description, these are Choices classes that shouldn't be called in templates. Let me look at the django directory structure.

```mswea_bash_command
ls -la django/
```

Output:

````
<returncode>0</returncode>
<output>
total 92
drwxrwxrwx 19 root root 4096 Aug 13 01:08 .
drwxrwxrwx 11 root root 4096 Aug 13 01:08 ..
-rw-r--r--  1 root root  799 Aug 13 01:07 __init__.py
-rw-r--r--  1 root root  211 Aug 13 01:07 __main__.py
drwxr-xr-x  2 root root 4096 Aug 13 01:08 __pycache__
drwxrwxrwx  2 root root 4096 Aug 13 01:07 apps
drwxr-xr-x  2 root root 4096 Aug 13 01:07 bin
drwxrwxrwx  6 root root 4096 Aug 13 01:07 conf
drwxrwxrwx 17 root root 4096 Aug 13 01:07 contrib
drwxrwxrwx 10 root root 4096 Aug 13 01:07 core
drwxrwxrwx  5 root root 4096 Aug 13 01:07 db
drwxrwxrwx  2 root root 4096 Aug 13 01:07 dispatch
drwxrwxrwx  4 root root 4096 Aug 13 01:07 forms
drwxrwxrwx  2 root root 4096 Aug 13 01:07 http
drwxrwxrwx  2 root root 4096 Aug 13 01:07 middleware
-rw-r--r--  1 root root 4896 Aug 13 01:07 shortcuts.py
drwxrwxrwx  4 root root 4096 Aug 13 01:07 template
drwxrwxrwx  2 root root 4096 Aug 13 01:07 templatetags
drwxrwxrwx  2 root root 4096 Aug 13 01:07 test
drwxrwxrwx  2 root root 4096 Aug 13 01:07 urls
drwxrwxrwx  4 root root 4096 Aug 13 01:08 utils
drwxrwxrwx  5 root root 4096 Aug 13 01:07 views
</output>
````

## Step 3

THOUGHT: Enumeration types in Django are often defined in the `forms` module since they're closely related to form fields. Let me check the forms directory for Choices classes.

```mswea_bash_command
ls -la django/forms/
```

Output:

````
<returncode>0</returncode>
<output>
total 224
drwxrwxrwx  4 root root  4096 Aug 13 01:07 .
drwxrwxrwx 19 root root  4096 Aug 13 01:08 ..
-rw-r--r--  1 root root   368 Aug 13 01:07 __init__.py
-rw-r--r--  1 root root 10103 Aug 13 01:07 boundfield.py
-rw-r--r--  1 root root 45045 Aug 13 01:07 fields.py
-rw-r--r--  1 root root 19861 Aug 13 01:07 forms.py
-rw-r--r--  1 root root 18577 Aug 13 01:07 formsets.py
drwxrwxrwx  3 root root  4096 Aug 13 01:07 jinja2
-rw-r--r--  1 root root 56781 Aug 13 01:07 models.py
-rw-r--r--  1 root root  1970 Aug 13 01:07 renderers.py
drwxrwxrwx  3 root root  4096 Aug 13 01:07 templates
-rw-r--r--  1 root root  5633 Aug 13 01:07 utils.py
-rw-r--r--  1 root root 36950 Aug 13 01:07 widgets.py
</output>
````

## Step 4

THOUGHT: Let me also check the core directory since that's where core Django functionality is usually located, and it might contain the enumeration types.

```mswea_bash_command
ls -la django/core/
```

Output:

````
<returncode>0</returncode>
<output>
total 96
drwxrwxrwx 10 root root  4096 Aug 13 01:07 .
drwxrwxrwx 19 root root  4096 Aug 13 01:08 ..
-rw-r--r--  1 root root     0 Aug 13 01:07 __init__.py
-rw-r--r--  1 root root   386 Aug 13 01:07 asgi.py
drwxrwxrwx  3 root root  4096 Aug 13 01:07 cache
drwxrwxrwx  4 root root  4096 Aug 13 01:07 checks
-rw-r--r--  1 root root  5522 Aug 13 01:07 exceptions.py
drwxrwxrwx  2 root root  4096 Aug 13 01:07 files
drwxrwxrwx  2 root root  4096 Aug 13 01:07 handlers
drwxrwxrwx  3 root root  4096 Aug 13 01:07 mail
drwxrwxrwx  3 root root  4096 Aug 13 01:07 management
-rw-r--r--  1 root root  6095 Aug 13 01:07 paginator.py
drwxrwxrwx  2 root root  4096 Aug 13 01:07 serializers
drwxrwxrwx  2 root root  4096 Aug 13 01:07 servers
-rw-r--r--  1 root root   256 Aug 13 01:07 signals.py
-rw-r--r--  1 root root  6669 Aug 13 01:07 signing.py
-rw-r--r--  1 root root 18493 Aug 13 01:07 validators.py
-rw-r--r--  1 root root   388 Aug 13 01:07 wsgi.py
</output>
````

## Step 5

THOUGHT: Let me search for files containing "Choices" or "Enum" to locate where these types are defined. I'll use grep for this.

```mswea_bash_command
grep -r "class.*Choices" django/
```

Output:

````
<returncode>0</returncode>
<output>
django/contrib/admin/filters.py:class ChoicesFieldListFilter(FieldListFilter):
django/apps/config.py:                        "'%s' does not contain a class '%s'. Choices are: %s."
django/db/models/enums.py:class ChoicesMeta(enum.EnumMeta):
django/db/models/enums.py:class Choices(enum.Enum, metaclass=ChoicesMeta):
django/db/models/enums.py:class IntegerChoices(int, Choices):
django/db/models/enums.py:class TextChoices(str, Choices):
django/db/migrations/serializer.py:class ChoicesSerializer(BaseSerializer):
</output>
````

## Step 6

THOUGHT: I found the Choices classes in `django/db/models/enums.py`. Let me examine this file to understand how these classes are defined and where I need to add the `do_not_call_in_templates` attribute.

```mswea_bash_command
cat django/db/models/enums.py
```

Output:

````
<returncode>0</returncode>
<output>
import enum

from django.utils.functional import Promise

__all__ = ['Choices', 'IntegerChoices', 'TextChoices']


class ChoicesMeta(enum.EnumMeta):
    """A metaclass for creating a enum choices."""

    def __new__(metacls, classname, bases, classdict):
        labels = []
        for key in classdict._member_names:
            value = classdict[key]
            if (
                isinstance(value, (list, tuple)) and
                len(value) > 1 and
                isinstance(value[-1], (Promise, str))
            ):
                *value, label = value
                value = tuple(value)
            else:
                label = key.replace('_', ' ').title()
            labels.append(label)
            # Use dict.__setitem__() to suppress defenses against double
            # assignment in enum's classdict.
            dict.__setitem__(classdict, key, value)
        cls = super().__new__(metacls, classname, bases, classdict)
        cls._value2label_map_ = dict(zip(cls._value2member_map_, labels))
        # Add a label property to instances of enum which uses the enum member
        # that is passed in as "self" as the value to use when looking up the
        # label in the choices.
        cls.label = property(lambda self: cls._value2label_map_.get(self.value))
        return enum.unique(cls)

    def __contains__(cls, member):
        if not isinstance(member, enum.Enum):
            # Allow non-enums to match against member values.
            return any(x.value == member for x in cls)
        return super().__contains__(member)

    @property
    def names(cls):
        empty = ['__empty__'] if hasattr(cls, '__empty__') else []
        return empty + [member.name for member in cls]

    @property
    def choices(cls):
        empty = [(None, cls.__empty__)] if hasattr(cls, '__empty__') else []
        return empty + [(member.value, member.label) for member in cls]

    @property
    def labels(cls):
        return [label for _, label in cls.choices]

    @property
    def values(cls):
        return [value for value, _ in cls.choices]


class Choices(enum.Enum, metaclass=ChoicesMeta):
    """Class for creating enumerated choices."""

    def __str__(self):
        """
        Use value when cast to str, so that Choices set as model instance
        attributes are rendered as expected in templates and similar contexts.
        """
        return str(self.value)


class IntegerChoices(int, Choices):
    """Class for creating enumerated integer choices."""
    pass


class TextChoices(str, Choices):
    """Class for creating enumerated string choices."""

    def _generate_next_value_(name, start, count, last_values):
        return name
</output>
````

## Step 7

THOUGHT: I can see the Choices classes are defined in `django/db/models/enums.py`. The PR description mentions that these classes should have `do_not_call_in_templates = True` to prevent them from being called in Django templates. Let me add this attribute to each of the three main classes: Choices, IntegerChoices, and TextChoices.

I'll modify the file to add the attribute right after the class definition for each class.

```mswea_bash_command
sed -i 's/class Choices(enum.Enum, metaclass=ChoicesMeta):/class Choices(enum.Enum, metaclass=ChoicesMeta):\n    do_not_call_in_templates = True/' django/db/models/enums.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: I've added the `do_not_call_in_templates = True` attribute to the Choices class. Now let me add it to the IntegerChoices class as well.

```mswea_bash_command
sed -i 's/class IntegerChoices(int, Choices):/class IntegerChoices(int, Choices):\n    do_not_call_in_templates = True/' django/db/models/enums.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 9

THOUGHT: I've added the attribute to the IntegerChoices class. Now let me add it to the TextChoices class as well.

```mswea_bash_command
sed -i 's/class TextChoices(str, Choices):/class TextChoices(str, Choices):\n    do_not_call_in_templates = True/' django/db/models/enums.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 10

THOUGHT: I've added the `do_not_call_in_templates = True` attribute to all three Choices classes. Let me verify the changes by viewing the modified file.

```mswea_bash_command
cat django/db/models/enums.py
```

Output:

````
<returncode>0</returncode>
<output>
import enum

from django.utils.functional import Promise

__all__ = ['Choices', 'IntegerChoices', 'TextChoices']


class ChoicesMeta(enum.EnumMeta):
    """A metaclass for creating a enum choices."""

    def __new__(metacls, classname, bases, classdict):
        labels = []
        for key in classdict._member_names:
            value = classdict[key]
            if (
                isinstance(value, (list, tuple)) and
                len(value) > 1 and
                isinstance(value[-1], (Promise, str))
            ):
                *value, label = value
                value = tuple(value)
            else:
                label = key.replace('_', ' ').title()
            labels.append(label)
            # Use dict.__setitem__() to suppress defenses against double
            # assignment in enum's classdict.
            dict.__setitem__(classdict, key, value)
        cls = super().__new__(metacls, classname, bases, classdict)
        cls._value2label_map_ = dict(zip(cls._value2member_map_, labels))
        # Add a label property to instances of enum which uses the enum member
        # that is passed in as "self" as the value to use when looking up the
        # label in the choices.
        cls.label = property(lambda self: cls._value2label_map_.get(self.value))
        return enum.unique(cls)

    def __contains__(cls, member):
        if not isinstance(member, enum.Enum):
            # Allow non-enums to match against member values.
            return any(x.value == member for x in cls)
        return super().__contains__(member)

    @property
    def names(cls):
        empty = ['__empty__'] if hasattr(cls, '__empty__') else []
        return empty + [member.name for member in cls]

    @property
    def choices(cls):
        empty = [(None, cls.__empty__)] if hasattr(cls, '__empty__') else []
        return empty + [(member.value, member.label) for member in cls]

    @property
    def labels(cls):
        return [label for _, label in cls.choices]

    @property
    def values(cls):
        return [value for value, _ in cls.choices]


class Choices(enum.Enum, metaclass=ChoicesMeta):
    do_not_call_in_templates = True
    """Class for creating enumerated choices."""

    def __str__(self):
        """
        Use value when cast to str, so that Choices set as model instance
        attributes are rendered as expected in templates and similar contexts.
        """
        return str(self.value)


class IntegerChoices(int, Choices):
    do_not_call_in_templates = True
    """Class for creating enumerated integer choices."""
    pass


class TextChoices(str, Choices):
    do_not_call_in_templates = True
    """Class for creating enumerated string choices."""

    def _generate_next_value_(name, start, count, last_values):
        return name
</output>
````

## Step 11

THOUGHT: I've successfully added the `do_not_call_in_templates = True` attribute to all three Choices classes. This should resolve the issue where enumerations couldn't be used in Django templates because they were callable. Let me now prepare the patch for submission.

```mswea_bash_command
git diff -- django/db/models/enums.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 12

THOUGHT: Let me verify the patch file to ensure it only contains the intended changes.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/db/models/enums.py b/django/db/models/enums.py
index f48143ddaf..72c68d25ab 100644
--- a/django/db/models/enums.py
+++ b/django/db/models/enums.py
@@ -59,6 +59,7 @@ class ChoicesMeta(enum.EnumMeta):
 
 
 class Choices(enum.Enum, metaclass=ChoicesMeta):
+    do_not_call_in_templates = True
     """Class for creating enumerated choices."""
 
     def __str__(self):
@@ -70,11 +71,13 @@ class Choices(enum.Enum, metaclass=ChoicesMeta):
 
 
 class IntegerChoices(int, Choices):
+    do_not_call_in_templates = True
     """Class for creating enumerated integer choices."""
     pass
 
 
 class TextChoices(str, Choices):
+    do_not_call_in_templates = True
     """Class for creating enumerated string choices."""
 
     def _generate_next_value_(name, start, count, last_values):
</output>
````

## Step 13

THOUGHT: The patch looks good; it only contains the additions of the `do_not_call_in_templates = True` attribute to the three Choices classes. Now I'll submit the patch as required.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/db/models/enums.py b/django/db/models/enums.py
index f48143ddaf..72c68d25ab 100644
--- a/django/db/models/enums.py
+++ b/django/db/models/enums.py
@@ -59,6 +59,7 @@ class ChoicesMeta(enum.EnumMeta):
 
 
 class Choices(enum.Enum, metaclass=ChoicesMeta):
+    do_not_call_in_templates = True
     """Class for creating enumerated choices."""
 
     def __str__(self):
@@ -70,11 +71,13 @@ class Choices(enum.Enum, metaclass=ChoicesMeta):
 
 
 class IntegerChoices(int, Choices):
+    do_not_call_in_templates = True
     """Class for creating enumerated integer choices."""
     pass
 
 
 class TextChoices(str, Choices):
+    do_not_call_in_templates = True
     """Class for creating enumerated string choices."""
 
     def _generate_next_value_(name, start, count, last_values):
```
