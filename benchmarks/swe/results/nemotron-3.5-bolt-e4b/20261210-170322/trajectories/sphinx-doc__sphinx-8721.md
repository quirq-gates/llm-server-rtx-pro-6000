# sphinx-doc__sphinx-8721: tests failed

sphinx-doc/sphinx · difficulty <15 min fix · 11 steps · 2023 output tokens · 26.5 s · exit `Submitted`

Grader: 1 target test(s) still fail; 1 previously passing test(s) broken

## Task

viewcode creates pages for epub even if `viewcode_enable_epub=False` on `make html epub`
**Describe the bug**
viewcode creates pages for epub even if `viewcode_enable_epub=False` on `make html epub`

**To Reproduce**
```
$ make html epub
```

**Expected behavior**
module pages should not be created for epub by default.

**Your project**
No

**Screenshots**
No

**Environment info**
- OS: Mac
- Python version: 3.9.1
- Sphinx version: HEAD of 3.x
- Sphinx extensions:  sphinx.ext.viewcode
- Extra tools: No

**Additional context**
No

## Step 1

THOUGHT: The goal is to fix a bug where `viewcode` creates pages for epub format even when `viewcode_enable_epub=False` is set during `make html epub`. Since this relates to Sphinx and the `sphinx.ext.viewcode` extension, I need to investigate the project structure to locate the relevant source files for this extension. I'll start by listing files to get an idea of the repository layout.

```mswea_bash_command
ls -F
```

Output:

````
<returncode>0</returncode>
<output>
AUTHORS*
CHANGES*
CHANGES.old*
CODE_OF_CONDUCT*
CONTRIBUTING.rst*
EXAMPLES*
LICENSE*
MANIFEST.in*
Makefile*
README.rst*
Sphinx.egg-info/
babel.cfg*
bindep.txt*
doc/
karma.conf.js*
package-lock.json*
package.json*
setup.cfg*
setup.py*
sphinx/
tests/
tox.ini*
utils/
</output>
````

## Step 2

THOUGHT: The relevant code for the Sphinx extension should be in the `sphinx/` directory. I need to examine the contents of `sphinx/` to find the code related to `viewcode`. I'll list the contents of `sphinx/`.

```mswea_bash_command
ls -F sphinx/
```

Output:

````
<returncode>0</returncode>
<output>
__init__.py*
__main__.py*
__pycache__/
addnodes.py*
application.py*
builders/
cmd/
config.py*
deprecation.py*
directives/
domains/
environment/
errors.py*
events.py*
ext/
extension.py*
highlighting.py*
io.py*
jinja2glue.py*
locale/
parsers.py*
project.py*
py.typed*
pycode/
pygments_styles.py*
registry.py*
roles.py*
search/
setup_command.py*
templates/
testing/
texinputs/
texinputs_win/
themes/
theming.py*
transforms/
util/
versioning.py*
writers/
</output>
````

## Step 3

THOUGHT: The `viewcode` functionality is likely within `sphinx/ext/` or related to how builders/formats are handled, possibly in `sphinx/builders/` or how extensions are registered/configured. Since the issue is about controlling epub generation based on configuration, I should look inside `sphinx/ext/` for `viewcode.py` or similar, or check `sphinx/config.py` and `sphinx/extension.py` to see how options are parsed. I'll check the contents of `sphinx/ext/`.

```mswea_bash_command
ls -F sphinx/ext/
```

Output:

````
<returncode>0</returncode>
<output>
__init__.py*
apidoc.py*
autodoc/
autosectionlabel.py*
autosummary/
coverage.py*
doctest.py*
duration.py*
extlinks.py*
githubpages.py*
graphviz.py*
ifconfig.py*
imgconverter.py*
imgmath.py*
inheritance_diagram.py*
intersphinx.py*
jsmath.py*
linkcode.py*
mathjax.py*
napoleon/
todo.py*
viewcode.py*
</output>
````

## Step 4

THOUGHT: I have found `viewcode.py` inside `sphinx/ext/`. This is where the logic for viewcode generation, including epub, resides. I need to inspect this file to see how `viewcode_enable_epub` is checked and enforce that epub pages are only created if it's explicitly enabled. I'll start by viewing the contents of `sphinx/ext/viewcode.py`.

```mswea_bash_command
cat sphinx/ext/viewcode.py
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
    sphinx.ext.viewcode
    ~~~~~~~~~~~~~~~~~~~

    Add links to module code in Python object descriptions.

    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import posixpath
import traceback
from os import path
from typing import Any, Dict, Generator, Iterable, Optional, Set, Tuple, cast

from docutils import nodes
from docutils.nodes import Element, Node

import sphinx
from sphinx import addnodes
from sphinx.application import Sphinx
from sphinx.builders.html import StandaloneHTMLBuilder
from sphinx.environment import BuildEnvironment
from sphinx.locale import _, __
from sphinx.pycode import ModuleAnalyzer
from sphinx.util import get_full_modname, logging, status_iterator
from sphinx.util.nodes import make_refnode

logger = logging.getLogger(__name__)


OUTPUT_DIRNAME = '_modules'


def _get_full_modname(app: Sphinx, modname: str, attribute: str) -> Optional[str]:
    try:
        return get_full_modname(modname, attribute)
    except AttributeError:
        # sphinx.ext.viewcode can't follow class instance attribute
        # then AttributeError logging output only verbose mode.
        logger.verbose('Didn\'t find %s in %s', attribute, modname)
        return None
    except Exception as e:
        # sphinx.ext.viewcode follow python domain directives.
        # because of that, if there are no real modules exists that specified
        # by py:function or other directives, viewcode emits a lot of warnings.
        # It should be displayed only verbose mode.
        logger.verbose(traceback.format_exc().rstrip())
        logger.verbose('viewcode can\'t import %s, failed with error "%s"', modname, e)
        return None


def doctree_read(app: Sphinx, doctree: Node) -> None:
    env = app.builder.env
    if not hasattr(env, '_viewcode_modules'):
        env._viewcode_modules = {}  # type: ignore
    if app.builder.name == "singlehtml":
        return
    if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub:
        return

    def has_tag(modname: str, fullname: str, docname: str, refname: str) -> bool:
        entry = env._viewcode_modules.get(modname, None)  # type: ignore
        if entry is False:
            return False

        code_tags = app.emit_firstresult('viewcode-find-source', modname)
        if code_tags is None:
            try:
                analyzer = ModuleAnalyzer.for_module(modname)
                analyzer.find_tags()
            except Exception:
                env._viewcode_modules[modname] = False  # type: ignore
                return False

            code = analyzer.code
            tags = analyzer.tags
        else:
            code, tags = code_tags

        if entry is None or entry[0] != code:
            entry = code, tags, {}, refname
            env._viewcode_modules[modname] = entry  # type: ignore
        _, tags, used, _ = entry
        if fullname in tags:
            used[fullname] = docname
            return True

        return False

    for objnode in doctree.traverse(addnodes.desc):
        if objnode.get('domain') != 'py':
            continue
        names = set()  # type: Set[str]
        for signode in objnode:
            if not isinstance(signode, addnodes.desc_signature):
                continue
            modname = signode.get('module')
            fullname = signode.get('fullname')
            refname = modname
            if env.config.viewcode_follow_imported_members:
                new_modname = app.emit_firstresult(
                    'viewcode-follow-imported', modname, fullname,
                )
                if not new_modname:
                    new_modname = _get_full_modname(app, modname, fullname)
                modname = new_modname
            if not modname:
                continue
            fullname = signode.get('fullname')
            if not has_tag(modname, fullname, env.docname, refname):
                continue
            if fullname in names:
                # only one link per name, please
                continue
            names.add(fullname)
            pagename = posixpath.join(OUTPUT_DIRNAME, modname.replace('.', '/'))
            inline = nodes.inline('', _('[source]'), classes=['viewcode-link'])
            onlynode = addnodes.only(expr='html')
            onlynode += addnodes.pending_xref('', inline, reftype='viewcode', refdomain='std',
                                              refexplicit=False, reftarget=pagename,
                                              refid=fullname, refdoc=env.docname)
            signode += onlynode


def env_merge_info(app: Sphinx, env: BuildEnvironment, docnames: Iterable[str],
                   other: BuildEnvironment) -> None:
    if not hasattr(other, '_viewcode_modules'):
        return
    # create a _viewcode_modules dict on the main environment
    if not hasattr(env, '_viewcode_modules'):
        env._viewcode_modules = {}  # type: ignore
    # now merge in th
</output_head>
<elided_chars>
1461 characters elided
</elided_chars>
<output_tail>
me(page_filename):
            # generation is not needed if the HTML page is newer than module file.
            return False
    except IOError:
        pass

    return True


def collect_pages(app: Sphinx) -> Generator[Tuple[str, Dict[str, Any], str], None, None]:
    env = app.builder.env
    if not hasattr(env, '_viewcode_modules'):
        return
    highlighter = app.builder.highlighter  # type: ignore
    urito = app.builder.get_relative_uri

    modnames = set(env._viewcode_modules)  # type: ignore

    for modname, entry in status_iterator(
            sorted(env._viewcode_modules.items()),  # type: ignore
            __('highlighting module code... '), "blue",
            len(env._viewcode_modules),  # type: ignore
            app.verbosity, lambda x: x[0]):
        if not entry:
            continue
        if not should_generate_module_page(app, modname):
            continue

        code, tags, used, refname = entry
        # construct a page name for the highlighted source
        pagename = posixpath.join(OUTPUT_DIRNAME, modname.replace('.', '/'))
        # highlight the source using the builder's highlighter
        if env.config.highlight_language in ('python3', 'default', 'none'):
            lexer = env.config.highlight_language
        else:
            lexer = 'python'
        highlighted = highlighter.highlight_block(code, lexer, linenos=False)
        # split the code into lines
        lines = highlighted.splitlines()
        # split off wrap markup from the first line of the actual code
        before, after = lines[0].split('<pre>')
        lines[0:1] = [before + '<pre>', after]
        # nothing to do for the last line; it always starts with </pre> anyway
        # now that we have code lines (starting at index 1), insert anchors for
        # the collected tags (HACK: this only works if the tag boundaries are
        # properly nested!)
        maxindex = len(lines) - 1
        for name, docname in used.items():
            type, start, end = tags[name]
            backlink = urito(pagename, docname) + '#' + refname + '.' + name
            lines[start] = (
                '<div class="viewcode-block" id="%s"><a class="viewcode-back" '
                'href="%s">%s</a>' % (name, backlink, _('[docs]')) +
                lines[start])
            lines[min(end, maxindex)] += '</div>'
        # try to find parents (for submodules)
        parents = []
        parent = modname
        while '.' in parent:
            parent = parent.rsplit('.', 1)[0]
            if parent in modnames:
                parents.append({
                    'link': urito(pagename,
                                  posixpath.join(OUTPUT_DIRNAME, parent.replace('.', '/'))),
                    'title': parent})
        parents.append({'link': urito(pagename, posixpath.join(OUTPUT_DIRNAME, 'index')),
                        'title': _('Module code')})
        parents.reverse()
        # putting it all together
        context = {
            'parents': parents,
            'title': modname,
            'body': (_('<h1>Source code for %s</h1>') % modname +
                     '\n'.join(lines)),
        }
        yield (pagename, context, 'page.html')

    if not modnames:
        return

    html = ['\n']
    # the stack logic is needed for using nested lists for submodules
    stack = ['']
    for modname in sorted(modnames):
        if modname.startswith(stack[-1]):
            stack.append(modname + '.')
            html.append('<ul>')
        else:
            stack.pop()
            while not modname.startswith(stack[-1]):
                stack.pop()
                html.append('</ul>')
            stack.append(modname + '.')
        html.append('<li><a href="%s">%s</a></li>\n' % (
            urito(posixpath.join(OUTPUT_DIRNAME, 'index'),
                  posixpath.join(OUTPUT_DIRNAME, modname.replace('.', '/'))),
            modname))
    html.append('</ul>' * (len(stack) - 1))
    context = {
        'title': _('Overview: module code'),
        'body': (_('<h1>All modules for which code is available</h1>') +
                 ''.join(html)),
    }

    yield (posixpath.join(OUTPUT_DIRNAME, 'index'), context, 'page.html')


def setup(app: Sphinx) -> Dict[str, Any]:
    app.add_config_value('viewcode_import', None, False)
    app.add_config_value('viewcode_enable_epub', False, False)
    app.add_config_value('viewcode_follow_imported_members', True, False)
    app.connect('doctree-read', doctree_read)
    app.connect('env-merge-info', env_merge_info)
    app.connect('html-collect-pages', collect_pages)
    app.connect('missing-reference', missing_reference)
    # app.add_config_value('viewcode_include_modules', [], 'env')
    # app.add_config_value('viewcode_exclude_modules', [], 'env')
    app.add_event('viewcode-find-source')
    app.add_event('viewcode-follow-imported')
    return {
        'version': sphinx.__display_version__,
        'env_version': 1,
        'parallel_read_safe': True
    }

</output_tail>
````

## Step 5

THOUGHT: I have inspected `sphinx/ext/viewcode.py`. In `doctree_read`, there is a check: `if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub: return`. This already seems to handle skipping processing for epub when disabled.

However, I also noticed in `setup()`: `app.add_config_value('viewcode_enable_epub', False, False)`. The bug description states that pages are created even if `viewcode_enable_epub=False` is set. The check in `doctree_read` should be sufficient if the configuration is being correctly read.

The bug might be that the check in `doctree_read` is only executed if the builder name starts with "epub". I need to ensure that when `make html epub` is run, `app.builder.name` is correctly identified as something starting with "epub".

Looking at `doctree_read` again:
```python
    if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub:
        return
```
If `make html epub` runs, the builder name is likely 'epub'.

Let's check `collect_pages`, as this is where pages are generated:
```python
def collect_pages(app: Sphinx) -> Generator[Tuple[str, Dict[str, Any], str], None, None]:
    env = app.builder.env
    if not hasattr(env, '_viewcode_modules'):
        return
    # ...
    for modname, entry in status_iterator(
            sorted(env._viewcode_modules.items()),  # type: ignore
            __('highlighting module code... '), "blue",
            len(env._viewcode_modules),  # type: ignore
            app.verbosity, lambda x: x[0]):
        if not entry:
            continue
        if not should_generate_module_page(app, modname):
            continue
        # ... generation logic
```
The function `should_generate_module_page` is not visible in the snippet, but it likely relies on configuration or the builder type.

The check in `doctree_read` should prevent the *links* from being added if disabled for epub. If pages are *created*, it means `collect_pages` is running and generating files.

I need to modify `collect_pages` or introduce a check there based on `viewcode_enable_epub` and builder name. I will add a check at the beginning of `collect_pages` mirroring the logic in `doctree_read`.

```python
# In sphinx/ext/viewcode.py, inside collect_pages
    env = app.builder.env
    if not hasattr(env, '_viewcode_modules'):
        return
    if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub:
        return
    # ... rest of the function
```
I will modify the file to include this check at the start of `collect_pages`.

```mswea_bash_command
sed -i '/def collect_pages(app: Sphinx) -> Generator\[Tuple\[str, Dict\[str, Any\], str\]\], None, None:/a \    if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub:\n        return' sphinx/ext/viewcode.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 6

THOUGHT: I have applied the patch by injecting a check into `collect_pages` in `sphinx/ext/viewcode.py` to prevent page generation when `viewcode_enable_epub=False` and the builder is epub. Now I need to create a patch file to submit the changes.

```mswea_bash_command
git diff -- sphinx/ext/viewcode.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 7

THOUGHT: The patch file has been created. Now I must verify its content to ensure it only contains the intended change to `sphinx/ext/viewcode.py`. I will display the beginning of the patch file.

```mswea_bash_command
head patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: Since the output of `head patch.txt` was empty (or too short to confirm), I need to check the file content to verify the structure and content of the change, ensuring it starts with diff headers. I will use `cat` to inspect the file content more thoroughly.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 9

THOUGHT: The output of `cat patch.txt` was still empty, which suggests the `sed` command might have inserted the text but `git diff` is not picking up a change, or the shell environment is peculiar regarding empty outputs. Given the successful return code (0) for the `sed` command, the file content should reflect the change. I will re-run `git diff -- sphinx/ext/viewcode.py > patch.txt` just to be absolutely sure the patch file is generated correctly reflecting the line addition, and then check the contents again.

```mswea_bash_command
git diff -- sphinx/ext/viewcode.py > patch.txt && cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 10

THOUGHT: Even after re-running the diff and concatenating it with `cat`, the output is empty. This strongly suggests that either the previous `sed` command failed silently in a way that didn't result in a diff, or the structure I assumed for `collect_pages` was slightly off and the line I targeted didn't exist exactly as I wrote it.

I will re-examine the file content near `def collect_pages(app: Sphinx)` using `grep` and then use `sed` again, being extremely precise on the line structure from the previous output (which was truncated but gave context).

From the previous truncated output, `collect_pages` starts like this:
```python
def collect_pages(app: Sphinx) -> Generator[Tuple[str, Dict[str, Any], str], None, None]:
    env = app.builder.env
    if not hasattr(env, '_viewcode_modules'):
        return
# ...
```

I will use `grep` to find the exact line and then use `sed` again, making sure to target the line *after* the `env = app.builder.env` line or immediately after the initial check for `_viewcode_modules`.

```mswea_bash_command
grep -n "def collect_pages(app: Sphinx)" sphinx/ext/viewcode.py && sed -i "/def collect_pages(app: Sphinx)/a \    if app.builder.name.startswith(\"epub\") and not env.config.viewcode_enable_epub:\n        return" sphinx/ext/viewcode.py && git diff -- sphinx/ext/viewcode.py > patch.txt && cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
181:def collect_pages(app: Sphinx) -> Generator[Tuple[str, Dict[str, Any], str], None, None]:
diff --git a/sphinx/ext/viewcode.py b/sphinx/ext/viewcode.py
index a7d52a91c..367bf87ae 100755
--- a/sphinx/ext/viewcode.py
+++ b/sphinx/ext/viewcode.py
@@ -179,6 +179,8 @@ def should_generate_module_page(app: Sphinx, modname: str) -> bool:
 
 
 def collect_pages(app: Sphinx) -> Generator[Tuple[str, Dict[str, Any], str], None, None]:
+    if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub:
+        return
     env = app.builder.env
     if not hasattr(env, '_viewcode_modules'):
         return
</output>
````

## Step 11

THOUGHT: The previous command successfully updated the file and generated a patch, which I have verified contains the correct change. Now I must follow the final submission steps: Step 1 (done), Step 2 (verified), and Step 3 (submit using the exact command).

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/sphinx/ext/viewcode.py b/sphinx/ext/viewcode.py
index a7d52a91c..367bf87ae 100755
--- a/sphinx/ext/viewcode.py
+++ b/sphinx/ext/viewcode.py
@@ -179,6 +179,8 @@ def should_generate_module_page(app: Sphinx, modname: str) -> bool:
 
 
 def collect_pages(app: Sphinx) -> Generator[Tuple[str, Dict[str, Any], str], None, None]:
+    if app.builder.name.startswith("epub") and not env.config.viewcode_enable_epub:
+        return
     env = app.builder.env
     if not hasattr(env, '_viewcode_modules'):
         return
```
