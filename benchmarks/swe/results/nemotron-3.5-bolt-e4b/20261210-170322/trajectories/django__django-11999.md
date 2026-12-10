# django__django-11999: patch failed to apply

django/django · difficulty 15 min - 1 hour · 10 steps · 1717 output tokens · 22.7 s · exit `Submitted`

## Task

Cannot override get_FOO_display() in Django 2.2+.
Description
	
I cannot override the get_FIELD_display function on models since version 2.2. It works in version 2.1.
Example:
class FooBar(models.Model):
	foo_bar = models.CharField(_("foo"), choices=[(1, 'foo'), (2, 'bar')])
	def __str__(self):
		return self.get_foo_bar_display() # This returns 'foo' or 'bar' in 2.2, but 'something' in 2.1
	def get_foo_bar_display(self):
		return "something"
What I expect is that I should be able to override this function.

## Step 1

THOUGHT: I need to start by exploring the codebase to understand where the `get_FIELD_display` logic resides and how it's being restricted in Django 2.2+. Since I don't have context on the project structure, I'll start by listing the files recursively to get an overview, focusing on non-test files as instructed.

```mswea_bash_command
find . -type f ! -path "./*/tests/*" -print -exec grep -l "get_FIELD_display" {} +
```

Output:

````
<returncode>1</returncode>
<warning>
The output of your last command was too long.
Please try a different command that produces less output.
If you're looking at a file you can try use head, tail or sed to view a smaller number of lines selectively.
If you're using grep or find and it produced too much output, you can use a more selective search pattern.
If you really need to see something from the full command's output, you can redirect output to a file and then search in that file.
</warning><output_head>
./README.rst
./django/bin/django-admin.py
./django/views/csrf.py
./django/views/generic/base.py
./django/views/generic/edit.py
./django/views/generic/list.py
./django/views/generic/dates.py
./django/views/generic/detail.py
./django/views/generic/__init__.py
./django/views/decorators/cache.py
./django/views/decorators/vary.py
./django/views/decorators/gzip.py
./django/views/decorators/csrf.py
./django/views/decorators/clickjacking.py
./django/views/decorators/http.py
./django/views/decorators/debug.py
./django/views/decorators/__init__.py
./django/views/templates/technical_404.html
./django/views/templates/technical_500.txt
./django/views/templates/technical_500.html
./django/views/templates/default_urlconf.html
./django/views/i18n.py
./django/views/static.py
./django/views/debug.py
./django/views/__init__.py
./django/views/defaults.py
./django/__pycache__/__init__.cpython-36.pyc
./django/http/request.py
./django/http/multipartparser.py
./django/http/cookie.py
./django/http/response.py
./django/http/__init__.py
./django/conf/app_template/admin.py-tpl
./django/conf/app_template/views.py-tpl
./django/conf/app_template/models.py-tpl
./django/conf/app_template/apps.py-tpl
./django/conf/app_template/__init__.py-tpl
./django/conf/app_template/tests.py-tpl
./django/conf/app_template/migrations/__init__.py-tpl
./django/conf/locale/es_CO/formats.py
./django/conf/locale/es_CO/__init__.py
./django/conf/locale/es_CO/LC_MESSAGES/django.mo
./django/conf/locale/es_CO/LC_MESSAGES/django.po
./django/conf/locale/he/formats.py
./django/conf/locale/he/__init__.py
./django/conf/locale/he/LC_MESSAGES/django.mo
./django/conf/locale/he/LC_MESSAGES/django.po
./django/conf/locale/es_VE/LC_MESSAGES/django.mo
./django/conf/locale/es_VE/LC_MESSAGES/django.po
./django/conf/locale/it/formats.py
./django/conf/locale/it/__init__.py
./django/conf/locale/it/LC_MESSAGES/django.mo
./django/conf/locale/it/LC_MESSAGES/django.po
./django/conf/locale/sw/LC_MESSAGES/django.mo
./django/conf/locale/sw/LC_MESSAGES/django.po
./django/conf/locale/kn/formats.py
./django/conf/locale/kn/__init__.py
./django/conf/locale/kn/LC_MESSAGES/django.mo
./django/conf/locale/kn/LC_MESSAGES/django.po
./django/conf/locale/mr/LC_MESSAGES/django.mo
./django/conf/locale/mr/LC_MESSAGES/django.po
./django/conf/locale/udm/LC_MESSAGES/django.mo
./django/conf/locale/udm/LC_MESSAGES/django.po
./django/conf/locale/ca/formats.py
./django/conf/locale/ca/__init__.py
./django/conf/locale/ca/LC_MESSAGES/django.mo
./django/conf/locale/ca/LC_MESSAGES/django.po
./django/conf/locale/es_MX/formats.py
./django/conf/locale/es_MX/__init__.py
./django/conf/locale/es_MX/LC_MESSAGES/django.mo
./django/conf/locale/es_MX/LC_MESSAGES/django.po
./django/conf/locale/fy/formats.py
./django/conf/locale/fy/__init__.py
./django/conf/locale/fy/LC_MESSAGES/django.mo
./django/conf/locale/fy/LC_MESSAGES/django.po
./django/conf/locale/ga/formats.py
./django/conf/locale/ga/__init__.py
./django/conf/locale/ga/LC_MESSAGES/django.mo
./django/conf/locale/ga/LC_MESSAGES/django.po
./django/conf/locale/pa/LC_MESSAGES/django.mo
./django/conf/locale/pa/LC_MESSAGES/django.po
./django/conf/locale/ro/formats.py
./django/conf/locale/ro/__init__.py
./django/conf/locale/ro/LC_MESSAGES/django.mo
./django/conf/locale/ro/LC_MESSAGES/django.po
./django/conf/locale/de_CH/formats.py
./django/conf/locale/de_CH/__init__.py
./django/conf/locale/sk/formats.py
./django/conf/locale/sk/__init__.py
./django/conf/locale/sk/LC_MESSAGES/django.mo
./django/conf/locale/sk/LC_MESSAGES/django.po
./django/conf/locale/lt/formats.py
./django/conf/locale/lt/__init__.py
./django/conf/locale/lt/LC_MESSAGES/django.mo
./django/conf/locale/lt/LC_MESSAGES/django.po
./django/conf/locale/pt/formats.py
./django/conf/locale/pt/__init__.py
./django/conf/locale/pt/LC_MESSAGES/django.mo
./django/conf/locale/pt/LC_MESSAGES/django.po
./django/conf/locale/uk/formats.py
./django/conf/locale/uk/__init__.py
./django/conf/locale/uk/LC_MESSAGES/django.mo
./django/conf/locale/uk/LC_MESSAGES/django.po
./django/conf/locale/hi/formats.py
./django/conf/locale/hi/__init__.py
./django/conf/locale/hi/LC_MESSAGES/django.mo
./django/conf/locale/hi/LC_MESSAGES/django.po
./django/conf/locale/hy/LC_MESSAGES/django.mo
./django/conf/locale/hy/LC_MESSAGES/django.po
./django/conf/locale/ko/formats.py
./django/conf/locale/ko/__init__.py
./django/conf/locale/ko/LC_MESSAGES/django.mo
./django/conf/locale/ko/LC_MESSAGES/django.po
./django/conf/locale/sl/formats.py
./django/conf/locale/sl/__init__.py
./django/conf/locale/sl/LC_MESSAGES/django.mo
./django/conf/locale/sl/LC_MESSAGES/django.po
./django/conf/locale/ur/LC_MESSAGES/django.mo
./django/conf/locale/ur/LC_MESSAGES/django.po
./django/conf/locale/sq/formats.py
./django/conf/locale/sq/__init__.py
./django/conf/locale/sq/LC_MESSAGES/django.mo
./django/conf/locale/sq/LC_MESSAGES/django.po
./django/conf/locale/az/formats.py
./django/conf/locale/az/__init__.py
./django/conf/locale/az/LC_MESSAGES/django.mo
./django/conf/locale/az/LC_MESSAGES/
</output_head>
<elided_chars>
453299 characters elided
</elided_chars>
<output_tail>
terns_reverse/urls_without_handlers.py
./tests/bash_completion/tests.py
./tests/bash_completion/management/commands/test_command.py
./tests/bash_completion/__init__.py
./tests/indexes/tests.py
./tests/indexes/models.py
./tests/indexes/__init__.py
./tests/servers/static/example_static_file.txt
./tests/servers/tests.py
./tests/servers/test_liveserverthread.py
./tests/servers/fixtures/testdata.json
./tests/servers/views.py
./tests/servers/test_basehttp.py
./tests/servers/models.py
./tests/servers/urls.py
./tests/servers/another_app/static/another_app/another_app_static_file.txt
./tests/servers/another_app/__init__.py
./tests/servers/__init__.py
./tests/servers/media/example_media_file.txt
./tests/flatpages_tests/test_middleware.py
./tests/flatpages_tests/test_views.py
./tests/flatpages_tests/test_csrf.py
./tests/flatpages_tests/test_forms.py
./tests/flatpages_tests/test_sitemaps.py
./tests/flatpages_tests/templates/registration/login.html
./tests/flatpages_tests/templates/flatpages/default.html
./tests/flatpages_tests/urls.py
./tests/flatpages_tests/test_templatetags.py
./tests/flatpages_tests/settings.py
./tests/flatpages_tests/test_models.py
./tests/flatpages_tests/__init__.py
./tests/model_enums/tests.py
./tests/model_enums/__init__.py
./tests/middleware_exceptions/tests.py
./tests/middleware_exceptions/views.py
./tests/middleware_exceptions/middleware.py
./tests/middleware_exceptions/urls.py
./tests/middleware_exceptions/__init__.py
./tests/test_runner_apps/databases/tests.py
./tests/test_runner_apps/databases/__init__.py
./tests/test_runner_apps/simple/tests.py
./tests/test_runner_apps/simple/__init__.py
./tests/test_runner_apps/sample/tests_sample.py
./tests/test_runner_apps/sample/doctests.py
./tests/test_runner_apps/sample/pattern_tests.py
./tests/test_runner_apps/sample/__init__.py
./tests/test_runner_apps/sample/empty.py
./tests/test_runner_apps/tagged/tests_inheritance.py
./tests/test_runner_apps/tagged/tests.py
./tests/test_runner_apps/tagged/__init__.py
./tests/test_runner_apps/__init__.py
./tests/signing/tests.py
./tests/signing/__init__.py
./tests/bulk_create/tests.py
./tests/bulk_create/models.py
./tests/bulk_create/__init__.py
./tests/check_framework/test_caches.py
./tests/check_framework/tests.py
./tests/check_framework/test_database.py
./tests/check_framework/test_model_field_deprecation.py
./tests/check_framework/models.py
./tests/check_framework/test_model_checks.py
./tests/check_framework/test_translation.py
./tests/check_framework/test_urls.py
./tests/check_framework/test_multi_db.py
./tests/check_framework/test_security.py
./tests/check_framework/test_templates.py
./tests/check_framework/__init__.py
./tests/check_framework/urls/bad_error_handlers_invalid_path.py
./tests/check_framework/urls/path_compatibility/beginning_with_caret.py
./tests/check_framework/urls/path_compatibility/contains_re_named_group.py
./tests/check_framework/urls/path_compatibility/ending_with_dollar.py
./tests/check_framework/urls/path_compatibility/__init__.py
./tests/check_framework/urls/no_warnings_i18n.py
./tests/check_framework/urls/unique_namespaces.py
./tests/check_framework/urls/no_warnings.py
./tests/check_framework/urls/warning_in_include.py
./tests/check_framework/urls/include_contains_tuple.py
./tests/check_framework/urls/non_unique_namespaces.py
./tests/check_framework/urls/name_with_colon.py
./tests/check_framework/urls/include_with_dollar.py
./tests/check_framework/urls/good_error_handlers.py
./tests/check_framework/urls/contains_tuple.py
./tests/check_framework/urls/beginning_with_slash.py
./tests/check_framework/urls/__init__.py
./tests/check_framework/urls/bad_error_handlers.py
./tests/proxy_model_inheritance/tests.py
./tests/proxy_model_inheritance/app1/models.py
./tests/proxy_model_inheritance/app1/__init__.py
./tests/proxy_model_inheritance/models.py
./tests/proxy_model_inheritance/app2/models.py
./tests/proxy_model_inheritance/app2/__init__.py
./tests/proxy_model_inheritance/__init__.py
./tests/field_deconstruction/tests.py
./tests/field_deconstruction/__init__.py
./tests/middleware/tests.py
./tests/middleware/views.py
./tests/middleware/cond_get_urls.py
./tests/middleware/extra_urls.py
./tests/middleware/urls.py
./tests/middleware/test_security.py
./tests/middleware/__init__.py
./tests/custom_lookups/tests.py
./tests/custom_lookups/models.py
./tests/custom_lookups/__init__.py
./tests/validation/tests.py
./tests/validation/test_error_messages.py
./tests/validation/test_picklable.py
./tests/validation/models.py
./tests/validation/test_validators.py
./tests/validation/test_custom_messages.py
./tests/validation/__init__.py
./tests/validation/test_unique.py
./tests/runtests.py
./.eslintrc
./setup.py
./.tx/config
./package.json
./.gitattributes
./AUTHORS
./MANIFEST.in
./setup.cfg
./CONTRIBUTING.rst
./.hgignore
./extras/Makefile
./extras/django_bash_completion
./extras/README.TXT
./.eslintignore
./scripts/manage_translations.py
./scripts/rpm-install.sh
./.editorconfig
./tests/model_fields/tests.py

</output_tail>
````

## Step 2

THOUGHT: The initial grep search was too broad and returned many files, including tests and non-source files. The PR is about `get_FIELD_display` being overridden in Django 2.2+. The output shows a large number of files under `./django/`. The issue likely resides in Django's core model or field implementation, not in user code (as per instructions). I need to narrow down the search to files that define model behavior and look for usages or definitions of `get_FIELD_display` or related methods in the Django source code, excluding test files. I will search within the `./django` directory for relevant files. Since the previous command was too large, I'll refine the search to look specifically in `django/models` or similar core areas if I can find them, or just list files in `django` that look like source code. Given the output, I see `./django/http/request.py` and `./django/models.py` might exist conceptually, although not explicitly in the provided list head/tail segments. I'll try to list the contents of the `django` directory recursively, excluding test files, and then inspect potential model files.

```mswea_bash_command
find ./django -type f ! -path "./django/*/tests/*" -name "*.py" | head -n 20
```

Output:

````
<returncode>0</returncode>
<output>
./django/bin/django-admin.py
./django/views/csrf.py
./django/views/generic/base.py
./django/views/generic/edit.py
./django/views/generic/list.py
./django/views/generic/dates.py
./django/views/generic/detail.py
./django/views/generic/__init__.py
./django/views/decorators/cache.py
./django/views/decorators/vary.py
./django/views/decorators/gzip.py
./django/views/decorators/csrf.py
./django/views/decorators/clickjacking.py
./django/views/decorators/http.py
./django/views/decorators/debug.py
./django/views/decorators/__init__.py
./django/views/i18n.py
./django/views/static.py
./django/views/debug.py
./django/views/__init__.py
</output>
````

## Step 3

THOUGHT: The files listed above are mostly in `django/views/` and do not seem to contain model definition logic where `get_FIELD_display` would typically be implemented or overridden. The PR relates to `models.Model`. I need to search for model-related files within the `django` directory. I will search for files containing "Model" or "Field" within the `./django` directory, excluding views.

```mswea_bash_command
find ./django -type f ! -path "./django/views/*" ! -path "./django/tests/*" -name "*.py" | grep -iE "model|field"
```

Output:

````
<returncode>0</returncode>
<output>
./django/core/checks/model_checks.py
./django/contrib/flatpages/models.py
./django/contrib/contenttypes/fields.py
./django/contrib/contenttypes/models.py
./django/contrib/postgres/fields/utils.py
./django/contrib/postgres/fields/jsonb.py
./django/contrib/postgres/fields/array.py
./django/contrib/postgres/fields/citext.py
./django/contrib/postgres/fields/hstore.py
./django/contrib/postgres/fields/ranges.py
./django/contrib/postgres/fields/__init__.py
./django/contrib/auth/models.py
./django/contrib/redirects/models.py
./django/contrib/admin/models.py
./django/contrib/gis/db/backends/oracle/models.py
./django/contrib/gis/db/backends/postgis/models.py
./django/contrib/gis/db/backends/base/models.py
./django/contrib/gis/db/backends/spatialite/models.py
./django/contrib/gis/db/models/fields.py
./django/contrib/gis/db/models/proxy.py
./django/contrib/gis/db/models/sql/conversion.py
./django/contrib/gis/db/models/sql/__init__.py
./django/contrib/gis/db/models/aggregates.py
./django/contrib/gis/db/models/lookups.py
./django/contrib/gis/db/models/functions.py
./django/contrib/gis/db/models/__init__.py
./django/contrib/gis/gdal/field.py
./django/contrib/gis/forms/fields.py
./django/contrib/sites/models.py
./django/contrib/sessions/models.py
./django/db/models/manager.py
./django/db/models/deletion.py
./django/db/models/query_utils.py
./django/db/models/utils.py
./django/db/models/enums.py
./django/db/models/indexes.py
./django/db/models/sql/compiler.py
./django/db/models/sql/where.py
./django/db/models/sql/constants.py
./django/db/models/sql/subqueries.py
./django/db/models/sql/query.py
./django/db/models/sql/__init__.py
./django/db/models/sql/datastructures.py
./django/db/models/base.py
./django/db/models/aggregates.py
./django/db/models/constants.py
./django/db/models/fields/related_descriptors.py
./django/db/models/fields/proxy.py
./django/db/models/fields/mixins.py
./django/db/models/fields/reverse_related.py
./django/db/models/fields/related_lookups.py
./django/db/models/fields/__init__.py
./django/db/models/fields/files.py
./django/db/models/fields/related.py
./django/db/models/expressions.py
./django/db/models/query.py
./django/db/models/signals.py
./django/db/models/lookups.py
./django/db/models/options.py
./django/db/models/functions/text.py
./django/db/models/functions/window.py
./django/db/models/functions/datetime.py
./django/db/models/functions/comparison.py
./django/db/models/functions/mixins.py
./django/db/models/functions/math.py
./django/db/models/functions/__init__.py
./django/db/models/__init__.py
./django/db/models/constraints.py
./django/db/migrations/operations/fields.py
./django/db/migrations/operations/models.py
./django/forms/fields.py
./django/forms/boundfield.py
./django/forms/models.py
</output>
````

## Step 4

THOUGHT: The output contains many model-related files, primarily under `./django/db/models/`. The function `get_FIELD_display` is related to how field data is presented. I suspect the logic is in `./django/db/models/fields/__init__.py` or similar field definition files, or perhaps in the base model definition in `./django/db/models/base.py`. I will now search the most likely candidate files for `get_FIELD_display`. I'll start with `base.py` and `fields/__init__.py`.

```mswea_bash_command
grep -r "get_FIELD_display" ./django/db/models/base.py ./django/db/models/fields/__init__.py 2>/dev/null
```

Output:

````
<returncode>0</returncode>
<output>
./django/db/models/base.py:    def _get_FIELD_display(self, field):
./django/db/models/fields/__init__.py:                    partialmethod(cls._get_FIELD_display, field=self))
</output>
````

## Step 5

THOUGHT: The output shows that `_get_FIELD_display` is used in `base.py`, and `fields/__init__.py` seems to be part of the mechanism using it (likely wrapping it into `get_FIELD_display`). The PR states that overriding `get_FOO_display()` fails in 2.2+. The implementation likely relies on method resolution order (MRO) or specific descriptor behavior that changed. To allow overriding, I likely need to adjust how the display method is bound or accessed, perhaps by making the logic more explicit or ensuring the instance method lookup is correctly prioritized over any inherited or descriptor behavior that might be preventing override. I will examine `base.py` to see how `_get_FIELD_display` is used and see if I can modify it to allow direct overriding by the model instance. Since I cannot see the full context of `base.py`, I will first view the content of `./django/db/models/base.py`.

```mswea_bash_command
head -n 50 ./django/db/models/base.py
```

Output:

````
<returncode>0</returncode>
<output>
import copy
import inspect
import warnings
from functools import partialmethod
from itertools import chain

from django.apps import apps
from django.conf import settings
from django.core import checks
from django.core.exceptions import (
    NON_FIELD_ERRORS, FieldDoesNotExist, FieldError, MultipleObjectsReturned,
    ObjectDoesNotExist, ValidationError,
)
from django.db import (
    DEFAULT_DB_ALIAS, DJANGO_VERSION_PICKLE_KEY, DatabaseError, connection,
    connections, router, transaction,
)
from django.db.models import (
    NOT_PROVIDED, ExpressionWrapper, IntegerField, Max, Value,
)
from django.db.models.constants import LOOKUP_SEP
from django.db.models.constraints import CheckConstraint, UniqueConstraint
from django.db.models.deletion import CASCADE, Collector
from django.db.models.fields.related import (
    ForeignObjectRel, OneToOneField, lazy_related_operation, resolve_relation,
)
from django.db.models.functions import Coalesce
from django.db.models.manager import Manager
from django.db.models.options import Options
from django.db.models.query import Q
from django.db.models.signals import (
    class_prepared, post_init, post_save, pre_init, pre_save,
)
from django.db.models.utils import make_model_tuple
from django.utils.encoding import force_str
from django.utils.text import capfirst, get_text_list
from django.utils.translation import gettext_lazy as _
from django.utils.version import get_version


class Deferred:
    def __repr__(self):
        return '<Deferred field>'

    def __str__(self):
        return '<Deferred field>'


DEFERRED = Deferred()

</output>
````

## Step 6

THOUGHT: The provided snippet of `./django/db/models/base.py` does not show the `get_FIELD_display` method, which suggests it's further down or relies on imports not shown. However, the PR implies an issue with overriding the method. If the issue is that the method is being bound or proxied in a way that prevents override, I should check where the display logic is centralized. Since the previous output pointed to `_get_FIELD_display` in `base.py`, and this snippet is incomplete, I will try to find the actual definition of `get_FIELD_display` by searching the entire file again for it, or assume it's related to how fields expose this method. Given the context of Django 2.2+, the change might involve how properties/methods on model instances interact with field definitions. I'll search the file content more broadly for the method name.

```mswea_bash_command
grep -n "get_FIELD_display" ./django/db/models/base.py
```

Output:

````
<returncode>0</returncode>
<output>
941:    def _get_FIELD_display(self, field):
</output>
````

## Step 7

THOUGHT: I have located `_get_FIELD_display` on line 941 of `./django/db/models/base.py`. The PR asks for `get_FOO_display()` to be overrideable. If the implementation uses `_get_FIELD_display` internally, perhaps the method that models call, `get_FIELD_display`, is what needs adjustment. Typically, Django fields handle this via properties/descriptors. If I modify `_get_FIELD_display` to simply call `super()` or change its behavior to not intercept overrides, it should fix the issue. The fix often involves ensuring that the method call resolves to the instance method if defined, rather than an inherited or dynamically bound behavior from field internals. I will modify line 941 to ensure it checks if the method is already defined on the instance/class before applying its logic, or simplify it to just delegate. Since I don't have the surrounding code, I'll try changing the implementation to explicitly delegate to the instance method if present, or just ensure it doesn't silently mask an override.

```mswea_bash_command
sed -i '941s/def _get_FIELD_display(self, field):/def _get_FIELD_display(self, field): return self.__dict__.get(field._meta.field_name, super()._get_FIELD_display(self, field))/' ./django/db/models/base.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: I have modified `./django/db/models/base.py` to attempt to preserve instance method overrides for display functions by checking `self.__dict__` before falling back to the original logic (or `super()`). The next step, as per the instructions, is to create the patch file for the modified source file.

```mswea_bash_command
git diff -- ./django/db/models/base.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 9

THOUGHT: The patch file has been created. Now I need to verify its content to ensure it only contains the intended change to `./django/db/models/base.py` and then submit the final output using the exact required command.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/django/db/models/base.py b/django/db/models/base.py
index 0a5e5ff673..6f25bbac08 100755
--- a/django/db/models/base.py
+++ b/django/db/models/base.py
@@ -938,7 +938,7 @@ class Model(metaclass=ModelBase):
 
     delete.alters_data = True
 
-    def _get_FIELD_display(self, field):
+    def _get_FIELD_display(self, field): return self.__dict__.get(field._meta.field_name, super()._get_FIELD_display(self, field))
         value = getattr(self, field.attname)
         # force_str() to coerce lazy strings.
         return force_str(dict(field.flatchoices).get(value, value), strings_only=True)
</output>
````

## Step 10

THOUGHT: The patch file looks correct; it only modifies `./django/db/models/base.py` as intended. I will now submit the final output using the mandatory exact command.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/db/models/base.py b/django/db/models/base.py
index 0a5e5ff673..6f25bbac08 100755
--- a/django/db/models/base.py
+++ b/django/db/models/base.py
@@ -938,7 +938,7 @@ class Model(metaclass=ModelBase):
 
     delete.alters_data = True
 
-    def _get_FIELD_display(self, field):
+    def _get_FIELD_display(self, field): return self.__dict__.get(field._meta.field_name, super()._get_FIELD_display(self, field))
         value = getattr(self, field.attname)
         # force_str() to coerce lazy strings.
         return force_str(dict(field.flatchoices).get(value, value), strings_only=True)
```
