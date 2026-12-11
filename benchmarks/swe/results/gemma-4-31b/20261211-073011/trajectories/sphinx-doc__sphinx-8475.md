# sphinx-doc__sphinx-8475: resolved

sphinx-doc/sphinx · difficulty <15 min fix · 11 steps · 1508 output tokens · 212.1 s · exit `Submitted`

## Task

Extend linkchecker GET fallback logic to handle Too Many Redirects
Subject: linkcheck - fallback to GET requests when HEAD requests returns Too Many Redirects

### Feature or Bugfix

- Bugfix

### Purpose

Some websites will enter infinite redirect loops with HEAD requests. In this case, the GET fallback is ignored as the exception is of type `TooManyRedirects` and the link is reported as broken.
This extends the except clause to retry with a GET request for such scenarios.

### Detail

Classifying this as a bug fix as URLs like https://idr.openmicroscopy.org/webclient/?show=well-119093 used to pass the linkchecking prior to Sphinx 3.2.0 but are now failing as HEAD requests have been enforced (#7936).

/cc @mtbc @jburel @manics @joshmoore

## Step 1

THOUGHT: I need to identify the relevant files for the linkchecker logic in the Sphinx codebase. Based on the PR description, the issue relates to `TooManyRedirects` and a fallback from HEAD to GET requests. I will start by searching for "linkcheck" and "TooManyRedirects" or "HEAD" in the source code to find the relevant logic.

```mswea_bash_command
grep -rn "linkcheck" . | grep "py" | head -n 20
```

Output:

````
<returncode>0</returncode>
<output>
grep: ./.git/index: binary file matches
grep: ./.git/objects/pack/pack-4ca950db8e610ab6b233a0a56b78a5d984cf2d39.pack: binary file matches
./tests/test_build_linkcheck.py:2:    test_build_linkcheck
./tests/test_build_linkcheck.py:21:@pytest.mark.sphinx('linkcheck', testroot='linkcheck', freshenv=True)
./tests/test_build_linkcheck.py:42:@pytest.mark.sphinx('linkcheck', testroot='linkcheck', freshenv=True)
./tests/test_build_linkcheck.py:95:    'linkcheck', testroot='linkcheck', freshenv=True,
./tests/test_build_linkcheck.py:96:    confoverrides={'linkcheck_anchors_ignore': ["^!", "^top$"],
./tests/test_build_linkcheck.py:97:                   'linkcheck_ignore': [
./tests/test_build_linkcheck.py:114:@pytest.mark.sphinx('linkcheck', testroot='linkcheck-localserver-anchor', freshenv=True)
./tests/test_build_linkcheck.py:141:    'linkcheck', testroot='linkcheck-localserver', freshenv=True,
./tests/test_build_linkcheck.py:142:    confoverrides={'linkcheck_auth': [
./tests/test_build_linkcheck.py:156:    'linkcheck', testroot='linkcheck-localserver', freshenv=True,
./tests/test_build_linkcheck.py:157:    confoverrides={'linkcheck_auth': [(r'^$', ('user1', 'password'))]})
./tests/test_build_linkcheck.py:166:    'linkcheck', testroot='linkcheck-localserver', freshenv=True,
./tests/test_build_linkcheck.py:167:    confoverrides={'linkcheck_request_headers': {
./tests/test_build_linkcheck.py:175:def test_linkcheck_request_headers(app, capsys):
./tests/test_build_linkcheck.py:186:    'linkcheck', testroot='linkcheck-localserver', freshenv=True,
./tests/test_build_linkcheck.py:187:    confoverrides={'linkcheck_request_headers': {
./tests/test_build_linkcheck.py:191:def test_linkcheck_request_headers_no_slash(app, capsys):
./tests/test_build_linkcheck.py:202:    'linkcheck', testroot='linkcheck-localserver', freshenv=True,
./tests/test_build_linkcheck.py:203:    confoverrides={'linkcheck_request_headers': {
./tests/test_build_linkcheck.py:207:def test_linkcheck_request_headers_default(app, capsys):
grep: ./sphinx/locale/sq/LC_MESSAGES/sphinx.mo: binary file matches
</output>
````

## Step 2

THOUGHT: The previous grep search showed many test files, but I need the actual source code. I'll search for "linkcheck" within the `sphinx/` directory, specifically looking for where the HTTP requests are made. I'll also search for "TooManyRedirects" globally to see where that exception is handled.

```mswea_bash_command
grep -rn "TooManyRedirects" . && grep -rn "linkcheck" sphinx/ | grep "py" | head -n 20
```

Output:

````
<returncode>1</returncode>
<output>
</output>
````

## Step 3

THOUGHT: The previous search for `TooManyRedirects` returned nothing, which is strange if it's an exception being caught. It might be imported or referred to by a different name, or perhaps I should look for where `requests` is used in the context of link checking. Let me search for `requests` and `HEAD` in the `sphinx` directory to find the link checking logic.

```mswea_bash_command
grep -rn "requests" sphinx/ | grep "HEAD"
```

Output:

````
<returncode>0</returncode>
<output>
sphinx/builders/linkcheck.py:177:                        # don't like HEAD requests.
sphinx/util/requests.py:120:    """Sends a HEAD request like requests.head().
</output>
````

## Step 4

THOUGHT: `sphinx/builders/linkcheck.py` and `sphinx/util/requests.py` seem like the most relevant files. I'll start by examining `sphinx/builders/linkcheck.py` around line 177 to see how it handles HEAD requests and where the fallback to GET happens.

```mswea_bash_command
sed -n '150,220p' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
                    break
            else:
                auth_info = None

            # update request headers for the URL
            kwargs['headers'] = get_request_headers()

            try:
                if anchor and self.app.config.linkcheck_anchors:
                    # Read the whole document and see if #anchor exists
                    response = requests.get(req_url, stream=True, config=self.app.config,
                                            auth=auth_info, **kwargs)
                    response.raise_for_status()
                    found = check_anchor(response, unquote(anchor))

                    if not found:
                        raise Exception(__("Anchor '%s' not found") % anchor)
                else:
                    try:
                        # try a HEAD request first, which should be easier on
                        # the server and the network
                        response = requests.head(req_url, allow_redirects=True,
                                                 config=self.app.config, auth=auth_info,
                                                 **kwargs)
                        response.raise_for_status()
                    except HTTPError:
                        # retry with GET request if that fails, some servers
                        # don't like HEAD requests.
                        response = requests.get(req_url, stream=True, config=self.app.config,
                                                auth=auth_info, **kwargs)
                        response.raise_for_status()
            except HTTPError as err:
                if err.response.status_code == 401:
                    # We'll take "Unauthorized" as working.
                    return 'working', ' - unauthorized', 0
                elif err.response.status_code == 503:
                    # We'll take "Service Unavailable" as ignored.
                    return 'ignored', str(err), 0
                else:
                    return 'broken', str(err), 0
            except Exception as err:
                return 'broken', str(err), 0
            if response.url.rstrip('/') == req_url.rstrip('/'):
                return 'working', '', 0
            else:
                new_url = response.url
                if anchor:
                    new_url += '#' + anchor
                # history contains any redirects, get last
                if response.history:
                    code = response.history[-1].status_code
                    return 'redirected', new_url, code
                else:
                    return 'redirected', new_url, 0

        def check(docname: str) -> Tuple[str, str, int]:
            # check for various conditions without bothering the network
            if len(uri) == 0 or uri.startswith(('#', 'mailto:', 'tel:')):
                return 'unchecked', '', 0
            elif not uri.startswith(('http:', 'https:')):
                if uri_re.match(uri):
                    # non supported URI schemes (ex. ftp)
                    return 'unchecked', '', 0
                else:
                    srcdir = path.dirname(self.env.doc2path(docname))
                    if path.exists(path.join(srcdir, uri)):
                        return 'working', '', 0
                    else:
                        for rex in self.to_ignore:
                            if rex.match(uri):
                                return 'ignored', '', 0
</output>
````

## Step 5

THOUGHT: I see the code in `sphinx/builders/linkcheck.py` that handles the HEAD and GET requests.

```python
                    try:
                        # try a HEAD request first, which should be easier on
                        # the server and the network
                        response = requests.head(req_url, allow_redirects=True,
                                                 config=self.app.config, auth=auth_info,
                                                 **kwargs)
                        response.raise_for_status()
                    except HTTPError:
                        # retry with GET request if that fails, some servers
                        # don't like HEAD requests.
                        response = requests.get(req_url, stream=True, config=self.app.config,
                                                auth=auth_info, **kwargs)
                        response.raise_for_status()
```

The `except HTTPError` block handles the fallback to GET. However, if a `TooManyRedirects` exception is raised, it's not a subclass of `HTTPError` (which usually wraps response status codes), but rather a separate exception from the `requests` library (or the wrapper around it).

Wait, I need to check where `HTTPError` is defined and what other exceptions `requests` might throw. Let's look at `sphinx/util/requests.py` to see how `requests` is wrapped.

```mswea_bash_command
cat sphinx/util/requests.py
```

Output:

````
<returncode>0</returncode>
<output>
"""
    sphinx.util.requests
    ~~~~~~~~~~~~~~~~~~~~

    Simple requests package loader

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import sys
import warnings
from contextlib import contextmanager
from typing import Any, Generator, Union
from urllib.parse import urlsplit

import requests

import sphinx
from sphinx.config import Config
from sphinx.deprecation import RemovedInSphinx50Warning

try:
    from requests.packages.urllib3.exceptions import SSLError
except ImportError:
    # python-requests package in Debian jessie does not provide ``requests.packages.urllib3``.
    # So try to import the exceptions from urllib3 package.
    from urllib3.exceptions import SSLError  # type: ignore

try:
    from requests.packages.urllib3.exceptions import InsecureRequestWarning
except ImportError:
    try:
        # for Debian-jessie
        from urllib3.exceptions import InsecureRequestWarning  # type: ignore
    except ImportError:
        # for requests < 2.4.0
        InsecureRequestWarning = None  # type: ignore


useragent_header = [('User-Agent',
                     'Mozilla/5.0 (X11; Linux x86_64; rv:25.0) Gecko/20100101 Firefox/25.0')]


def is_ssl_error(exc: Exception) -> bool:
    """Check an exception is SSLError."""
    warnings.warn(
        "is_ssl_error() is outdated and likely returns incorrect results "
        "for modern versions of Requests.",
        RemovedInSphinx50Warning)
    if isinstance(exc, SSLError):
        return True
    else:
        args = getattr(exc, 'args', [])
        if args and isinstance(args[0], SSLError):
            return True
        else:
            return False


@contextmanager
def ignore_insecure_warning(**kwargs: Any) -> Generator[None, None, None]:
    with warnings.catch_warnings():
        if not kwargs.get('verify') and InsecureRequestWarning:
            # ignore InsecureRequestWarning if verify=False
            warnings.filterwarnings("ignore", category=InsecureRequestWarning)
        yield


def _get_tls_cacert(url: str, config: Config) -> Union[str, bool]:
    """Get additional CA cert for a specific URL.

    This also returns ``False`` if verification is disabled.
    And returns ``True`` if additional CA cert not found.
    """
    if not config.tls_verify:
        return False

    certs = getattr(config, 'tls_cacerts', None)
    if not certs:
        return True
    elif isinstance(certs, (str, tuple)):
        return certs  # type: ignore
    else:
        hostname = urlsplit(url)[1]
        if '@' in hostname:
            hostname = hostname.split('@')[1]

        return certs.get(hostname, True)


def _get_user_agent(config: Config) -> str:
    if config.user_agent:
        return config.user_agent
    else:
        return ' '.join([
            'Sphinx/%s' % sphinx.__version__,
            'requests/%s' % requests.__version__,
            'python/%s' % '.'.join(map(str, sys.version_info[:3])),
        ])


def get(url: str, **kwargs: Any) -> requests.Response:
    """Sends a GET request like requests.get().

    This sets up User-Agent header and TLS verification automatically."""
    headers = kwargs.setdefault('headers', {})
    config = kwargs.pop('config', None)
    if config:
        kwargs.setdefault('verify', _get_tls_cacert(url, config))
        headers.setdefault('User-Agent', _get_user_agent(config))
    else:
        headers.setdefault('User-Agent', useragent_header[0][1])

    with ignore_insecure_warning(**kwargs):
        return requests.get(url, **kwargs)


def head(url: str, **kwargs: Any) -> requests.Response:
    """Sends a HEAD request like requests.head().

    This sets up User-Agent header and TLS verification automatically."""
    headers = kwargs.setdefault('headers', {})
    config = kwargs.pop('config', None)
    if config:
        kwargs.setdefault('verify', _get_tls_cacert(url, config))
        headers.setdefault('User-Agent', _get_user_agent(config))
    else:
        headers.setdefault('User-Agent', useragent_header[0][1])

    with ignore_insecure_warning(**kwargs):
        return requests.head(url, **kwargs)
</output>
````

## Step 6

THOUGHT: I have examined `sphinx/util/requests.py` and `sphinx/builders/linkcheck.py`. The issue is that `requests.head` can raise a `TooManyRedirects` exception, which is not caught by the `except HTTPError` block in `sphinx/builders/linkcheck.py`, causing it to fall through to the general `except Exception` block and mark the link as broken instead of retrying with a GET request.

In the `requests` library, `TooManyRedirects` is located in `requests.exceptions`. I need to import `TooManyRedirects` (or `requests.exceptions.TooManyRedirects`) and add it to the `except` clause that triggers the GET fallback.

Let me first check the imports in `sphinx/builders/linkcheck.py` to see how `HTTPError` is imported.

```mswea_bash_command
head -n 50 sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
"""
    sphinx.builders.linkcheck
    ~~~~~~~~~~~~~~~~~~~~~~~~~

    The CheckExternalLinksBuilder class.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import json
import queue
import re
import socket
import threading
from html.parser import HTMLParser
from os import path
from typing import Any, Dict, List, Set, Tuple
from urllib.parse import unquote, urlparse

from docutils import nodes
from docutils.nodes import Node
from requests.exceptions import HTTPError

from sphinx.application import Sphinx
from sphinx.builders import Builder
from sphinx.locale import __
from sphinx.util import encode_uri, logging, requests
from sphinx.util.console import darkgray, darkgreen, purple, red, turquoise  # type: ignore
from sphinx.util.nodes import get_node_line

logger = logging.getLogger(__name__)

uri_re = re.compile('([a-z]+:)?//')  # matches to foo:// and // (a protocol relative URL)


DEFAULT_REQUEST_HEADERS = {
    'Accept': 'text/html,application/xhtml+xml;q=0.9,*/*;q=0.8',
}


class AnchorCheckParser(HTMLParser):
    """Specialized HTML parser that looks for a specific anchor."""

    def __init__(self, search_anchor: str) -> None:
        super().__init__()

        self.search_anchor = search_anchor
        self.found = False

</output>
````

## Step 7

THOUGHT: I see that `HTTPError` is imported from `requests.exceptions`. I should also import `TooManyRedirects` from the same place and add it to the `except` block that handles the fallback from HEAD to GET.

Let's modify `sphinx/builders/linkcheck.py`.

First, I'll change the import line:
`from requests.exceptions import HTTPError` -> `from requests.exceptions import HTTPError, TooManyRedirects`

Then, I'll change the `except HTTPError:` line to `except (HTTPError, TooManyRedirects):`.

I'll use `sed` to make these changes.

```mswea_bash_command
sed -i 's/from requests.exceptions import HTTPError/from requests.exceptions import HTTPError, TooManyRedirects/' sphinx/builders/linkcheck.py && sed -i 's/except HTTPError:/except (HTTPError, TooManyRedirects):/' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: I have modified `sphinx/builders/linkcheck.py` to import `TooManyRedirects` and include it in the exception handler that triggers the fallback from a HEAD request to a GET request. This should resolve the issue where infinite redirect loops with HEAD requests were causing links to be reported as broken.

Now I will verify the changes by checking the file content.

```mswea_bash_command
grep -E "TooManyRedirects" sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
from requests.exceptions import HTTPError, TooManyRedirects
                    except (HTTPError, TooManyRedirects):
</output>
````

## Step 9

THOUGHT: I have successfully modified `sphinx/builders/linkcheck.py` to import `TooManyRedirects` and include it in the exception handler that triggers the fallback from a HEAD request to a GET request. This addresses the issue described in the PR.

I will now create the patch file.

```mswea_bash_command
git diff -- sphinx/builders/linkcheck.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 10

THOUGHT: I have created the patch file and now I will verify its contents before submitting.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/sphinx/builders/linkcheck.py b/sphinx/builders/linkcheck.py
index 1dc0337c3..4104fe658 100644
--- a/sphinx/builders/linkcheck.py
+++ b/sphinx/builders/linkcheck.py
@@ -20,7 +20,7 @@ from urllib.parse import unquote, urlparse
 
 from docutils import nodes
 from docutils.nodes import Node
-from requests.exceptions import HTTPError
+from requests.exceptions import HTTPError, TooManyRedirects
 
 from sphinx.application import Sphinx
 from sphinx.builders import Builder
@@ -172,7 +172,7 @@ class CheckExternalLinksBuilder(Builder):
                                                  config=self.app.config, auth=auth_info,
                                                  **kwargs)
                         response.raise_for_status()
-                    except HTTPError:
+                    except (HTTPError, TooManyRedirects):
                         # retry with GET request if that fails, some servers
                         # don't like HEAD requests.
                         response = requests.get(req_url, stream=True, config=self.app.config,
</output>
````

## Step 11

THOUGHT: The patch is correct. It imports `TooManyRedirects` from `requests.exceptions` and adds it to the tuple of exceptions that trigger a fallback from a HEAD request to a GET request in `sphinx/builders/linkcheck.py`. This matches the requirements specified in the PR description.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/sphinx/builders/linkcheck.py b/sphinx/builders/linkcheck.py
index 1dc0337c3..4104fe658 100644
--- a/sphinx/builders/linkcheck.py
+++ b/sphinx/builders/linkcheck.py
@@ -20,7 +20,7 @@ from urllib.parse import unquote, urlparse
 
 from docutils import nodes
 from docutils.nodes import Node
-from requests.exceptions import HTTPError
+from requests.exceptions import HTTPError, TooManyRedirects
 
 from sphinx.application import Sphinx
 from sphinx.builders import Builder
@@ -172,7 +172,7 @@ class CheckExternalLinksBuilder(Builder):
                                                  config=self.app.config, auth=auth_info,
                                                  **kwargs)
                         response.raise_for_status()
-                    except HTTPError:
+                    except (HTTPError, TooManyRedirects):
                         # retry with GET request if that fails, some servers
                         # don't like HEAD requests.
                         response = requests.get(req_url, stream=True, config=self.app.config,
```
