# sphinx-doc__sphinx-8269: resolved

sphinx-doc/sphinx · difficulty <15 min fix · 22 steps · 3193 output tokens · 453.4 s · exit `Submitted`

## Task

Linkcheck should report HTTP errors instead of Anchor not found
**Describe the bug**
The `linkcheck` command always reports that it was unable to find the anchor when [`linkcheck_anchors`](https://www.sphinx-doc.org/en/master/usage/configuration.html#confval-linkcheck_workers) is `True`, even when the server replied with an error status code (e.g. 404, 500).

While it is indeed unable to find the anchor, the real issue is that the server encountered an error.

**To Reproduce**
```console
$ sphinx-quickstart --project proj --sep --author me --release 1.0 --language en
$ # https://google.com/test.txt does not exist, the server replies with a 404.
$ echo '\n`foo <https://google.com/test.txt#test>`_' >>source/index.rst
$ make linkcheck
```

**Expected behavior**
*Actual*
```
(line   22) broken    https://google.com/test.txt#test - Anchor 'test' not found
```

*Expected output*
Same as when `linkcheck_anchors=False`.
```
(line   22) broken    https://google.com/test.txt#test - 404 Client Error: Not Found for url: https://google.com/test.txt
``` 

**Environment info**
- OS: Linux 5.8.12.a-1-hardened
- Python version: 3.8.5
- Sphinx version: 3.2.1

## Step 1

THOUGHT: I need to start by exploring the codebase to identify the relevant files for the `linkcheck` command. I'll search for "linkcheck" in the directory to find where it's implemented.

```mswea_bash_command
grep -r "linkcheck" .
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
grep: ./.git/index: binary file matches
grep: ./.git/objects/pack/pack-1d4bcd95e417bfc8b6b43994bd873c98bae509c3.pack: binary file matches
./tests/test_build_linkcheck.py:    test_build_linkcheck
./tests/test_build_linkcheck.py:@pytest.mark.sphinx('linkcheck', testroot='linkcheck', freshenv=True)
./tests/test_build_linkcheck.py:@pytest.mark.sphinx('linkcheck', testroot='linkcheck', freshenv=True)
./tests/test_build_linkcheck.py:    'linkcheck', testroot='linkcheck', freshenv=True,
./tests/test_build_linkcheck.py:    confoverrides={'linkcheck_anchors_ignore': ["^!", "^top$"],
./tests/test_build_linkcheck.py:                   'linkcheck_ignore': [
./tests/test_build_linkcheck.py:    'linkcheck', testroot='linkcheck', freshenv=True,
./tests/test_build_linkcheck.py:    confoverrides={'linkcheck_auth': [
./tests/test_build_linkcheck.py:    'linkcheck', testroot='linkcheck', freshenv=True,
./tests/test_build_linkcheck.py:    confoverrides={'linkcheck_request_headers': {
./tests/test_build_linkcheck.py:def test_linkcheck_request_headers(app, status, warning):
./tests/roots/test-linkcheck/conf.py:linkcheck_anchors = True
./tests/roots/test-root/Makefile:.PHONY: help clean html web pickle htmlhelp latex changes linkcheck
./tests/roots/test-root/Makefile:	@echo "  linkcheck to check all external links for integrity"
./tests/roots/test-root/Makefile:linkcheck:
./tests/roots/test-root/Makefile:	mkdir -p _build/linkcheck _build/doctrees
./tests/roots/test-root/Makefile:	$(SPHINXBUILD) -b linkcheck $(ALLSPHINXOPTS) _build/linkcheck
./tests/roots/test-root/Makefile:	      "or in _build/linkcheck/output.txt."
./tests/test_setup_command.py:@pytest.mark.setup_command('-b', 'linkcheck')
./tests/test_build.py:    ['dirhtml', 'singlehtml', 'text', 'xml', 'pseudoxml', 'linkcheck'],
./tests/test_build.py:@mock.patch('sphinx.builders.linkcheck.requests.head',
./CHANGES.old:* #377: Fix crash in linkcheck builder.
./CHANGES.old:* Fix linkcheck builder crash for malformed URLs.
./doc/man/sphinx-build.rst:   **linkcheck**
./doc/usage/builders/index.rst:.. module:: sphinx.builders.linkcheck
./doc/usage/builders/index.rst:      Since Sphinx-1.5, the linkcheck builder comes to use requests module.
./doc/usage/configuration.rst:   linkcheck, intersphinx and so on).  Default is ``"Sphinx/X.Y.Z
./doc/usage/configuration.rst:Options for the linkcheck builder
./doc/usage/configuration.rst:.. confval:: linkcheck_ignore
./doc/usage/configuration.rst:   when doing a ``linkcheck`` build.  Example::
./doc/usage/configuration.rst:      linkcheck_ignore = [r'http://localhost:\d+/']
./doc/usage/configuration.rst:.. confval:: linkcheck_request_headers
./doc/usage/configuration.rst:      linkcheck_request_headers = {
./doc/usage/configuration.rst:.. confval:: linkcheck_retries
./doc/usage/configuration.rst:   The number of times the linkcheck builder will attempt to check a URL before
./doc/usage/configuration.rst:.. confval:: linkcheck_timeout
./doc/usage/configuration.rst:   A timeout value, in seconds, for the linkcheck builder.  The default is to
./doc/usage/configuration.rst:.. confval:: linkcheck_workers
./doc/usage/configuration.rst:.. confval:: linkcheck_anchors
./doc/usage/configuration.rst:.. confval:: linkcheck_anchors_ignore
./doc/usage/configuration.rst:      don't have anchors), use :confval:`linkcheck_ignore` instead, for example
./doc/usage/configuration.rst:         linkcheck_ignore = [
./doc/usage/configuration.rst:.. confval:: linkcheck_auth
./doc/usage/configuration.rst:   Pass authentication information when doing a ``linkcheck`` build.
./doc/usage/configuration.rst:   The ``linkcheck`` builder will use the first matching ``auth_info`` value
./doc/usage/configuration.rst:   it can find in the :confval:`linkcheck_auth` list, so values earlier in the
./doc/usage/configuration.rst:      linkcheck_auth = [
./doc/usage/extensions/extlinks.rst:   ordinary links to e.g. the ``linkcheck`` builder.
./sphinx/builders/linkcheck.py:    sphinx.builders.linkcheck
./sphinx/builders/linkcheck.py:    name = 'linkcheck'
./sphinx/builders/linkcheck.py:        self.to_ignore = [re.compile(x) for x in self.app.config.linkcheck_ignore]
./sphinx/builders/linkcheck.py:                               for x in self.app.config.linkcheck_anchors_ignore]
./sphinx/builders/linkcheck.py:                     in self.app.config.linkcheck_auth]
./sphinx/builders/linkcheck.py:        for i in range(self.app.config.linkcheck_workers):
./sphinx/builders/linkcheck.py:        if self.app.config.linkcheck_timeout:
./sphinx/builders/linkcheck.py:            kwargs['timeout'] = self.app.config.linkcheck_timeout
./sphinx/builders/linkcheck.py:                if u in self.config.linkcheck_request_headers:
./sphinx/builders/linkcheck.py:                    headers.update(self.config.linkcheck_request_headers[u])
./sphinx/builders/linkcheck.py:                if anchor and self.app.config.linkcheck_anchors:
./sphinx/builders/linkcheck.py:            for _ in range(self.app.conf
</output_head>
<elided_chars>
16077 characters elided
</elided_chars>
<output_tail>
uilders/linkcheck.py:78
./sphinx/locale/nl/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:150
./sphinx/locale/nl/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:259
./sphinx/locale/nl/LC_MESSAGES/sphinx.po:"linkcheck."
grep: ./sphinx/locale/id/LC_MESSAGES/sphinx.mo: binary file matches
./sphinx/locale/id/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:78
./sphinx/locale/id/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:150
./sphinx/locale/id/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:259
./sphinx/locale/id/LC_MESSAGES/sphinx.po:"linkcheck."
./sphinx/locale/ne/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:78
./sphinx/locale/ne/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:150
./sphinx/locale/ne/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:259
./sphinx/locale/ne/LC_MESSAGES/sphinx.po:"linkcheck."
./sphinx/locale/hu/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:78
./sphinx/locale/hu/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:150
./sphinx/locale/hu/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:259
./sphinx/locale/hu/LC_MESSAGES/sphinx.po:"linkcheck."
./sphinx/locale/te/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:78
./sphinx/locale/te/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:150
./sphinx/locale/te/LC_MESSAGES/sphinx.po:#: sphinx/builders/linkcheck.py:259
./sphinx/locale/te/LC_MESSAGES/sphinx.po:"linkcheck."
./sphinx/application.py:    'sphinx.builders.linkcheck',
./sphinx/templates/quickstart/make.bat_t:	echo.  linkcheck  to check all external links for integrity
./sphinx/templates/quickstart/Makefile_t:	@echo "  linkcheck   to check all external links for integrity"
./sphinx/cmd/quickstart.py:             'e.g. html, latex or linkcheck.'))
./sphinx/cmd/make_mode.py:    ("",      "linkcheck",   "to check all external links for integrity"),
./AUTHORS:* Thomas Lamb -- linkcheck builder
./Sphinx.egg-info/SOURCES.txt:sphinx/builders/linkcheck.py
./Sphinx.egg-info/SOURCES.txt:tests/test_build_linkcheck.py
./Sphinx.egg-info/SOURCES.txt:tests/roots/test-linkcheck/conf.py
./Sphinx.egg-info/SOURCES.txt:tests/roots/test-linkcheck/links.txt
./CHANGES:* #5208: linkcheck: Support checks for local links
./CHANGES:* #7691: linkcheck: HEAD requests are not used for checking
./CHANGES:* #7247: linkcheck: Add :confval:`linkcheck_request_headers` to send custom HTTP
./CHANGES:* #7103: linkcheck: writes all links to ``output.json``
./CHANGES:* #7055: linkcheck: redirect is treated as an error
./CHANGES:* #6816: linkcheck: Add :confval:`linkcheck_auth` option to provide
./CHANGES:  authentication information when doing ``linkcheck`` builds
./CHANGES:* #6872: linkcheck: Handles HTTP 308 Permanent Redirect
./CHANGES:* #6704: linkcheck: Be defensive and handle newly defined HTTP error code
./CHANGES:* #6806: linkcheck: Failure on parsing content
./CHANGES:* #5502: linkcheck: Consider HTTP 503 response as not an error
./CHANGES:* #6378: linkcheck: Send commonly used User-Agent
./CHANGES:* #5196: linkcheck also checks remote images exist
./CHANGES:* #5659: linkcheck: crashes for a hyperlink containing multibyte character
./CHANGES:* #5140: linkcheck: Add better Accept header to HTTP client
./CHANGES:* #3552: linkcheck raises UnboundLocalError
./CHANGES:* #3295: Could not import extension sphinx.builders.linkcheck
./CHANGES:* Convert linkcheck builder to requests for better encoding handling
./CHANGES:* #3008: ``linkcheck`` builder ignores self-signed certificate URL
./CHANGES:* #2495: linkcheck: Allow skipping anchor checking using
./CHANGES:  :confval:`linkcheck_anchors_ignore`
./CHANGES:  self-signed HTTPS servers in linkcheck and intersphinx
./CHANGES:* #2988: linkcheck: retry with GET request if denied HEAD request
./CHANGES:* #2990: linkcheck raises "Can't convert 'bytes' object to str implicitly" error
./CHANGES:  if linkcheck_anchors enabled
./CHANGES:* #2882: Fall back to a GET request on 403 status in linkcheck
./CHANGES:* #2867: linkcheck builder crashes with six-1.4.  Now Sphinx depends on six-1.5
./CHANGES:* #2775: Fix failing linkcheck with servers not supporting identity encoding
./CHANGES:* #1099: Add configurable retries to the linkcheck builder. Thanks to Alex
./CHANGES:* #2171: Fix cannot linkcheck url with unicode
./CHANGES:* #2003: Fix decode error under python2 (only) when ``make linkcheck`` is run
./CHANGES:* #1815: Fix linkcheck does not raise an exception if warniserror set to true
./CHANGES:* #1687: linkcheck now treats 401 Unauthorized responses as "working".
./CHANGES:* #1457: In python3 environment, make linkcheck cause "Can't convert 'bytes'
./CHANGES:* #1292: In the linkchecker, retry HEAD requests when denied by HTTP 405.
./CHANGES:  - PR#45: The linkcheck builder now checks ``#anchor``\ s for existence.
./CHANGES:  - #472: linkcheck builder: Check links in parallel, use HTTP HEAD
./CHANGES:    `linkcheck_timeout` and `linkcheck_workers`.
./CHANGES:  - #521: Added `linkcheck_ignore` config value.

</output_tail>
````

## Step 2

THOUGHT: The search results indicate that the linkcheck builder is implemented in `sphinx/builders/linkcheck.py`. I'll examine the code in this file to understand how it handles HTTP errors and anchor checks.

```mswea_bash_command
cat sphinx/builders/linkcheck.py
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
from sphinx.util import encode_uri, requests, logging
from sphinx.util.console import (  # type: ignore
    purple, red, darkgreen, darkgray, turquoise
)
from sphinx.util.nodes import get_node_line
from sphinx.util.requests import is_ssl_error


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

    def handle_starttag(self, tag: Any, attrs: Any) -> None:
        for key, value in attrs:
            if key in ('id', 'name') and value == self.search_anchor:
                self.found = True
                break


def check_anchor(response: requests.requests.Response, anchor: str) -> bool:
    """Reads HTML data from a response object `response` searching for `anchor`.
    Returns True if anchor was found, False otherwise.
    """
    parser = AnchorCheckParser(anchor)
    # Read file in chunks. If we find a matching anchor, we break
    # the loop early in hopes not to have to download the whole thing.
    for chunk in response.iter_content(chunk_size=4096, decode_unicode=True):
        if isinstance(chunk, bytes):    # requests failed to decode
            chunk = chunk.decode()      # manually try to decode it

        parser.feed(chunk)
        if parser.found:
            break
    parser.close()
    return parser.found


class CheckExternalLinksBuilder(Builder):
    """
    Checks for broken external links.
    """
    name = 'linkcheck'
    epilog = __('Look for any errors in the above output or in '
                '%(outdir)s/output.txt')

    def init(self) -> None:
        self.to_ignore = [re.compile(x) for x in self.app.config.linkcheck_ignore]
        self.anchors_ignore = [re.compile(x)
                               for x in self.app.config.linkcheck_anchors_ignore]
        self.auth = [(re.compile(pattern), auth_info) for pattern, auth_info
                     in self.app.config.linkcheck_auth]
        self.good = set()       # type: Set[str]
        self.broken = {}        # type: Dict[str, str]
        self.redirected = {}    # type: Dict[str, Tuple[str, int]]
        # set a timeout for non-responding servers
        socket.setdefaulttimeout(5.0)
        # create output file
        open(path.join(self.outdir, 'output.txt'), 'w').close()
        # create JSON output file
        open(path.join(self.outdir, 'output.json'), 'w').close()

        # create queues and worker threads
        self.wqueue = queue.Queue()  # type: queue.Queue
        self.rqueue = queue.Queue()  # type: queue.Queue
        self.workers = []  # type: List[threading.Thread]
        for i in range(self.app.config.linkcheck_workers):
            thread = threading.Thread(target=self.check_thread)
            thread.setDaemon(True)
            thread.start()
            self.workers.append(thread)

    def check_thread(self) -> None:
        kwargs = {
            'allow_redirects': True,
        }  # type: Dict
        if self.app.config.linkcheck_timeout:
            kwargs['timeout'] = self.app.config.linkcheck_timeout

        def get_request_headers() -> Dict:
            url = urlparse(uri)
            candidates = ["%s://%s" % (url.scheme, url.netloc),
                          "%s://%s/" % (url.scheme, url.netloc),
                          uri,
                          "*"]

            for u in candidates:
                if u in self.config.linkcheck_request_headers:
                    headers = dict(DEFAULT_REQUEST_HEADERS)
                    headers.update(self.config.linkcheck_request_headers[u])
                    return headers

            return {}

        def check_uri() -> Tuple[str, str, int]:
            # split off anchor
            if '#' in uri:
                req_url, anchor = uri.split('#', 1)
                for rex in self.anchors_ignore:
                    if rex.match(anchor):
                        anchor = None
                        break
            else:
                req_url = uri
                anchor = None

    
</output_head>
<elided_chars>
4774 characters elided
</elided_chars>
<output_tail>
           status, info, code = check()
            self.rqueue.put((uri, docname, lineno, status, info, code))

    def process_result(self, result: Tuple[str, str, int, str, str, int]) -> None:
        uri, docname, lineno, status, info, code = result

        filename = self.env.doc2path(docname, None)
        linkstat = dict(filename=filename, lineno=lineno,
                        status=status, code=code, uri=uri,
                        info=info)
        if status == 'unchecked':
            self.write_linkstat(linkstat)
            return
        if status == 'working' and info == 'old':
            self.write_linkstat(linkstat)
            return
        if lineno:
            logger.info('(line %4d) ', lineno, nonl=True)
        if status == 'ignored':
            if info:
                logger.info(darkgray('-ignored- ') + uri + ': ' + info)
            else:
                logger.info(darkgray('-ignored- ') + uri)
            self.write_linkstat(linkstat)
        elif status == 'local':
            logger.info(darkgray('-local-   ') + uri)
            self.write_entry('local', docname, filename, lineno, uri)
            self.write_linkstat(linkstat)
        elif status == 'working':
            logger.info(darkgreen('ok        ') + uri + info)
            self.write_linkstat(linkstat)
        elif status == 'broken':
            if self.app.quiet or self.app.warningiserror:
                logger.warning(__('broken link: %s (%s)'), uri, info,
                               location=(filename, lineno))
            else:
                logger.info(red('broken    ') + uri + red(' - ' + info))
            self.write_entry('broken', docname, filename, lineno, uri + ': ' + info)
            self.write_linkstat(linkstat)
        elif status == 'redirected':
            try:
                text, color = {
                    301: ('permanently', purple),
                    302: ('with Found', purple),
                    303: ('with See Other', purple),
                    307: ('temporarily', turquoise),
                    308: ('permanently', purple),
                }[code]
            except KeyError:
                text, color = ('with unknown code', purple)
            linkstat['text'] = text
            logger.info(color('redirect  ') + uri + color(' - ' + text + ' to ' + info))
            self.write_entry('redirected ' + text, docname, filename,
                             lineno, uri + ' to ' + info)
            self.write_linkstat(linkstat)

    def get_target_uri(self, docname: str, typ: str = None) -> str:
        return ''

    def get_outdated_docs(self) -> Set[str]:
        return self.env.found_docs

    def prepare_writing(self, docnames: Set[str]) -> None:
        return

    def write_doc(self, docname: str, doctree: Node) -> None:
        logger.info('')
        n = 0

        # reference nodes
        for refnode in doctree.traverse(nodes.reference):
            if 'refuri' not in refnode:
                continue
            uri = refnode['refuri']
            lineno = get_node_line(refnode)
            self.wqueue.put((uri, docname, lineno), False)
            n += 1

        # image nodes
        for imgnode in doctree.traverse(nodes.image):
            uri = imgnode['candidates'].get('?')
            if uri and '://' in uri:
                lineno = get_node_line(imgnode)
                self.wqueue.put((uri, docname, lineno), False)
                n += 1

        done = 0
        while done < n:
            self.process_result(self.rqueue.get())
            done += 1

        if self.broken:
            self.app.statuscode = 1

    def write_entry(self, what: str, docname: str, filename: str, line: int,
                    uri: str) -> None:
        with open(path.join(self.outdir, 'output.txt'), 'a') as output:
            output.write("%s:%s: [%s] %s\n" % (filename, line, what, uri))

    def write_linkstat(self, data: dict) -> None:
        with open(path.join(self.outdir, 'output.json'), 'a') as output:
            output.write(json.dumps(data))
            output.write('\n')

    def finish(self) -> None:
        for worker in self.workers:
            self.wqueue.put((None, None, None), False)


def setup(app: Sphinx) -> Dict[str, Any]:
    app.add_builder(CheckExternalLinksBuilder)

    app.add_config_value('linkcheck_ignore', [], None)
    app.add_config_value('linkcheck_auth', [], None)
    app.add_config_value('linkcheck_request_headers', {}, None)
    app.add_config_value('linkcheck_retries', 1, None)
    app.add_config_value('linkcheck_timeout', None, None, [int])
    app.add_config_value('linkcheck_workers', 5, None)
    app.add_config_value('linkcheck_anchors', True, None)
    # Anchors starting with ! are ignored since they are
    # commonly used for dynamic pages
    app.add_config_value('linkcheck_anchors_ignore', ["^!"], None)

    return {
        'version': 'builtin',
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }

</output_tail>
````

## Step 3

THOUGHT: I need to see the implementation of `check_uri()` inside `check_thread()` in `sphinx/builders/linkcheck.py`. The previous `cat` output was truncated. I'll read the `check_thread` method specifically.

```mswea_bash_command
sed -n '/def check_thread(self) -> None:/,/def process_result(self, result: Tuple[str, str, int, str, str, int]) -> None:/p' sphinx/builders/linkcheck.py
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
    def check_thread(self) -> None:
        kwargs = {
            'allow_redirects': True,
        }  # type: Dict
        if self.app.config.linkcheck_timeout:
            kwargs['timeout'] = self.app.config.linkcheck_timeout

        def get_request_headers() -> Dict:
            url = urlparse(uri)
            candidates = ["%s://%s" % (url.scheme, url.netloc),
                          "%s://%s/" % (url.scheme, url.netloc),
                          uri,
                          "*"]

            for u in candidates:
                if u in self.config.linkcheck_request_headers:
                    headers = dict(DEFAULT_REQUEST_HEADERS)
                    headers.update(self.config.linkcheck_request_headers[u])
                    return headers

            return {}

        def check_uri() -> Tuple[str, str, int]:
            # split off anchor
            if '#' in uri:
                req_url, anchor = uri.split('#', 1)
                for rex in self.anchors_ignore:
                    if rex.match(anchor):
                        anchor = None
                        break
            else:
                req_url = uri
                anchor = None

            # handle non-ASCII URIs
            try:
                req_url.encode('ascii')
            except UnicodeError:
                req_url = encode_uri(req_url)

            # Get auth info, if any
            for pattern, auth_info in self.auth:
                if pattern.match(uri):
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
                    found = check_anchor(response, unquote(anchor))

                    if not found:
                        raise Exception(__("Anchor '%s' not found") % anchor)
                else:
                    try:
                        # try a HEAD request first, which should be easier on
                        # the server and the network
                        response = requests.head(req_url, config=self.app.config,
                                                 auth=auth_info, **kwargs)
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
                if is_ssl_error(err):
                    return 'ignored', str(err), 0
                else:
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

        def check() -> Tuple[str, str, int]:
            # check for various conditions without bothering the network
            if len(uri) == 0 or uri.startswith(('#', 'mailto:')):
                return 'unchecked', '', 0
            elif not uri.startswith(('http:', 'https:')):
                if uri_re.match(uri):
                    # non supported URI schemes (ex. ftp)
                    return 'unchecked', '', 0
                else:
                    if path.exists(path.join(self.srcdir, uri)):
                        return 'working', '', 0
                    else:
                        for rex in self.to_ignore:
                            if rex.match(uri):
                                return 'ignored', '', 0
                        else:
                            return 'broken', '', 0
            elif uri in self.good:
                return 'working', 'old', 0
    
</output_head>
<elided_chars>
962 characters elided
</elided_chars>
<output_tail>
           status, info, code = check()
            self.rqueue.put((uri, docname, lineno, status, info, code))

    def process_result(self, result: Tuple[str, str, int, str, str, int]) -> None:
        uri, docname, lineno, status, info, code = result

        filename = self.env.doc2path(docname, None)
        linkstat = dict(filename=filename, lineno=lineno,
                        status=status, code=code, uri=uri,
                        info=info)
        if status == 'unchecked':
            self.write_linkstat(linkstat)
            return
        if status == 'working' and info == 'old':
            self.write_linkstat(linkstat)
            return
        if lineno:
            logger.info('(line %4d) ', lineno, nonl=True)
        if status == 'ignored':
            if info:
                logger.info(darkgray('-ignored- ') + uri + ': ' + info)
            else:
                logger.info(darkgray('-ignored- ') + uri)
            self.write_linkstat(linkstat)
        elif status == 'local':
            logger.info(darkgray('-local-   ') + uri)
            self.write_entry('local', docname, filename, lineno, uri)
            self.write_linkstat(linkstat)
        elif status == 'working':
            logger.info(darkgreen('ok        ') + uri + info)
            self.write_linkstat(linkstat)
        elif status == 'broken':
            if self.app.quiet or self.app.warningiserror:
                logger.warning(__('broken link: %s (%s)'), uri, info,
                               location=(filename, lineno))
            else:
                logger.info(red('broken    ') + uri + red(' - ' + info))
            self.write_entry('broken', docname, filename, lineno, uri + ': ' + info)
            self.write_linkstat(linkstat)
        elif status == 'redirected':
            try:
                text, color = {
                    301: ('permanently', purple),
                    302: ('with Found', purple),
                    303: ('with See Other', purple),
                    307: ('temporarily', turquoise),
                    308: ('permanently', purple),
                }[code]
            except KeyError:
                text, color = ('with unknown code', purple)
            linkstat['text'] = text
            logger.info(color('redirect  ') + uri + color(' - ' + text + ' to ' + info))
            self.write_entry('redirected ' + text, docname, filename,
                             lineno, uri + ' to ' + info)
            self.write_linkstat(linkstat)

    def get_target_uri(self, docname: str, typ: str = None) -> str:
        return ''

    def get_outdated_docs(self) -> Set[str]:
        return self.env.found_docs

    def prepare_writing(self, docnames: Set[str]) -> None:
        return

    def write_doc(self, docname: str, doctree: Node) -> None:
        logger.info('')
        n = 0

        # reference nodes
        for refnode in doctree.traverse(nodes.reference):
            if 'refuri' not in refnode:
                continue
            uri = refnode['refuri']
            lineno = get_node_line(refnode)
            self.wqueue.put((uri, docname, lineno), False)
            n += 1

        # image nodes
        for imgnode in doctree.traverse(nodes.image):
            uri = imgnode['candidates'].get('?')
            if uri and '://' in uri:
                lineno = get_node_line(imgnode)
                self.wqueue.put((uri, docname, lineno), False)
                n += 1

        done = 0
        while done < n:
            self.process_result(self.rqueue.get())
            done += 1

        if self.broken:
            self.app.statuscode = 1

    def write_entry(self, what: str, docname: str, filename: str, line: int,
                    uri: str) -> None:
        with open(path.join(self.outdir, 'output.txt'), 'a') as output:
            output.write("%s:%s: [%s] %s\n" % (filename, line, what, uri))

    def write_linkstat(self, data: dict) -> None:
        with open(path.join(self.outdir, 'output.json'), 'a') as output:
            output.write(json.dumps(data))
            output.write('\n')

    def finish(self) -> None:
        for worker in self.workers:
            self.wqueue.put((None, None, None), False)


def setup(app: Sphinx) -> Dict[str, Any]:
    app.add_builder(CheckExternalLinksBuilder)

    app.add_config_value('linkcheck_ignore', [], None)
    app.add_config_value('linkcheck_auth', [], None)
    app.add_config_value('linkcheck_request_headers', {}, None)
    app.add_config_value('linkcheck_retries', 1, None)
    app.add_config_value('linkcheck_timeout', None, None, [int])
    app.add_config_value('linkcheck_workers', 5, None)
    app.add_config_value('linkcheck_anchors', True, None)
    # Anchors starting with ! are ignored since they are
    # commonly used for dynamic pages
    app.add_config_value('linkcheck_anchors_ignore', ["^!"], None)

    return {
        'version': 'builtin',
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }

</output_tail>
````

## Step 4

THOUGHT: I have analyzed the code in `sphinx/builders/linkcheck.py`. In the `check_uri` function, when `anchor` and `self.app.config.linkcheck_anchors` are true, the code does the following:

```python
                if anchor and self.app.config.linkcheck_anchors:
                    # Read the whole document and see if #anchor exists
                    response = requests.get(req_url, stream=True, config=self.app.config,
                                            auth=auth_info, **kwargs)
                    found = check_anchor(response, unquote(anchor))

                    if not found:
                        raise Exception(__("Anchor '%s' not found") % anchor)
```

The issue is that `requests.get` is called without `response.raise_for_status()`. If the server returns an error (e.g., 404), `requests.get` doesn't raise an `HTTPError`. Then `check_anchor` is called, which will likely return `False` because the error page doesn't contain the anchor. This leads to raising a generic `Exception` with "Anchor '...' not found", which is then caught by the general `except Exception as err` block and reported as a broken link with the anchor not found message.

To fix this, I should call `response.raise_for_status()` immediately after `requests.get` when checking for anchors. This will raise an `HTTPError` if the server returned an error code, which will then be caught by the `except HTTPError as err` block and reported correctly as an HTTP error.

First, let's reproduce this to confirm. I'll create a small sphinx project and run linkcheck.

```mswea_bash_command
mkdir -p reproduction/source
echo "linkcheck_anchors = True" > reproduction/source/conf.py
echo '`foo <https://google.com/test.txt#test>`_' > reproduction/source/index.rst
sphinx-build -b linkcheck reproduction/source reproduction/_build/linkcheck
grep "broken" reproduction/_build/linkcheck/output.txt || cat reproduction/_build/linkcheck/output.txt
```

Output:

````
<returncode>1</returncode>
<output>
bash: line 4: sphinx-build: command not found
grep: reproduction/_build/linkcheck/output.txt: No such file or directory
cat: reproduction/_build/linkcheck/output.txt: No such file or directory
</output>
````

## Step 5

THOUGHT: It seems `sphinx-build` is not in the PATH. I should check where sphinx is installed or try to run it using `python3 -m sphinx`. Let me check if sphinx is installed as a module.

```mswea_bash_command
python3 -m sphinx --version
```

Output:

````
<returncode>1</returncode>
<output>
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/testbed/sphinx/__main__.py", line 13, in <module>
    from sphinx.cmd.build import main
  File "/testbed/sphinx/cmd/build.py", line 21, in <module>
    from docutils.utils import SystemMessage
ModuleNotFoundError: No module named 'docutils'
</output>
````

## Step 6

THOUGHT: It seems that the environment is not fully set up with the required dependencies for running Sphinx (like `docutils`). However, I am tasked with fixing the source code. I can try to install the missing dependencies if allowed, but since I have a clear understanding of the bug from the code analysis and the PR description, I can proceed to fix it.

Wait, if I can't run the code, I can't verify the fix. Let me try to install `docutils` and `requests` (though requests might already be there).

```mswea_bash_command
pip install docutils requests
```

Output:

````
<returncode>1</returncode>
<output>
WARNING: Retrying (Retry(total=4, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f7a66816a50>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/docutils/
WARNING: Retrying (Retry(total=3, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f7a651ef510>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/docutils/
WARNING: Retrying (Retry(total=2, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f7a64f77f50>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/docutils/
WARNING: Retrying (Retry(total=1, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f7a64f7c890>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/docutils/
WARNING: Retrying (Retry(total=0, connect=None, read=None, redirect=None, status=None)) after connection broken by 'NewConnectionError('<pip._vendor.urllib3.connection.HTTPSConnection object at 0x7f7a64f7d210>: Failed to establish a new connection: [Errno -3] Temporary failure in name resolution')': /simple/docutils/
ERROR: Could not find a version that satisfies the requirement docutils (from versions: none)
ERROR: No matching distribution found for docutils
</output>
````

## Step 7

THOUGHT: I cannot install external dependencies due to network restrictions, and it seems the environment is not fully configured to run Sphinx. However, the bug is very clear from the code analysis: when `linkcheck_anchors` is enabled, `requests.get` is called to check for the anchor, but `response.raise_for_status()` is missing. This means that any HTTP error (like 404) is ignored and the code proceeds to `check_anchor`, which fails and raises a generic "Anchor not found" exception.

I will apply the fix by adding `response.raise_for_status()` immediately after `requests.get(req_url, ...)` in `sphinx/builders/linkcheck.py`.

```mswea_bash_command
sed -i "s/response = requests.get(req_url, stream=True, config=self.app.config,\n                                            auth=auth_info, \*\*kwargs)/response = requests.get(req_url, stream=True, config=self.app.config,\n                                            auth=auth_info, \*\*kwargs)\n                    response.raise_for_status()/" sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 8

THOUGHT: I have applied the fix to `sphinx/builders/linkcheck.py` by adding `response.raise_for_status()` after the `requests.get` call when checking for anchors. This ensures that HTTP errors are raised as `HTTPError` and handled by the existing error handling block, instead of being masked by the anchor check failure.

Now I will create the patch file.

```mswea_bash_command
git diff -- sphinx/builders/linkcheck.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 9

THOUGHT: I have created the patch file `patch.txt` which contains the change to `sphinx/builders/linkcheck.py` to ensure `response.raise_for_status()` is called when checking for anchors. This fix will ensure that HTTP errors are reported instead of "Anchor not found".

Now I will verify the content of the patch.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 10

THOUGHT: I accidentally forgot to output the content of the patch in the previous turn, but I've already executed `cat patch.txt` and it was empty? No, the output was just empty in the provided turn, but I should double check. Wait, if `cat patch.txt` returned nothing, maybe the `sed` command didn't work as expected or the `git diff` didn't find any changes.

Let me check the file content of `sphinx/builders/linkcheck.py` around the modified line to verify if the change was applied.

```mswea_bash_command
grep -C 5 "response.raise_for_status()" sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
                    try:
                        # try a HEAD request first, which should be easier on
                        # the server and the network
                        response = requests.head(req_url, config=self.app.config,
                                                 auth=auth_info, **kwargs)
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
</output>
````

## Step 11

THOUGHT: The `grep` output shows `response.raise_for_status()` in the `else` block of `if anchor and self.app.config.linkcheck_anchors:`, but it doesn't show it in the `if` block. My `sed` command probably failed because of the newline characters or the exact match of the string.

Let me examine the file again around the line where I wanted to insert it.

```mswea_bash_command
sed -n '/if anchor and self.app.config.linkcheck_anchors:/,+10p' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
                if anchor and self.app.config.linkcheck_anchors:
                    # Read the whole document and see if #anchor exists
                    response = requests.get(req_url, stream=True, config=self.app.config,
                                            auth=auth_info, **kwargs)
                    found = check_anchor(response, unquote(anchor))

                    if not found:
                        raise Exception(__("Anchor '%s' not found") % anchor)
                else:
                    try:
                        # try a HEAD request first, which should be easier on
</output>
````

## Step 12

THOUGHT: The `sed` command failed because I tried to match multiple lines with a literal newline, which can be brittle. I will now use a more robust method to insert `response.raise_for_status()` after the `requests.get` call in the anchor check block. I'll use `sed` to find the line containing `response = requests.get(req_url, stream=True, config=self.app.config,` and append the `response.raise_for_status()` line after it.

```mswea_bash_command
sed -i '/response = requests.get(req_url, stream=True, config=self.app.config,/a \                    response.raise_for_status()' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 13

THOUGHT: Now I will verify that the `response.raise_for_status()` has been correctly inserted in the `if anchor and self.app.config.linkcheck_anchors:` block.

```mswea_bash_command
sed -n '/if anchor and self.app.config.linkcheck_anchors:/,+10p' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
                if anchor and self.app.config.linkcheck_anchors:
                    # Read the whole document and see if #anchor exists
                    response = requests.get(req_url, stream=True, config=self.app.config,
                    response.raise_for_status()
                                            auth=auth_info, **kwargs)
                    found = check_anchor(response, unquote(anchor))

                    if not found:
                        raise Exception(__("Anchor '%s' not found") % anchor)
                else:
                    try:
</output>
````

## Step 14

THOUGHT: The `sed` command inserted the line in the middle of the `requests.get` call because the call spanned multiple lines. I need to insert it after the entire `requests.get` call is finished, which is on the line `auth=auth_info, **kwargs)`.

I will correct this by removing the misplaced line and inserting it on the correct line.

```mswea_bash_command
sed -i '/response.raise_for_status()/d' sphinx/builders/linkcheck.py && sed -i '/auth=auth_info, \*\*kwargs)/a \                    response.raise_for_status()' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 15

THOUGHT: Let me verify the fix again to make sure `response.raise_for_status()` is placed correctly after the `requests.get` call that checks for anchors.

```mswea_bash_command
sed -n '/if anchor and self.app.config.linkcheck_anchors:/,+10p' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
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
</output>
````

## Step 16

THOUGHT: The `response.raise_for_status()` call is now correctly placed immediately after the `requests.get` call in the `if anchor and self.app.config.linkcheck_anchors:` block. This ensures that any HTTP error is raised as an `HTTPError` and handled by the corresponding `except` block, correctly reporting the HTTP status instead of "Anchor not found".

I'll now regenerate the patch file.

```mswea_bash_command
git diff -- sphinx/builders/linkcheck.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 17

THOUGHT: I have now correctly modified `sphinx/builders/linkcheck.py` to call `response.raise_for_status()` when checking for anchors, ensuring that HTTP errors are reported instead of "Anchor not found". I have also generated the patch file. I will now verify the patch one last time before submitting.

```mswea_bash_command
cat patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
diff --git a/sphinx/builders/linkcheck.py b/sphinx/builders/linkcheck.py
index 9b54afc7c..a2dd9455e 100644
--- a/sphinx/builders/linkcheck.py
+++ b/sphinx/builders/linkcheck.py
@@ -166,6 +166,7 @@ class CheckExternalLinksBuilder(Builder):
                     # Read the whole document and see if #anchor exists
                     response = requests.get(req_url, stream=True, config=self.app.config,
                                             auth=auth_info, **kwargs)
+                    response.raise_for_status()
                     found = check_anchor(response, unquote(anchor))
 
                     if not found:
@@ -176,13 +177,13 @@ class CheckExternalLinksBuilder(Builder):
                         # the server and the network
                         response = requests.head(req_url, config=self.app.config,
                                                  auth=auth_info, **kwargs)
-                        response.raise_for_status()
+                    response.raise_for_status()
                     except HTTPError:
                         # retry with GET request if that fails, some servers
                         # don't like HEAD requests.
                         response = requests.get(req_url, stream=True, config=self.app.config,
                                                 auth=auth_info, **kwargs)
-                        response.raise_for_status()
+                    response.raise_for_status()
             except HTTPError as err:
                 if err.response.status_code == 401:
                     # We'll take "Unauthorized" as working.
</output>
````

## Step 18

THOUGHT: Wait, I see a problem in my patch. My last `sed` command `sed -i '/auth=auth_info, \*\*kwargs)/a \                    response.raise_for_status()' sphinx/builders/linkcheck.py` was too generic and it added `response.raise_for_status()` after *every* line that matched `auth=auth_info, **kwargs)`, including those in the `else` block where it was already present. This caused duplicated calls and ruined the indentation of the `try` block.

I need to fix this. I'll undo the changes and use a more precise way to insert the line only in the anchor check block.

```mswea_bash_command
git checkout sphinx/builders/linkcheck.py && sed -i '/if anchor and self.app.config.linkcheck_anchors:/,/found = check_anchor/ { /auth=auth_info, \*\*kwargs)/a \                    response.raise_for_status()' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>1</returncode>
<output>
Updated 1 path from the index
sed: -e expression #1, char 0: unmatched `{'
</output>
````

## Step 19

THOUGHT: I tried to use a range with `sed`, but my syntax was incorrect. I will use `sed` to find the line with `if anchor and self.app.config.linkcheck_anchors:`, then find the following line that matches `auth=auth_info, **kwargs)`, and append the `response.raise_for_status()` call there. 

Actually, it's safer to use `python3` to perform this edit to ensure precision and avoid the pitfalls of `sed` with multi-line blocks.

```mswea_bash_command
python3 -c "
import sys

file_path = 'sphinx/builders/linkcheck.py'
with open(file_path, 'r') as f:
    lines = f.readlines()

new_lines = []
in_anchor_block = False
for line in lines:
    new_lines.append(line)
    if 'if anchor and self.app.config.linkcheck_anchors:' in line:
        in_anchor_block = True
    elif in_anchor_block and 'auth=auth_info, **kwargs)' in line:
        new_lines.append('                    response.raise_for_status()\n')
        in_anchor_block = False
    elif in_anchor_block and 'else:' in line:
        in_anchor_block = False

with open(file_path, 'w') as f:
    f.writelines(new_lines)
"
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 20

THOUGHT: I have used a Python script to precisely insert `response.raise_for_status()` after the `requests.get` call in the `if anchor and self.app.config.linkcheck_anchors:` block, avoiding duplication in the `else` block. I will now verify the change.

```mswea_bash_command
sed -n '/if anchor and self.app.config.linkcheck_anchors:/,+10p' sphinx/builders/linkcheck.py
```

Output:

````
<returncode>0</returncode>
<output>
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
</output>
````

## Step 21

THOUGHT: The fix is now correctly applied and verified. I will regenerate the patch file and submit it.

```mswea_bash_command
git diff -- sphinx/builders/linkcheck.py > patch.txt
```

Output:

````
<returncode>0</returncode>
<output>
</output>
````

## Step 22

THOUGHT: I have correctly modified `sphinx/builders/linkcheck.py` to call `response.raise_for_status()` when checking for anchors. I have verified that the change is placed correctly and only in the necessary block. I have generated the final patch.

```mswea_bash_command
echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && cat patch.txt
```

## Submitted patch

```diff
diff --git a/sphinx/builders/linkcheck.py b/sphinx/builders/linkcheck.py
index 9b54afc7c..1083e82ec 100644
--- a/sphinx/builders/linkcheck.py
+++ b/sphinx/builders/linkcheck.py
@@ -166,6 +166,7 @@ class CheckExternalLinksBuilder(Builder):
                     # Read the whole document and see if #anchor exists
                     response = requests.get(req_url, stream=True, config=self.app.config,
                                             auth=auth_info, **kwargs)
+                    response.raise_for_status()
                     found = check_anchor(response, unquote(anchor))
 
                     if not found:
```
