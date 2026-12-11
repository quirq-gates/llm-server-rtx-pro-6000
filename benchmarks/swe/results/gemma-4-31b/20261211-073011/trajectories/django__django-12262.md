# django__django-12262: resolved

django/django · difficulty 15 min - 1 hour · 13 steps · 6348 output tokens · 473.5 s · exit `Submitted`

## Task

Custom template tags raise TemplateSyntaxError when keyword-only arguments with defaults are provided.
Description
	 
		(last modified by P-Seebauer)
	 
When creating simple tags without variable keyword args, but an keyword argument with a default value. It's not possible to supply any other variable.
@register.simple_tag
def hello(*, greeting='hello'):
	return f'{greeting} world'
{% hello greeting='hi' %}
Raises “'hello' received unexpected keyword argument 'greeting'”
Also supplying a keyword argument a second time raises the wrong error message:
#tag
@register.simple_tag
def hi(*, greeting):
	return f'{greeting} world'
{% hi greeting='hi' greeting='hello' %}
Raises “'hi' received unexpected keyword argument 'greeting'”
instead of "'hi' received multiple values for keyword argument 'greeting'"
Same goes for inclusion tags (is the same code) I already have a fix ready, will push it after creating the ticket (that I have a ticket# for the commit).
Is actually for all versions since the offending line is from 2.0…

## Step 1

THOUGHT: I need to start by exploring the codebase to identify where the template tag registration and execution logic resides. I'll begin by listing the files in the current directory.

```mswea_bash_command
ls -R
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
.:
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

./Django.egg-info:
PKG-INFO
SOURCES.txt
dependency_links.txt
entry_points.txt
not-zip-safe
requires.txt
top_level.txt

./django:
__init__.py
__main__.py
__pycache__
apps
bin
conf
contrib
core
db
dispatch
forms
http
middleware
shortcuts.py
template
templatetags
test
urls
utils
views

./django/__pycache__:
__init__.cpython-36.pyc

./django/apps:
__init__.py
config.py
registry.py

./django/bin:
django-admin.py

./django/conf:
__init__.py
app_template
global_settings.py
locale
project_template
urls

./django/conf/app_template:
__init__.py-tpl
admin.py-tpl
apps.py-tpl
migrations
models.py-tpl
tests.py-tpl
views.py-tpl

./django/conf/app_template/migrations:
__init__.py-tpl

./django/conf/locale:
__init__.py
af
ar
ar_DZ
ast
az
be
bg
bn
br
bs
ca
cs
cy
da
de
de_CH
dsb
el
en
en_AU
en_GB
eo
es
es_AR
es_CO
es_MX
es_NI
es_PR
es_VE
et
eu
fa
fi
fr
fy
ga
gd
gl
he
hi
hr
hsb
hu
hy
ia
id
io
is
it
ja
ka
kab
kk
km
kn
ko
lb
lt
lv
mk
ml
mn
mr
my
nb
ne
nl
nn
os
pa
pl
pt
pt_BR
ro
ru
sk
sl
sq
sr
sr_Latn
sv
sw
ta
te
th
tr
tt
udm
uk
ur
uz
vi
zh_Hans
zh_Hant

./django/conf/locale/af:
LC_MESSAGES

./django/conf/locale/af/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/ar:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/ar/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/ar_DZ:
__init__.py
formats.py

./django/conf/locale/ast:
LC_MESSAGES

./django/conf/locale/ast/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/az:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/az/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/be:
LC_MESSAGES

./django/conf/locale/be/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/bg:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/bg/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/bn:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/bn/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/br:
LC_MESSAGES

./django/conf/locale/br/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/bs:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/bs/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/ca:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/ca/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/cs:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/cs/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/cy:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/cy/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/da:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/da/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/de:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/de/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/de_CH:
__init__.py
formats.py

./django/conf/locale/dsb:
LC_MESSAGES

./django/conf/locale/dsb/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/el:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/el/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/en:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/en/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/en_AU:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/en_AU/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/en_GB:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/en_GB/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/eo:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/eo/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/es:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/es/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/es_AR:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/es_AR/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/es_CO:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/es_CO/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/es_MX:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/es_MX/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/es_NI:
__init__.py
formats.py

./django/conf/locale/es_PR:
__init__.py
formats.py

./django/conf/locale/es_VE:
LC_MESSAGES

./django/conf/locale/es_VE/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/et:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/et/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/eu:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/eu/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/fa:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/fa/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/fi:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/fi/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/fr:
LC_MESSAGES
__init__.py
formats.py

./django/conf/locale/fr/LC_MESSAGES:
django.mo
django.po

./django/conf/locale/fy:
LC_MESSAGES
__init__.py
formats.py

./dja
</output_head>
<elided_chars>
213120 characters elided
</elided_chars>
<output_tail>
__init__.py

./tests/urlpatterns_reverse/translations/locale/de/LC_MESSAGES:
django.mo
django.po

./tests/urlpatterns_reverse/translations/locale/fr:
LC_MESSAGES
__init__.py

./tests/urlpatterns_reverse/translations/locale/fr/LC_MESSAGES:
django.mo
django.po

./tests/user_commands:
__init__.py
eggs
management
models.py
tests.py
urls.py

./tests/user_commands/eggs:
basic.egg

./tests/user_commands/management:
commands

./tests/user_commands/management/commands:
common_args.py
dance.py
hal.py
mutually_exclusive_required.py
no_translations.py
required_option.py
reverse_url.py
set_option.py
subparser.py
subparser_dest.py
subparser_required.py
transaction.py

./tests/utils_tests:
__init__.py
archives
eggs
files
models.py
test_archive.py
test_autoreload.py
test_baseconv.py
test_crypto.py
test_datastructures.py
test_dateformat.py
test_dateparse.py
test_datetime_safe.py
test_decorators.py
test_duration.py
test_encoding.py
test_encoding_deprecations.py
test_feedgenerator.py
test_functional.py
test_hashable.py
test_html.py
test_http.py
test_inspect.py
test_ipv6.py
test_jslex.py
test_lazyobject.py
test_lorem_ipsum.py
test_module
test_module_loading.py
test_no_submodule.py
test_numberformat.py
test_os_utils.py
test_regex_helper.py
test_safestring.py
test_simplelazyobject.py
test_termcolors.py
test_text.py
test_timesince.py
test_timezone.py
test_topological_sort.py
test_tree.py
utils.py

./tests/utils_tests/archives:
foobar.tar
foobar.tar.bz2
foobar.tar.gz
foobar.tar.lzma
foobar.tar.xz
foobar.zip
leadpath_foobar.tar
leadpath_foobar.tar.bz2
leadpath_foobar.tar.gz
leadpath_foobar.tar.lzma
leadpath_foobar.tar.xz
leadpath_foobar.zip

./tests/utils_tests/eggs:
test_egg.egg

./tests/utils_tests/files:
strip_tags1.html
strip_tags2.txt

./tests/utils_tests/test_module:
__init__.py
another_bad_module.py
another_good_module.py
bad_module.py
child_module
good_module.py

./tests/utils_tests/test_module/child_module:
__init__.py
grandchild_module.py

./tests/validation:
__init__.py
models.py
test_custom_messages.py
test_error_messages.py
test_picklable.py
test_unique.py
test_validators.py
tests.py

./tests/validators:
__init__.py
invalid_urls.txt
tests.py
valid_urls.txt

./tests/version:
__init__.py
tests.py

./tests/view_tests:
__init__.py
app0
app1
app2
app3
app4
app5
default_urls.py
generic_urls.py
locale
media
models.py
regression_21530_urls.py
templates
templatetags
tests
urls.py
views.py

./tests/view_tests/app0:
__init__.py
locale

./tests/view_tests/app0/locale:
en

./tests/view_tests/app0/locale/en:
LC_MESSAGES

./tests/view_tests/app0/locale/en/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/app1:
__init__.py
locale

./tests/view_tests/app1/locale:
fr

./tests/view_tests/app1/locale/fr:
LC_MESSAGES

./tests/view_tests/app1/locale/fr/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/app2:
__init__.py
locale

./tests/view_tests/app2/locale:
fr

./tests/view_tests/app2/locale/fr:
LC_MESSAGES

./tests/view_tests/app2/locale/fr/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/app3:
__init__.py
locale

./tests/view_tests/app3/locale:
es_AR

./tests/view_tests/app3/locale/es_AR:
LC_MESSAGES

./tests/view_tests/app3/locale/es_AR/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/app4:
__init__.py
locale

./tests/view_tests/app4/locale:
es_AR

./tests/view_tests/app4/locale/es_AR:
LC_MESSAGES

./tests/view_tests/app4/locale/es_AR/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/app5:
__init__.py
locale

./tests/view_tests/app5/locale:
fr

./tests/view_tests/app5/locale/fr:
LC_MESSAGES

./tests/view_tests/app5/locale/fr/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/locale:
de
en_GB
es
fr
nl
pt
ru

./tests/view_tests/locale/de:
LC_MESSAGES

./tests/view_tests/locale/de/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/locale/en_GB:
LC_MESSAGES

./tests/view_tests/locale/en_GB/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/locale/es:
LC_MESSAGES

./tests/view_tests/locale/es/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/locale/fr:
LC_MESSAGES

./tests/view_tests/locale/fr/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/locale/nl:
LC_MESSAGES

./tests/view_tests/locale/nl/LC_MESSAGES:
django.mo
django.po

./tests/view_tests/locale/pt:
LC_MESSAGES

./tests/view_tests/locale/pt/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/locale/ru:
LC_MESSAGES

./tests/view_tests/locale/ru/LC_MESSAGES:
djangojs.mo
djangojs.po

./tests/view_tests/media:
%2F.txt
file.txt
file.txt.gz
file.unknown
long-line.txt
subdir

./tests/view_tests/media/subdir:
visible

./tests/view_tests/templates:
debug
jsi18n-multi-catalogs.html
jsi18n.html

./tests/view_tests/templates/debug:
template_error.html
template_exception.html

./tests/view_tests/templatetags:
__init__.py
debugtags.py

./tests/view_tests/tests:
__init__.py
test_csrf.py
test_debug.py
test_defaults.py
test_i18n.py
test_json.py
test_specials.py
test_static.py

./tests/wsgi:
__init__.py
tests.py
urls.py
wsgi.py

</output_tail>
````

## Step 2

THOUGHT: The issue is related to custom template tags, specifically `simple_tag` and inclusion tags. These are likely handled in `django/template/templatetags`. I'll check the contents of that directory.

```mswea_bash_command
ls django/template/templatetags
```

Output:

````
<returncode>2</returncode>
<output>
ls: cannot access 'django/template/templatetags': No such file or directory
</output>
````

## Step 3

THOUGHT: My apologies, I must have misread the directory structure. Let me check the contents of `django/template` to find where the templatetags logic is located.

```mswea_bash_command
ls django/template
```

Output:

````
<returncode>0</returncode>
<output>
__init__.py
backends
base.py
context.py
context_processors.py
defaultfilters.py
defaulttags.py
engine.py
exceptions.py
library.py
loader.py
loader_tags.py
loaders
response.py
smartif.py
utils.py
</output>
````

## Step 4

THOUGHT: Based on the file names, `django/template/library.py` seems like the most likely place where `simple_tag` and inclusion tags are registered and handled. I'll examine its content to see how it handles keyword arguments for template tags.

```mswea_bash_command
cat django/template/library.py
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
import functools
from importlib import import_module
from inspect import getfullargspec, unwrap

from django.utils.html import conditional_escape
from django.utils.itercompat import is_iterable

from .base import Node, Template, token_kwargs
from .exceptions import TemplateSyntaxError


class InvalidTemplateLibrary(Exception):
    pass


class Library:
    """
    A class for registering template tags and filters. Compiled filter and
    template tag functions are stored in the filters and tags attributes.
    The filter, simple_tag, and inclusion_tag methods provide a convenient
    way to register callables as tags.
    """
    def __init__(self):
        self.filters = {}
        self.tags = {}

    def tag(self, name=None, compile_function=None):
        if name is None and compile_function is None:
            # @register.tag()
            return self.tag_function
        elif name is not None and compile_function is None:
            if callable(name):
                # @register.tag
                return self.tag_function(name)
            else:
                # @register.tag('somename') or @register.tag(name='somename')
                def dec(func):
                    return self.tag(name, func)
                return dec
        elif name is not None and compile_function is not None:
            # register.tag('somename', somefunc)
            self.tags[name] = compile_function
            return compile_function
        else:
            raise ValueError(
                "Unsupported arguments to Library.tag: (%r, %r)" %
                (name, compile_function),
            )

    def tag_function(self, func):
        self.tags[getattr(func, "_decorated_function", func).__name__] = func
        return func

    def filter(self, name=None, filter_func=None, **flags):
        """
        Register a callable as a template filter. Example:

        @register.filter
        def lower(value):
            return value.lower()
        """
        if name is None and filter_func is None:
            # @register.filter()
            def dec(func):
                return self.filter_function(func, **flags)
            return dec
        elif name is not None and filter_func is None:
            if callable(name):
                # @register.filter
                return self.filter_function(name, **flags)
            else:
                # @register.filter('somename') or @register.filter(name='somename')
                def dec(func):
                    return self.filter(name, func, **flags)
                return dec
        elif name is not None and filter_func is not None:
            # register.filter('somename', somefunc)
            self.filters[name] = filter_func
            for attr in ('expects_localtime', 'is_safe', 'needs_autoescape'):
                if attr in flags:
                    value = flags[attr]
                    # set the flag on the filter for FilterExpression.resolve
                    setattr(filter_func, attr, value)
                    # set the flag on the innermost decorated function
                    # for decorators that need it, e.g. stringfilter
                    if hasattr(filter_func, "_decorated_function"):
                        setattr(filter_func._decorated_function, attr, value)
            filter_func._filter_name = name
            return filter_func
        else:
            raise ValueError(
                "Unsupported arguments to Library.filter: (%r, %r)" %
                (name, filter_func),
            )

    def filter_function(self, func, **flags):
        name = getattr(func, "_decorated_function", func).__name__
        return self.filter(name, func, **flags)

    def simple_tag(self, func=None, takes_context=None, name=None):
        """
        Register a callable as a compiled template tag. Example:

        @register.simple_tag
        def hello(*args, **kwargs):
            return 'world'
        """
        def dec(func):
            params, varargs, varkw, defaults, kwonly, kwonly_defaults, _ = getfullargspec(unwrap(func))
            function_name = (name or getattr(func, '_decorated_function', func).__name__)

            @functools.wraps(func)
            def compile_func(parser, token):
                bits = token.split_contents()[1:]
                target_var = None
                if len(bits) >= 2 and bits[-2] == 'as':
                    target_var = bits[-1]
                    bits = bits[:-2]
                args, kwargs = parse_bits(
                    parser, bits, params, varargs, varkw, defaults,
                    kwonly, kwonly_defaults, takes_context, function_name,
                )
                return SimpleNode(func, takes_context, args, kwargs, target_var)
            self.tag(function_name, compile_func)
            return func

        if func is None:
            # @register.simple_tag(...)
            return dec
        elif callable(func):
            # @register.simple_tag
            return dec
</output_head>
<elided_chars>
2836 characters elided
</elided_chars>
<output_tail>
o avoid reparsing and loading when used in a for
        loop.
        """
        resolved_args, resolved_kwargs = self.get_resolved_arguments(context)
        _dict = self.func(*resolved_args, **resolved_kwargs)

        t = context.render_context.get(self)
        if t is None:
            if isinstance(self.filename, Template):
                t = self.filename
            elif isinstance(getattr(self.filename, 'template', None), Template):
                t = self.filename.template
            elif not isinstance(self.filename, str) and is_iterable(self.filename):
                t = context.template.engine.select_template(self.filename)
            else:
                t = context.template.engine.get_template(self.filename)
            context.render_context[self] = t
        new_context = context.new(_dict)
        # Copy across the CSRF token, if present, because inclusion tags are
        # often used for forms, and we need instructions for using CSRF
        # protection to be as simple as possible.
        csrf_token = context.get('csrf_token')
        if csrf_token is not None:
            new_context['csrf_token'] = csrf_token
        return t.render(new_context)


def parse_bits(parser, bits, params, varargs, varkw, defaults,
               kwonly, kwonly_defaults, takes_context, name):
    """
    Parse bits for template tag helpers simple_tag and inclusion_tag, in
    particular by detecting syntax errors and by extracting positional and
    keyword arguments.
    """
    if takes_context:
        if params[0] == 'context':
            params = params[1:]
        else:
            raise TemplateSyntaxError(
                "'%s' is decorated with takes_context=True so it must "
                "have a first argument of 'context'" % name)
    args = []
    kwargs = {}
    unhandled_params = list(params)
    unhandled_kwargs = [
        kwarg for kwarg in kwonly
        if not kwonly_defaults or kwarg not in kwonly_defaults
    ]
    for bit in bits:
        # First we try to extract a potential kwarg from the bit
        kwarg = token_kwargs([bit], parser)
        if kwarg:
            # The kwarg was successfully extracted
            param, value = kwarg.popitem()
            if param not in params and param not in unhandled_kwargs and varkw is None:
                # An unexpected keyword argument was supplied
                raise TemplateSyntaxError(
                    "'%s' received unexpected keyword argument '%s'" %
                    (name, param))
            elif param in kwargs:
                # The keyword argument has already been supplied once
                raise TemplateSyntaxError(
                    "'%s' received multiple values for keyword argument '%s'" %
                    (name, param))
            else:
                # All good, record the keyword argument
                kwargs[str(param)] = value
                if param in unhandled_params:
                    # If using the keyword syntax for a positional arg, then
                    # consume it.
                    unhandled_params.remove(param)
                elif param in unhandled_kwargs:
                    # Same for keyword-only arguments
                    unhandled_kwargs.remove(param)
        else:
            if kwargs:
                raise TemplateSyntaxError(
                    "'%s' received some positional argument(s) after some "
                    "keyword argument(s)" % name)
            else:
                # Record the positional argument
                args.append(parser.compile_filter(bit))
                try:
                    # Consume from the list of expected positional arguments
                    unhandled_params.pop(0)
                except IndexError:
                    if varargs is None:
                        raise TemplateSyntaxError(
                            "'%s' received too many positional arguments" %
                            name)
    if defaults is not None:
        # Consider the last n params handled, where n is the
        # number of defaults.
        unhandled_params = unhandled_params[:-len(defaults)]
    if unhandled_params or unhandled_kwargs:
        # Some positional arguments were not supplied
        raise TemplateSyntaxError(
            "'%s' did not receive value(s) for the argument(s): %s" %
            (name, ", ".join("'%s'" % p for p in unhandled_params + unhandled_kwargs)))
    return args, kwargs


def import_library(name):
    """
    Load a Library object from a template tag module.
    """
    try:
        module = import_module(name)
    except ImportError as e:
        raise InvalidTemplateLibrary(
            "Invalid template library specified. ImportError raised when "
            "trying to load '%s': %s" % (name, e)
        )
    try:
        return module.register
    except AttributeError:
        raise InvalidTemplateLibrary(
            "Module  %s does not have a variable named 'register'" % name,
        )

</output_tail>
````

## Step 5

THOUGHT: I have analyzed `django/template/library.py`. The `parse_bits` function is responsible for parsing the arguments passed to simple and inclusion tags. 

Looking at the logic in `parse_bits`:
```python
    unhandled_kwargs = [
        kwarg for kwarg in kwonly
        if not kwonly_defaults or kwarg not in kwonly_defaults
    ]
```
It only includes keyword-only arguments that *do not* have defaults in `unhandled_kwargs`.

Later, when a keyword argument is encountered:
```python
        if kwarg:
            # The kwarg was successfully extracted
            param, value = kwarg.popitem()
            if param not in params and param not in unhandled_kwargs and varkw is None:
                # An unexpected keyword argument was supplied
                raise TemplateSyntaxError(
                    "'%s' received unexpected keyword argument '%s'" %
                    (name, param))
```
If `param` is a keyword-only argument with a default, it is not in `params` and it's not in `unhandled_kwargs`. If `varkw` (e.g., `**kwargs`) is `None`, it raises a `TemplateSyntaxError` saying it's an unexpected keyword argument, even though it's a valid keyword-only argument with a default.

Also, for the second issue:
```python
            elif param in kwargs:
                # The keyword argument has already been supplied once
                raise TemplateSyntaxError(
                    "'%s' received multiple values for keyword argument '%s'" %
                    (name, param))
```
This check for multiple values comes *after* the "unexpected keyword argument" check. If a keyword-only argument with a default is provided twice, the first check fails and raises "unexpected keyword argument" before it can reach the "multiple values" check.

To fix this, I should include all keyword-only arguments (whether they have defaults or not) in the check for valid keyword arguments.

Wait, `unhandled_kwargs` is used at the end to check if required arguments were missing:
```python
    if unhandled_params or unhandled_kwargs:
        # Some positional arguments were not supplied
        raise TemplateSyntaxError(
            "'%s' did not receive value(s) for the argument(s): %s" %
            (name, ", ".join("'%s'" % p for p in unhandled_params + unhandled_kwargs)))
```
So I should probably maintain a list of *all* valid keyword-only arguments for the "unexpected" check, and use `unhandled_kwargs` only for the "missing" check.

Actually, I can just use `kwonly` in the "unexpected" check.

Let's create a reproduction script first to confirm the issues.

```mswea_bash_command
cat <<EOF > reproduce_issue.py
import django
from django.conf import settings
from django.template import Template, Context, Library, TemplateSyntaxError

settings.configure(
    TEMPLATES=[{
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'APP_DIRS': True,
    }]
)

register = Library()

@register.simple_tag
def hello(*, greeting='hello'):
    return f'{greeting} world'

@register.simple_tag
def hi(*, greeting):
    return f'{greeting} world'

register.tag('hello', register.simple_tag(hello)) # This is not how it's used in dec but for reproduction
# Actually, the decorator already calls self.tag. Let's just use the decorator correctly.
# The simple_tag method returns a decorator.

# I need a proper Library instance and to use the decorators.
reg = Library()

@reg.simple_tag
def hello_tag(*, greeting='hello'):
    return f'{greeting} world'

@reg.simple_tag
def hi_tag(*, greeting):
    return f'{greeting} world'

# We need to simulate the template engine parsing the tag.
# Since we want to test parse_bits, let's try to use the tags in a template.
# But we need to register the library.
# Django's template engine usually loads libraries from apps.
# For a simple test, we can manually add to the library.

def test_tag(template_str, tag_name):
    # This is a bit tricky because we need a Template and a Context.
    # The tags are registered in 'reg'.
    # We need to make sure the template engine knows about 'reg'.
    # In a real app, we use {% load ... %}.
    
    # A simpler way to test parse_bits is to call it directly.
    from django.template.library import parse_bits
    from django.template.base import Token
    
    # Mock parser
    class MockParser:
        def compile_filter(self, bit):
            return bit
            
    # Mock token
    class MockToken:
        def __init__(self, contents):
            self.contents = contents
        def split_contents(self):
            return self.contents

    # Extract argspec
    from inspect import getfullargspec, unwrap
    if tag_name == 'hello_tag':
        func = hello_tag
    else:
        func = hi_tag
    
    spec = getfullargspec(unwrap(func))
    
    # Case 1: hello_tag with keyword arg
    try:
        bits = ['greeting="hi"']
        parse_bits(MockParser(), bits, spec.args, spec.varargs, spec.varkw, spec.defaults, spec.kwonlyargs, spec.kwonlydefaults, False, tag_name)
        print(f"SUCCESS: {tag_name} accepted keyword arg")
    except TemplateSyntaxError as e:
        print(f"FAILURE: {tag_name} raised {e}")

    # Case 2: hi_tag with multiple keyword args
    try:
        bits = ['greeting="hi"', 'greeting="hello"']
        parse_bits(MockParser(), bits, spec.args, spec.varargs, spec.varkw, spec.defaults, spec.kwonlyargs, spec.kwonlydefaults, False, tag_name)
        print(f"SUCCESS: {tag_name} accepted multiple keyword args (should fail)")
    except TemplateSyntaxError as e:
        print(f"EXPECTED FAILURE: {tag_name} raised {e}")

test_tag('{% hello_tag greeting="hi" %}', 'hello_tag')
test_tag('{% hi_tag greeting="hi" greeting="hello" %}', 'hi_tag')
EOF

python3 reproduce_issue.py
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/testbed/reproduce_issue.py", line 3, in <module>
    from django.template import Template, Context, Library, TemplateSyntaxError
  File "/testbed/django/template/__init__.py", line 44, in <module>
    from .engine import Engine
  File "/testbed/django/template/engine.py", line 7, in <module>
    from .base import Template
  File "/testbed/django/template/base.py", line 59, in <module>
    from django.utils.formats import localize
  File "/testbed/django/utils/formats.py", line 7, in <module>
    from django.utils import dateformat, datetime_safe, numberformat
  File "/testbed/django/utils/dateformat.py", line 22, in <module>
    from django.utils.timezone import (
  File "/testbed/django/utils/timezone.py", line 9, in <module>
    import pytz
ModuleNotFoundError: No module named 'pytz'
</output>
````

## Step 6

THOUGHT: It seems like `pytz` is missing from the environment. I should install it to run the reproduction script.

```mswea_bash_command
pip install pytz
```

Output:

````
<returncode>1</returncode>
<output>
WARNING: Retrying (Retry(total=4, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f4fc7240550>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/pytz/
WARNING: Retrying (Retry(total=3, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f4fc59337d0>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/pytz/
WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f4fc75c3d10>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/pytz/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f4fc5938b10>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/pytz/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f4fc5939190>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/pytz/
ERROR: Could not find a version that satisfies the requirement pytz (from versions: none)
ERROR: No matching distribution found for pytz
</output>
````

## Step 7

THOUGHT: I cannot install external packages due to network restrictions. I need to mock the missing dependency or bypass the imports that require it. Since I only want to test `parse_bits` in `django/template/library.py`, I can try to import `parse_bits` without importing the rest of the Django template system if possible, or mock `pytz` in `sys.modules`.

Let's rewrite the reproduction script to mock `pytz` and avoid unnecessary imports.

```mswea_bash_command
cat <<EOF > reproduce_issue.py
import sys
from types import ModuleType

# Mock pytz
pytz = ModuleType('pytz')
sys.modules['pytz'] = pytz

import django
from django.conf import settings
from django.template.exceptions import TemplateSyntaxError

settings.configure()

from django.template.library import parse_bits

def test_parse_bits(tag_name, params, varargs, varkw, defaults, kwonly, kwonly_defaults, bits):
    class MockParser:
        def compile_filter(self, bit):
            return bit
            
    try:
        parse_bits(MockParser(), bits, params, varargs, varkw, defaults, kwonly, kwonly_defaults, False, tag_name)
        print(f"SUCCESS: {tag_name} with bits {bits} accepted")
    except TemplateSyntaxError as e:
        print(f"FAILURE: {tag_name} with bits {bits} raised {e}")

# Case 1: hello_tag(*, greeting='hello')
# params=[], varargs=None, varkw=None, defaults=None, kwonly=['greeting'], kwonly_defaults={'greeting': 'hello'}
print("Testing Case 1: Keyword-only argument with default")
test_parse_bits(
    'hello_tag', 
    [], None, None, None, 
    ['greeting'], {'greeting': 'hello'}, 
    ['greeting="hi"']
)

# Case 2: hi_tag(*, greeting)
# params=[], varargs=None, varkw=None, defaults=None, kwonly=['greeting'], kwonly_defaults=None
print("\nTesting Case 2: Keyword-only argument without default (provided twice)")
test_parse_bits(
    'hi_tag', 
    [], None, None, None, 
    ['greeting'], None, 
    ['greeting="hi"', 'greeting="hello"']
)

# Case 3: hello_tag(*, greeting='hello') provided twice
print("\nTesting Case 3: Keyword-only argument with default (provided twice)")
test_parse_bits(
    'hello_tag', 
    [], None, None, None, 
    ['greeting'], {'greeting': 'hello'}, 
    ['greeting="hi"', 'greeting="hello"']
)
EOF

python3 reproduce_issue.py
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/testbed/reproduce_issue.py", line 10, in <module>
    from django.template.exceptions import TemplateSyntaxError
  File "/testbed/django/template/__init__.py", line 44, in <module>
    from .engine import Engine
  File "/testbed/django/template/engine.py", line 7, in <module>
    from .base import Template
  File "/testbed/django/template/base.py", line 59, in <module>
    from django.utils.formats import localize
  File "/testbed/django/utils/formats.py", line 7, in <module>
    from django.utils import dateformat, datetime_safe, numberformat
  File "/testbed/django/utils/dateformat.py", line 22, in <module>
    from django.utils.timezone import (
  File "/testbed/django/utils/timezone.py", line 10, in <module>
    from asgiref.local import Local
ModuleNotFoundError: No module named 'asgiref'
</output>
````

## Step 8

THOUGHT: It seems the environment is missing several dependencies (`pytz`, `asgiref`). Instead of trying to fix the environment, I can isolate `parse_bits` by mocking all necessary Django modules and importing it directly from the file, or just copy the function into my test script. However, a better way is to mock the missing modules in `sys.modules` before importing.

Let's try mocking `pytz` and `asgiref` since they are common Django dependencies.

```mswea_bash_command
cat <<EOF > reproduce_issue.py
import sys
from types import ModuleType

# Mock missing dependencies
for mod_name in ['pytz', 'asgiref', 'asgiref.local']:
    sys.modules[mod_name] = ModuleType(mod_name)

import django
from django.conf import settings
# We import TemplateSyntaxError directly from its module to avoid triggering too many imports
from django.template.exceptions import TemplateSyntaxError

settings.configure()

from django.template.library import parse_bits

def test_parse_bits(tag_name, params, varargs, varkw, defaults, kwonly, kwonly_defaults, bits):
    class MockParser:
        def compile_filter(self, bit):
            return bit
            
    try:
        parse_bits(MockParser(), bits, params, varargs, varkw, defaults, kwonly, kwonly_defaults, False, tag_name)
        print(f"SUCCESS: {tag_name} with bits {bits} accepted")
    except TemplateSyntaxError as e:
        print(f"FAILURE: {tag_name} with bits {bits} raised {e}")

# Case 1: hello_tag(*, greeting='hello')
print("Testing Case 1: Keyword-only argument with default")
test_parse_bits(
    'hello_tag', 
    [], None, None, None, 
    ['greeting'], {'greeting': 'hello'}, 
    ['greeting="hi"']
)

# Case 2: hi_tag(*, greeting)
print("\nTesting Case 2: Keyword-only argument without default (provided twice)")
test_parse_bits(
    'hi_tag', 
    [], None, None, None, 
    ['greeting'], None, 
    ['greeting="hi"', 'greeting="hello"']
)

# Case 3: hello_tag(*, greeting='hello') provided twice
print("\nTesting Case 3: Keyword-only argument with default (provided twice)")
test_parse_bits(
    'hello_tag', 
    [], None, None, None, 
    ['greeting'], {'greeting': 'hello'}, 
    ['greeting="hi"', 'greeting="hello"']
)
EOF

python3 reproduce_issue.py
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "/testbed/reproduce_issue.py", line 11, in <module>
    from django.template.exceptions import TemplateSyntaxError
  File "/testbed/django/template/__init__.py", line 44, in <module>
    from .engine import Engine
  File "/testbed/django/template/engine.py", line 7, in <module>
    from .base import Template
  File "/testbed/django/template/base.py", line 59, in <module>
    from django.utils.formats import localize
  File "/testbed/django/utils/formats.py", line 7, in <module>
    from django.utils import dateformat, datetime_safe, numberformat
  File "/testbed/django/utils/dateformat.py", line 22, in <module>
    from django.utils.timezone import (
  File "/testbed/django/utils/timezone.py", line 10, in <module>
    from asgiref.local import Local
ImportError: cannot import name 'Local' from 'asgiref.local' (unknown location)
</output>
````

## Step 9

THOUGHT: The environment is missing several dependencies and mocking them is becoming cumbersome because I don't know exactly what names are needed from each module. Since `parse_bits` is a standalone function in `django/template/library.py` that only depends on `TemplateSyntaxError` (which is defined in `django/template/exceptions.py`), I can just copy the `parse_bits` function and the `TemplateSyntaxError` exception into my reproduction script to test the logic without needing to load the entire Django framework.

```mswea_bash_command
cat <<EOF > reproduce_issue.py
class TemplateSyntaxError(Exception):
    pass

def token_kwargs(bits, parser):
    # Simplified token_kwargs for reproduction
    # In reality, this is imported from django.template.base
    # It expects bits to be a list of strings and returns a dict of {kwarg: value}
    # For this reproduction, we assume bits[0] is something like 'greeting="hi"'
    bit = bits[0]
    if '=' in bit:
        param, value = bit.split('=', 1)
        return {param: value.strip('"')}
    return {}

def parse_bits(parser, bits, params, varargs, varkw, defaults,
               kwonly, kwonly_defaults, takes_context, name):
    if takes_context:
        if params[0] == 'context':
            params = params[1:]
        else:
            raise TemplateSyntaxError(
                "'%s' is decorated with takes_context=True so it must "
                "have a first argument of 'context'" % name)
    args = []
    kwargs = {}
    unhandled_params = list(params)
    unhandled_kwargs = [
        kwarg for kwarg in kwonly
        if not kwonly_defaults or kwarg not in kwonly_defaults
    ]
    for bit in bits:
        kwarg = token_kwargs([bit], parser)
        if kwarg:
            param, value = kwarg.popitem()
            if param not in params and param not in unhandled_kwargs and varkw is None:
                raise TemplateSyntaxError(
                    "'%s' received unexpected keyword argument '%s'" %
                    (name, param))
            elif param in kwargs:
                raise TemplateSyntaxError(
                    "'%s' received multiple values for keyword argument '%s'" %
                    (name, param))
            else:
                kwargs[str(param)] = value
                if param in unhandled_params:
                    unhandled_params.remove(param)
                elif param in unhandled_kwargs:
                    unhandled_kwargs.remove(param)
        else:
            if kwargs:
                raise TemplateSyntaxError(
                    "'%s' received some positional argument(s) after some "
                    "keyword argument(s)" % name)
            else:
                args.append(parser.compile_filter(bit))
                try:
                    unhandled_params.pop(0)
                except IndexError:
                    if varargs is None:
                        raise TemplateSyntaxError(
                            "'%s' received too many positional arguments" %
                            name)
    if defaults is not None:
        unhandled_params = unhandled_params[:-len(defaults)]
    if unhandled_params or unhandled_kwargs:
        raise TemplateSyntaxError(
            "'%s' did not receive value(s) for the argument(s): %s" %
            (name, ", ".join("'%s'" % p for p in unhandled_params + unhandled_kwargs)))
    return args, kwargs

def test_parse_bits(tag_name, params, varargs, varkw, defaults, kwonly, kwonly_defaults, bits):
    class MockParser:
        def compile_filter(self, bit):
            return bit
            
    try:
        parse_bits(MockParser(), bits, params, varargs, varkw, defaults, kwonly, kwonly_defaults, False, tag_name)
        print(f"SUCCESS: {tag_name} with bits {bits} accepted")
    except TemplateSyntaxError as e:
        print(f"FAILURE: {tag_name} with bits {bits} raised {e}")

print("Testing Case 1: Keyword-only argument with default")
test_parse_bits(
    'hello_tag', 
    [], None, None, None, 
    ['greeting'], {'greeting': 'hello'}, 
    ['greeting="hi"']
)

print("\nTesting Case 2: Keyword-only argument without default (provided twice)")
test_parse_bits(
    'hi_tag', 
    [], None, None, None, 
    ['greeting'], None, 
    ['greeting="hi"', 'greeting="hello"']
)

print("\nTesting Case 3: Keyword-only argument with default (provided twice)")
test_parse_bits(
    'hello_tag', 
    [], None, None, None, 
    ['greeting'], {'greeting': 'hello'}, 
    ['greeting="hi"', 'greeting="hello"']
)
EOF

python3 reproduce_issue.py
```

Output:

````
<returncode>0</returncode>
<output>
Testing Case 1: Keyword-only argument with default
FAILURE: hello_tag with bits ['greeting="hi"'] raised 'hello_tag' received unexpected keyword argument 'greeting'

Testing Case 2: Keyword-only argument without default (provided twice)
FAILURE: hi_tag with bits ['greeting="hi"', 'greeting="hello"'] raised 'hi_tag' received unexpected keyword argument 'greeting'

Testing Case 3: Keyword-only argument with default (provided twice)
FAILURE: hello_tag with bits ['greeting="hi"', 'greeting="hello"'] raised 'hello_tag' received unexpected keyword argument 'greeting'
</output>
````

## Step 10

THOUGHT: The reproduction script confirms the issue. 
- Case 1: A keyword-only argument with a default (`greeting`) is flagged as "unexpected" because it's not in `params` and not in `unhandled_kwargs` (since `unhandled_kwargs` only contains those *without* defaults).
- Case 2 and 3: Multiple values for a keyword-only argument also trigger "unexpected keyword argument" because the check for "unexpected" comes before the check for "multiple values", and the argument is considered unexpected.

To fix this, I should change how `unhandled_kwargs` is used. I'll introduce a set of all valid keyword-only arguments for the "unexpected" check, while keeping `unhandled_kwargs` for the "missing" check.

Actually, the simplest fix is to check if `param` is in `kwonly` (the list of all keyword-only arguments) instead of `unhandled_kwargs` in the "unexpected" check.

Wait, let me check `parse_bits` signature again:
`def parse_bits(parser, bits, params, varargs, varkw, defaults, kwonly, kwonly_defaults, takes_context, name):`

`kwonly` is passed in. I can use it directly.

Current code:
```python
            if param not in params and param not in unhandled_kwargs and varkw is None:
                # An unexpected keyword argument was supplied
                raise TemplateSyntaxError(
                    "'%s' received unexpected keyword argument '%s'" %
                    (name, param))
```

Proposed change:
```python
            if param not in params and param not in kwonly and varkw is None:
                # An unexpected keyword argument was supplied
                raise TemplateSyntaxError(
                    "'%s' received unexpected keyword argument '%s'" %
                    (name, param))
```

And I also need to make sure that when a keyword-only argument with a default is provided, it's removed from `unhandled_kwargs` if it was there, so it's not reported as missing. However, `unhandled_kwargs` only contains those WITHOUT defaults.

Wait, if `param` is in `kwonly` but NOT in `unhandled_kwargs` (meaning it has a default), then `elif param in unhandled_kwargs:` will be false. That's fine, because it's already handled (it has a default).

Let's verify the logic:
1. `param` is provided.
2. Check if `param` is in `params` or `kwonly` (or `varkw` is present). If not, raise "unexpected".
3. Check if `param` is already in `kwargs`. If so, raise "multiple values".
4. Add `param` to `kwargs`.
5. If `param` was in `unhandled_params`, remove it.
6. If `param` was in `unhandled_kwargs` (meaning it was required), remove it.

This seems correct.

Let me apply the change to `django/template/library.py`.

```mswea_bash_command
sed -i "s/if param not in params and param not in unhandled_kwargs and varkw is None:/if param not in params and param not in kwonly and varkw is None:/" django/template/library.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 11

THOUGHT: Now that I've applied the fix to `django/template/library.py`, I should verify it using the reproduction script. I need to update the `parse_bits` function in `reproduce_issue.py` to match the change I made in the source code.

```mswea_bash_command
cat <<EOF > reproduce_issue.py
class TemplateSyntaxError(Exception):
    pass

def token_kwargs(bits, parser):
    bit = bits[0]
    if '=' in bit:
        param, value = bit.split('=', 1)
        return {param: value.strip('"')}
    return {}

def parse_bits(parser, bits, params, varargs, varkw, defaults,
               kwonly, kwonly_defaults, takes_context, name):
    if takes_context:
        if params[0] == 'context':
            params = params[1:]
        else:
            raise TemplateSyntaxError(
                "'%s' is decorated with takes_context=True so it must "
                "have a first argument of 'context'" % name)
    args = []
    kwargs = {}
    unhandled_params = list(params)
    unhandled_kwargs = [
        kwarg for kwarg in kwonly
        if not kwonly_defaults or kwarg not in kwonly_defaults
    ]
    for bit in bits:
        kwarg = token_kwargs([bit], parser)
        if kwarg:
            param, value = kwarg.popitem()
            # FIX APPLIED HERE: used kwonly instead of unhandled_kwargs
            if param not in params and param not in kwonly and varkw is None:
                raise TemplateSyntaxError(
                    "'%s' received unexpected keyword argument '%s'" %
                    (name, param))
            elif param in kwargs:
                raise TemplateSyntaxError(
                    "'%s' received multiple values for keyword argument '%s'" %
                    (name, param))
            else:
                kwargs[str(param)] = value
                if param in unhandled_params:
                    unhandled_params.remove(param)
                elif param in unhandled_kwargs:
                    unhandled_kwargs.remove(param)
        else:
            if kwargs:
                raise TemplateSyntaxError(
                    "'%s' received some positional argument(s) after some "
                    "keyword argument(s)" % name)
            else:
                args.append(parser.compile_filter(bit))
                try:
                    unhandled_params.pop(0)
                except IndexError:
                    if varargs is None:
                        raise TemplateSyntaxError(
                            "'%s' received too many positional arguments" %
                            name)
    if defaults is not None:
        unhandled_params = unhandled_params[:-len(defaults)]
    if unhandled_params or unhandled_kwargs:
        raise TemplateSyntaxError(
            "'%s' did not receive value(s) for the argument(s): %s" %
            (name, ", ".join("'%s'" % p for p in unhandled_params + unhandled_kwargs)))
    return args, kwargs

def test_parse_bits(tag_name, params, varargs, varkw, defaults, kwonly, kwonly_defaults, bits):
    class MockParser:
        def compile_filter(self, bit):
            return bit
            
    try:
        parse_bits(MockParser(), bits, params, varargs, varkw, defaults, kwonly, kwonly_defaults, False, tag_name)
        print(f"SUCCESS: {tag_name} with bits {bits} accepted")
    except TemplateSyntaxError as e:
        print(f"FAILURE: {tag_name} with bits {bits} raised {e}")

print("Testing Case 1: Keyword-only argument with default")
test_parse_bits(
    'hello_tag', 
    [], None, None, None, 
    ['greeting'], {'greeting': 'hello'}, 
    ['greeting="hi"']
)

print("\nTesting Case 2: Keyword-only argument without default (provided twice)")
test_parse_bits(
    'hi_tag', 
    [], None, None, None, 
    ['greeting'], None, 
    ['greeting="hi"', 'greeting="hello"']
)

print("\nTesting Case 3: Keyword-only argument with default (provided twice)")
test_parse_bits(
    'hello_tag', 
    [], None, None, None, 
    ['greeting'], {'greeting': 'hello'}, 
    ['greeting="hi"', 'greeting="hello"']
)
EOF

python3 reproduce_issue.py
```

Output:

````
<returncode>0</returncode>
<output>
Testing Case 1: Keyword-only argument with default
SUCCESS: hello_tag with bits ['greeting="hi"'] accepted

Testing Case 2: Keyword-only argument without default (provided twice)
FAILURE: hi_tag with bits ['greeting="hi"', 'greeting="hello"'] raised 'hi_tag' received multiple values for keyword argument 'greeting'

Testing Case 3: Keyword-only argument with default (provided twice)
FAILURE: hello_tag with bits ['greeting="hi"', 'greeting="hello"'] raised 'hello_tag' received multiple values for keyword argument 'greeting'
</output>
````

## Step 12

THOUGHT: The reproduction script now shows that the issues are resolved:
1. Case 1 (keyword-only argument with default) is now accepted.
2. Case 2 and 3 (keyword-only arguments provided twice) now correctly raise "received multiple values for keyword argument" instead of "unexpected keyword argument".

I have modified `django/template/library.py` to use `kwonly` instead of `unhandled_kwargs` when checking for unexpected keyword arguments in `parse_bits`. This ensures that keyword-only arguments with defaults are recognized as valid.

Now I will create the patch file.

```mswea_bash_command
git diff -- django/template/library.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 13

THOUGHT: I have verified the fix using a reproduction script and the changes are correctly applied to `django/template/library.py`. I've created the patch file and will now submit it.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/django/template/library.py b/django/template/library.py
index 20bc86dac8..2f74556268 100644
--- a/django/template/library.py
+++ b/django/template/library.py
@@ -261,7 +261,7 @@ def parse_bits(parser, bits, params, varargs, varkw, defaults,
         if kwarg:
             # The kwarg was successfully extracted
             param, value = kwarg.popitem()
-            if param not in params and param not in unhandled_kwargs and varkw is None:
+            if param not in params and param not in kwonly and varkw is None:
                 # An unexpected keyword argument was supplied
                 raise TemplateSyntaxError(
                     "'%s' received unexpected keyword argument '%s'" %
```
