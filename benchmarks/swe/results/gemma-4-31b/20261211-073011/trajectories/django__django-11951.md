# django__django-11951: resolved

django/django · difficulty <15 min fix · 11 steps · 1766 output tokens · 106.3 s · exit `Submitted`

## Task

bulk_create batch_size param overrides the compatible batch size calculation
Description
	 
		(last modified by Ahmet Kucuk)
	 
At this line: ​https://github.com/django/django/blob/stable/2.2.x/django/db/models/query.py#L1197
batch_size param overrides compatible batch size calculation. This looks like a bug as bulk_update properly picks the minimum of two:
​https://github.com/django/django/blob/stable/2.2.x/django/db/models/query.py#L504
I suggest using similar
 batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size
logic in bulk_create as well. I am happy to open a PR for it.

## Step 1

THOUGHT: I need to explore the codebase to find the `bulk_create` and `bulk_update` methods mentioned in the PR description. Based on the description, these should be in `django/db/models/query.py`. I will start by listing the files to confirm the directory structure.

```mswea_bash_command
find . -maxdepth 4 -name query.py
```

Output:

````
<returncode>0</returncode>
<output>
./django/db/models/query.py
</output>
````

## Step 2

THOUGHT: Now that I've located `django/db/models/query.py`, I need to examine the `bulk_create` and `bulk_update` methods to understand how `batch_size` is currently handled and how it differs between the two. I'll read the relevant parts of the file.

```mswea_bash_command
grep -nC 10 "def bulk_create" django/db/models/query.py && grep -nC 10 "def bulk_update" django/db/models/query.py
```

Output:

````
<returncode>0</returncode>
<output>
428-        obj = self.model(**kwargs)
429-        self._for_write = True
430-        obj.save(force_insert=True, using=self.db)
431-        return obj
432-
433-    def _populate_pk_values(self, objs):
434-        for obj in objs:
435-            if obj.pk is None:
436-                obj.pk = obj._meta.pk.get_pk_value_on_save(obj)
437-
438:    def bulk_create(self, objs, batch_size=None, ignore_conflicts=False):
439-        """
440-        Insert each of the instances into the database. Do *not* call
441-        save() on each of the instances, do not send any pre/post_save
442-        signals, and do not set the primary key attribute if it is an
443-        autoincrement field (except if features.can_return_rows_from_bulk_insert=True).
444-        Multi-table models are not supported.
445-        """
446-        # When you bulk insert you don't get the primary keys back (if it's an
447-        # autoincrement, except if can_return_rows_from_bulk_insert=True), so
448-        # you can't insert into the child tables which references this. There
492-                if connection.features.can_return_rows_from_bulk_insert and not ignore_conflicts:
493-                    assert len(returned_columns) == len(objs_without_pk)
494-                for obj_without_pk, results in zip(objs_without_pk, returned_columns):
495-                    for result, field in zip(results, opts.db_returning_fields):
496-                        setattr(obj_without_pk, field.attname, result)
497-                    obj_without_pk._state.adding = False
498-                    obj_without_pk._state.db = self.db
499-
500-        return objs
501-
502:    def bulk_update(self, objs, fields, batch_size=None):
503-        """
504-        Update the given fields in each of the given objects in the database.
505-        """
506-        if batch_size is not None and batch_size < 0:
507-            raise ValueError('Batch size must be a positive integer.')
508-        if not fields:
509-            raise ValueError('Field names must be given to bulk_update().')
510-        objs = tuple(objs)
511-        if any(obj.pk is None for obj in objs):
512-            raise ValueError('All bulk_update() objects must have a primary key set.')
</output>
````

## Step 3

THOUGHT: The `grep` output for `bulk_create` was truncated and didn't show the `batch_size` logic. I need to read the `bulk_create` method more carefully, specifically around where `batch_size` is processed. The PR description mentions a line around 1197 in a different version of Django, but in this version, `bulk_create` starts at line 438. I'll read the whole `bulk_create` method.

```mswea_bash_command
sed -n '438,500p' django/db/models/query.py
```

Output:

````
<returncode>0</returncode>
<output>
    def bulk_create(self, objs, batch_size=None, ignore_conflicts=False):
        """
        Insert each of the instances into the database. Do *not* call
        save() on each of the instances, do not send any pre/post_save
        signals, and do not set the primary key attribute if it is an
        autoincrement field (except if features.can_return_rows_from_bulk_insert=True).
        Multi-table models are not supported.
        """
        # When you bulk insert you don't get the primary keys back (if it's an
        # autoincrement, except if can_return_rows_from_bulk_insert=True), so
        # you can't insert into the child tables which references this. There
        # are two workarounds:
        # 1) This could be implemented if you didn't have an autoincrement pk
        # 2) You could do it by doing O(n) normal inserts into the parent
        #    tables to get the primary keys back and then doing a single bulk
        #    insert into the childmost table.
        # We currently set the primary keys on the objects when using
        # PostgreSQL via the RETURNING ID clause. It should be possible for
        # Oracle as well, but the semantics for extracting the primary keys is
        # trickier so it's not done yet.
        assert batch_size is None or batch_size > 0
        # Check that the parents share the same concrete model with the our
        # model to detect the inheritance pattern ConcreteGrandParent ->
        # MultiTableParent -> ProxyChild. Simply checking self.model._meta.proxy
        # would not identify that case as involving multiple tables.
        for parent in self.model._meta.get_parent_list():
            if parent._meta.concrete_model is not self.model._meta.concrete_model:
                raise ValueError("Can't bulk create a multi-table inherited model")
        if not objs:
            return objs
        self._for_write = True
        connection = connections[self.db]
        opts = self.model._meta
        fields = opts.concrete_fields
        objs = list(objs)
        self._populate_pk_values(objs)
        with transaction.atomic(using=self.db, savepoint=False):
            objs_with_pk, objs_without_pk = partition(lambda o: o.pk is None, objs)
            if objs_with_pk:
                returned_columns = self._batched_insert(
                    objs_with_pk, fields, batch_size, ignore_conflicts=ignore_conflicts,
                )
                for obj_with_pk, results in zip(objs_with_pk, returned_columns):
                    for result, field in zip(results, opts.db_returning_fields):
                        if field != opts.pk:
                            setattr(obj_with_pk, field.attname, result)
                for obj_with_pk in objs_with_pk:
                    obj_with_pk._state.adding = False
                    obj_with_pk._state.db = self.db
            if objs_without_pk:
                fields = [f for f in fields if not isinstance(f, AutoField)]
                returned_columns = self._batched_insert(
                    objs_without_pk, fields, batch_size, ignore_conflicts=ignore_conflicts,
                )
                if connection.features.can_return_rows_from_bulk_insert and not ignore_conflicts:
                    assert len(returned_columns) == len(objs_without_pk)
                for obj_without_pk, results in zip(objs_without_pk, returned_columns):
                    for result, field in zip(results, opts.db_returning_fields):
                        setattr(obj_without_pk, field.attname, result)
                    obj_without_pk._state.adding = False
                    obj_without_pk._state.db = self.db

        return objs
</output>
````

## Step 4

THOUGHT: The `bulk_create` method calls `_batched_insert`. I need to check how `_batched_insert` handles the `batch_size` parameter.

```mswea_bash_command
grep -n "def _batched_insert" django/db/models/query.py
```

Output:

````
<returncode>0</returncode>
<output>
1205:    def _batched_insert(self, objs, fields, batch_size, ignore_conflicts=False):
</output>
````

## Step 5

THOUGHT: I need to examine the `_batched_insert` method to see how it handles the `batch_size` parameter. The PR description suggests that it currently overrides the compatible batch size calculation, whereas `bulk_update` (which I should also examine for comparison) takes the minimum of the provided `batch_size` and the maximum compatible batch size.

First, let's look at `_batched_insert` around line 1205.

```mswea_bash_command
sed -n '1205,1240p' django/db/models/query.py
```

Output:

````
<returncode>0</returncode>
<output>
    def _batched_insert(self, objs, fields, batch_size, ignore_conflicts=False):
        """
        Helper method for bulk_create() to insert objs one batch at a time.
        """
        if ignore_conflicts and not connections[self.db].features.supports_ignore_conflicts:
            raise NotSupportedError('This database backend does not support ignoring conflicts.')
        ops = connections[self.db].ops
        batch_size = (batch_size or max(ops.bulk_batch_size(fields, objs), 1))
        inserted_rows = []
        bulk_return = connections[self.db].features.can_return_rows_from_bulk_insert
        for item in [objs[i:i + batch_size] for i in range(0, len(objs), batch_size)]:
            if bulk_return and not ignore_conflicts:
                inserted_columns = self._insert(
                    item, fields=fields, using=self.db,
                    returning_fields=self.model._meta.db_returning_fields,
                    ignore_conflicts=ignore_conflicts,
                )
                if isinstance(inserted_columns, list):
                    inserted_rows.extend(inserted_columns)
                else:
                    inserted_rows.append(inserted_columns)
            else:
                self._insert(item, fields=fields, using=self.db, ignore_conflicts=ignore_conflicts)
        return inserted_rows

    def _chain(self, **kwargs):
        """
        Return a copy of the current QuerySet that's ready for another
        operation.
        """
        obj = self._clone()
        if obj._sticky_filter:
            obj.query.filter_is_sticky = True
            obj._sticky_filter = False
        obj.__dict__.update(kwargs)
        return obj
</output>
````

## Step 6

THOUGHT: In `_batched_insert`, the `batch_size` is currently set as:
`batch_size = (batch_size or max(ops.bulk_batch_size(fields, objs), 1))`

This means if `batch_size` is provided, it completely overrides the `ops.bulk_batch_size` calculation, regardless of whether the provided `batch_size` is larger than what the database backend can handle.

As mentioned in the PR, `bulk_update` handles this differently. Let me check `bulk_update` again to see how it implements the `min()` logic.

```mswea_bash_command
sed -n '502,530p' django/db/models/query.py
```

Output:

````
<returncode>0</returncode>
<output>
    def bulk_update(self, objs, fields, batch_size=None):
        """
        Update the given fields in each of the given objects in the database.
        """
        if batch_size is not None and batch_size < 0:
            raise ValueError('Batch size must be a positive integer.')
        if not fields:
            raise ValueError('Field names must be given to bulk_update().')
        objs = tuple(objs)
        if any(obj.pk is None for obj in objs):
            raise ValueError('All bulk_update() objects must have a primary key set.')
        fields = [self.model._meta.get_field(name) for name in fields]
        if any(not f.concrete or f.many_to_many for f in fields):
            raise ValueError('bulk_update() can only be used with concrete fields.')
        if any(f.primary_key for f in fields):
            raise ValueError('bulk_update() cannot be used with primary key fields.')
        if not objs:
            return
        # PK is used twice in the resulting update query, once in the filter
        # and once in the WHEN. Each field will also have one CAST.
        max_batch_size = connections[self.db].ops.bulk_batch_size(['pk', 'pk'] + fields, objs)
        batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size
        requires_casting = connections[self.db].features.requires_casted_case_in_updates
        batches = (objs[i:i + batch_size] for i in range(0, len(objs), batch_size))
        updates = []
        for batch_objs in batches:
            update_kwargs = {}
            for field in fields:
                when_statements = []
</output>
````

## Step 7

THOUGHT: In `bulk_update`, the code uses:
`max_batch_size = connections[self.db].ops.bulk_batch_size(['pk', 'pk'] + fields, objs)`
`batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size`

In `_batched_insert` (used by `bulk_create`), it currently uses:
`batch_size = (batch_size or max(ops.bulk_batch_size(fields, objs), 1))`

I should change `_batched_insert` to use the `min` logic to ensure that the `batch_size` doesn't exceed the maximum compatible batch size.

Let's modify `django/db/models/query.py` at line 1212.

Current:
```python
        batch_size = (batch_size or max(ops.bulk_batch_size(fields, objs), 1))
```

Proposed:
```python
        max_batch_size = max(ops.bulk_batch_size(fields, objs), 1)
        batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size
```

Wait, I should check if `ops.bulk_batch_size` can return something that would make `max(..., 1)` necessary. In `bulk_update`, it just calls `ops.bulk_batch_size` without the `max(..., 1)`. Let's see if `bulk_batch_size` can be 0 or negative. Usually, it returns a positive integer.

Actually, let's stick to a pattern similar to `bulk_update` but keep the `max(..., 1)` safety if it was there.

Actually, let's look at `_batched_insert` again.
```python
        ops = connections[self.db].ops
        batch_size = (batch_size or max(ops.bulk_batch_size(fields, objs), 1))
```

I will change it to:
```python
        ops = connections[self.db].ops
        max_batch_size = max(ops.bulk_batch_size(fields, objs), 1)
        batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size
```

Let's apply this change.

```mswea_bash_command
sed -i '1212s/        batch_size = (batch_size or max(ops.bulk_batch_size(fields, objs), 1))/        max_batch_size = max(ops.bulk_batch_size(fields, objs), 1)\n        batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size/' django/db/models/query.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: I have modified `django/db/models/query.py` to ensure that `batch_size` in `bulk_create` (via `_batched_insert`) does not exceed the maximum batch size supported by the database backend, bringing it in line with the behavior of `bulk_update`.

Now I will verify the change by reading the modified section of the file.

```mswea_bash_command
sed -n '1205,1220p' django/db/models/query.py
```

Output:

````
<returncode>0</returncode>
<output>
    def _batched_insert(self, objs, fields, batch_size, ignore_conflicts=False):
        """
        Helper method for bulk_create() to insert objs one batch at a time.
        """
        if ignore_conflicts and not connections[self.db].features.supports_ignore_conflicts:
            raise NotSupportedError('This database backend does not support ignoring conflicts.')
        ops = connections[self.db].ops
        max_batch_size = max(ops.bulk_batch_size(fields, objs), 1)
        batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size
        inserted_rows = []
        bulk_return = connections[self.db].features.can_return_rows_from_bulk_insert
        for item in [objs[i:i + batch_size] for i in range(0, len(objs), batch_size)]:
            if bulk_return and not ignore_conflicts:
                inserted_columns = self._insert(
                    item, fields=fields, using=self.db,
                    returning_fields=self.model._meta.db_returning_fields,
</output>
````

## Step 9

THOUGHT: I have successfully modified the `_batched_insert` method in `django/db/models/query.py` to ensure that the `batch_size` parameter does not override the compatible batch size calculation, but rather uses the minimum of the provided `batch_size` and the maximum compatible batch size. This aligns `bulk_create`'s behavior with `bulk_update`.

I will now create the patch file.

```mswea_bash_command
git diff -- django/db/models/query.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 10

THOUGHT: I have created the patch file. Now I need to verify its contents to ensure only the intended changes to `django/db/models/query.py` are included.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/db/models/query.py b/django/db/models/query.py
index 794e0faae7..92349cd0c5 100644
--- a/django/db/models/query.py
+++ b/django/db/models/query.py
@@ -1209,7 +1209,8 @@ class QuerySet:
         if ignore_conflicts and not connections[self.db].features.supports_ignore_conflicts:
             raise NotSupportedError('This database backend does not support ignoring conflicts.')
         ops = connections[self.db].ops
-        batch_size = (batch_size or max(ops.bulk_batch_size(fields, objs), 1))
+        max_batch_size = max(ops.bulk_batch_size(fields, objs), 1)
+        batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size
         inserted_rows = []
         bulk_return = connections[self.db].features.can_return_rows_from_bulk_insert
         for item in [objs[i:i + batch_size] for i in range(0, len(objs), batch_size)]:
</output>
````

## Step 11

THOUGHT: I have verified the patch and it correctly implements the fix as requested in the PR description, ensuring that `bulk_create` uses the minimum of the user-provided `batch_size` and the backend's calculated `max_batch_size`.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/db/models/query.py b/django/db/models/query.py
index 794e0faae7..92349cd0c5 100644
--- a/django/db/models/query.py
+++ b/django/db/models/query.py
@@ -1209,7 +1209,8 @@ class QuerySet:
         if ignore_conflicts and not connections[self.db].features.supports_ignore_conflicts:
             raise NotSupportedError('This database backend does not support ignoring conflicts.')
         ops = connections[self.db].ops
-        batch_size = (batch_size or max(ops.bulk_batch_size(fields, objs), 1))
+        max_batch_size = max(ops.bulk_batch_size(fields, objs), 1)
+        batch_size = min(batch_size, max_batch_size) if batch_size else max_batch_size
         inserted_rows = []
         bulk_return = connections[self.db].features.can_return_rows_from_bulk_insert
         for item in [objs[i:i + batch_size] for i in range(0, len(objs), batch_size)]:
```
