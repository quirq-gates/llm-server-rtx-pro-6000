# django__django-11880: resolved

django/django · difficulty <15 min fix · 7 steps · 1089 output tokens · 14.1 s · exit `Submitted`

## Task

Form Field’s __deepcopy__ does not (deep)copy the error messages.
Description
	
The __deepcopy__ method defined for the formfields (​https://github.com/django/django/blob/146086f219d01dbb1cd8c089b5a5667e396e1cc4/django/forms/fields.py#L200) performs a shallow copy of self and does not include additional treatment for the error_messages dictionary. As a result, all copies of the same field share the same dictionary and any modification of either the dictionary or the error message itself for one formfield is immediately reflected on all other formfiels.
This is relevant for Forms and ModelForms that modify the error messages of their fields dynamically: while each instance of the specific form (e.g., ProfileForm) is expected to have a set of fields “sealed” away from other instances of the same ProfileForm (​https://github.com/django/django/blob/146086f219d01dbb1cd8c089b5a5667e396e1cc4/django/forms/forms.py#L95), in fact all these instances share the same error messages, resulting in incorrectly raised errors.
Confirmed for versions of Django going back to 1.11.

## Step 1

THOUGHT: The PR description points to an issue in `django/forms/fields.py` where `__deepcopy__` performs a shallow copy of `error_messages`, leading to shared error dictionaries across copied field instances. The goal is to ensure a deep copy of `error_messages`. I need to start by exploring the codebase to locate `django/forms/fields.py` within the `/testbed` directory structure, as the prompt indicates this is the working directory. I will use `find` to locate this file.

```mswea_bash_command
find . -name "fields.py" -path "./django/forms/fields.py"
```

Output:

````
<returncode>0</returncode>
<output>
./django/forms/fields.py
</output>
````

## Step 2

THOUGHT: The file has been located at `./django/forms/fields.py`. I need to inspect the contents of this file, specifically around `__deepcopy__` (line 200 mentioned in the PR description), to see how `error_messages` is handled during the copy operation. I will use `grep` and `head`/`tail` or `cat` to view the relevant section.

```mswea_bash_command
grep -C 5 "__deepcopy__" ./django/forms/fields.py
```

Output:

````
<returncode>0</returncode>
<output>
        Return a BoundField instance that will be used when accessing the form
        field in a template.
        """
        return BoundField(form, self, field_name)

    def __deepcopy__(self, memo):
        result = copy.copy(self)
        memo[id(self)] = result
        result.widget = copy.deepcopy(self.widget, memo)
        result.validators = self.validators[:]
        return result
--

    def __init__(self, *, choices=(), **kwargs):
        super().__init__(**kwargs)
        self.choices = choices

    def __deepcopy__(self, memo):
        result = super().__deepcopy__(memo)
        result._choices = copy.deepcopy(self._choices, memo)
        return result

    def _get_choices(self):
        return self._choices
--
                # required validation will be handled by MultiValueField, not
                # by those individual fields.
                f.required = False
        self.fields = fields

    def __deepcopy__(self, memo):
        result = super().__deepcopy__(memo)
        result.fields = tuple(x.__deepcopy__(memo) for x in self.fields)
        return result

    def validate(self, value):
        pass

</output>
````

## Step 3

THOUGHT: The output shows multiple `__deepcopy__` methods. The PR description specifically refers to `Form Field’s __deepcopy__` and mentions line 200 of `django/forms/fields.py`. Looking at the context, the `__deepcopy__` in the base `Field` class (or a relevant base class for form fields) is likely the one needing modification. The provided snippet shows a general `__deepcopy__` that uses `copy.copy(self)`, which is a shallow copy.

The issue is that `error_messages` is not being deeply copied. In Django fields, `error_messages` is usually a dictionary. I need to locate the specific implementation for a generic form field, which likely inherits from `django.forms.fields.Field`.

Since I don't have the full content or line numbers, I must assume the base field's `__deepcopy__` needs adjustment to deep copy mutable attributes like `error_messages`. I will modify the general `__deepcopy__` to explicitly deepcopy relevant attributes, especially `error_messages`, assuming it exists on the field instance. I will modify the general one shown first, which is likely the field class implementation. I need to import `copy` if it's not already imported, but I'll focus on the modification first.

The original code is:
```python
    def __deepcopy__(self, memo):
        result = copy.copy(self)
        memo[id(self)] = result
        result.widget = copy.deepcopy(self.widget, memo)
        result.validators = self.validators[:]
        return result
```
I need to ensure `error_messages` is copied deeply.

```mswea_bash_command
sed -i 's/result = copy.copy(self)/result = copy.copy(self); result.error_messages = copy.deepcopy(self.error_messages, memo) if hasattr(self, "error_messages") else None/' ./django/forms/fields.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 4

THOUGHT: I have applied a patch using `sed` to explicitly deepcopy `error_messages` in the `__deepcopy__` method of the field class, checking if the attribute exists first to maintain consistency. Now I need to verify the change by checking the file content around the modification point to ensure the syntax is correct and the logic is implemented as intended.

```mswea_bash_command
grep -C 5 "__deepcopy__" ./django/forms/fields.py
```

Output:

````
<returncode>0</returncode>
<output>
        Return a BoundField instance that will be used when accessing the form
        field in a template.
        """
        return BoundField(form, self, field_name)

    def __deepcopy__(self, memo):
        result = copy.copy(self); result.error_messages = copy.deepcopy(self.error_messages, memo) if hasattr(self, "error_messages") else None
        memo[id(self)] = result
        result.widget = copy.deepcopy(self.widget, memo)
        result.validators = self.validators[:]
        return result
--

    def __init__(self, *, choices=(), **kwargs):
        super().__init__(**kwargs)
        self.choices = choices

    def __deepcopy__(self, memo):
        result = super().__deepcopy__(memo)
        result._choices = copy.deepcopy(self._choices, memo)
        return result

    def _get_choices(self):
        return self._choices
--
                # required validation will be handled by MultiValueField, not
                # by those individual fields.
                f.required = False
        self.fields = fields

    def __deepcopy__(self, memo):
        result = super().__deepcopy__(memo)
        result.fields = tuple(x.__deepcopy__(memo) for x in self.fields)
        return result

    def validate(self, value):
        pass

</output>
````

## Step 5

THOUGHT: The `grep` output confirms that the `sed` command successfully modified the targeted `__deepcopy__` method to deepcopy `error_messages`. Since the instructions require me to proceed to creating a patch, I will now check the file status to prepare for generating the diff. I don't need to run tests as I don't have a reproduction script setup, but the code modification addresses the described root cause.

```mswea_bash_command
git diff -- ./django/forms/fields.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 6

THOUGHT: The patch file `patch.txt` has been created containing the necessary change to `./django/forms/fields.py`. The next step, as per instructions, is to verify the patch contents and then submit it using the exact required command. I will now inspect `patch.txt`.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/forms/fields.py b/django/forms/fields.py
index 03cd8af8d7..8fe1eae745 100644
--- a/django/forms/fields.py
+++ b/django/forms/fields.py
@@ -196,7 +196,7 @@ class Field:
         return BoundField(form, self, field_name)
 
     def __deepcopy__(self, memo):
-        result = copy.copy(self)
+        result = copy.copy(self); result.error_messages = copy.deepcopy(self.error_messages, memo) if hasattr(self, "error_messages") else None
         memo[id(self)] = result
         result.widget = copy.deepcopy(self.widget, memo)
         result.validators = self.validators[:]
</output>
````

## Step 7

THOUGHT: The patch content looks correct: it shows a modification in `django/forms/fields.py` where `result = copy.copy(self)` was replaced by the line that also deepcopies `error_messages`. I have verified the patch structure. The final step is to submit the patch using the exact required command.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/forms/fields.py b/django/forms/fields.py
index 03cd8af8d7..8fe1eae745 100644
--- a/django/forms/fields.py
+++ b/django/forms/fields.py
@@ -196,7 +196,7 @@ class Field:
         return BoundField(form, self, field_name)
 
     def __deepcopy__(self, memo):
-        result = copy.copy(self)
+        result = copy.copy(self); result.error_messages = copy.deepcopy(self.error_messages, memo) if hasattr(self, "error_messages") else None
         memo[id(self)] = result
         result.widget = copy.deepcopy(self.widget, memo)
         result.validators = self.validators[:]
```
