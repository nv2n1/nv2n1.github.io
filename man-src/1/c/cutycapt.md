---

title: "cutycapt(1)"
name: "cutycapt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cutycapt/"
description: "cutycapt – utility to capture WebKit's rendering of a web page"
---

<p>cutycapt – utility to capture WebKit's rendering of a web page</p> <h2>SYNOPSIS</h2>
<pre><code>cutycapt [options] --url=http://www.someurl.com --out=output.png</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cutycapt</b> command.</p>
<p><b>CutyCapt</b> is a small cross-platform command-line utility to capture WebKit's rendering of a web page into a variety of vector and bitmap formats, including SVG, PDF, PS, PNG, JPEG, TIFF, GIF, and BMP.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--url=</b><i>&lt;url&gt;</i></dt> 
<dd>The URL to capture (http:...|file:...|...)</dd> 
<dt><b>--out=</b><i>&lt;path&gt;</i></dt> 
<dd>The target file (.png|pdf|ps|svg|jpeg|...)</dd> 
<dt><b>--out-format=</b><i>&lt;f&gt;</i></dt> 
<dd>Like extension in <b>--out, overrides heuristic</b></dd> 
<dt><b>--min-width=</b><i>&lt;int&gt;</i></dt> 
<dd>Minimal width for the image (default: 800)</dd> 
<dt><b>--min-height=</b><i>&lt;int&gt;</i></dt> 
<dd>Minimal height for the image (default: 600)</dd> 
<dt><b>--max-wait=</b><i>&lt;ms&gt;</i></dt> 
<dd>Don't wait more than (default: 90000, infinite: 0)</dd> 
<dt><b>--delay=</b><i>&lt;ms&gt;</i></dt> 
<dd>After successful load, wait (default: 0)</dd> 
<dt><b>--user-style-path=</b><i>&lt;path&gt;</i></dt> 
<dd>Location of user style sheet file, if any</dd> 
<dt><b>--user-style-string=</b><i>&lt;css&gt;</i></dt> 
<dd>User style rules specified as text</dd> 
<dt><b>--header=</b><i>&lt;name&gt;</i><b>:</b><i>&lt;value&gt;</i></dt> 
<dd>Request header; repeatable; some can't be set</dd> 
<dt><b>--method=</b><i>&lt;get|post|put&gt;</i></dt> 
<dd>Specifies the request method (default: get)</dd> 
<dt><b>--body-string=</b><i>&lt;string&gt;</i></dt> 
<dd>Unencoded request body (default: none)</dd> 
<dt><b>--body-base64=</b><i>&lt;base64&gt;</i></dt> 
<dd>Base64-encoded request body (default: none)</dd> 
<dt><b>--app-name=</b><i>&lt;name&gt;</i></dt> 
<dd>Application name used in User-Agent; default is none</dd> 
<dt><b>--app-version=</b><i>&lt;version&gt;</i></dt> 
<dd>Application version used in User-Agent; default is none</dd> 
<dt><b>--user-agent=</b><i>&lt;string&gt;</i></dt> 
<dd>Override the User-Agent header Qt would set</dd> 
<dt><b>--javascript=</b><i>&lt;on|off&gt;</i></dt> 
<dd>JavaScript execution (default: on)</dd> 
<dt><b>--java=</b><i>&lt;on|off&gt;</i></dt> 
<dd>Java execution (default: unknown)</dd> 
<dt><b>--plugins=</b><i>&lt;on|off&gt;</i></dt> 
<dd>Plugin execution (default: unknown)</dd> 
<dt><b>--private-browsing=</b><i>&lt;on|off&gt;</i></dt> 
<dd>Private browsing (default: unknown)</dd> 
<dt><b>--auto-load-images=</b><i>&lt;on|off&gt;</i></dt> 
<dd>Automatic image loading (default: on)</dd> 
<dt><b>--js-can-open-windows=</b><i>&lt;on|off&gt;</i></dt> 
<dd>Script can open windows? (default: unknown)</dd> 
<dt><b>--js-can-access-clipboard=</b><i>&lt;on|off&gt;</i></dt> 
<dd>Script clipboard privs (default: unknown)</dd> 
<dt><b>--print-backgrounds=</b><i>&lt;on|off&gt;</i></dt> 
<dd>Backgrounds in PDF/PS output (default: off)</dd> 
<dt><b>--zoom-factor=</b><i>&lt;float&gt;</i></dt> 
<dd>Page zoom factor (default: no zooming)</dd> 
<dt><b>--zoom-text-only=</b><i>&lt;on|off&gt;</i></dt> 
<dd>Whether to zoom only the text (default: off)</dd> 
<dt><b>--http-proxy=</b><i>&lt;url&gt;</i></dt> 
<dd>Address for HTTP proxy server (default: none)</dd>
</dl> <h2>AUTHOR</h2>
<p>CutyCapt was written by Björn Höhrmann &lt;bjoern@hoehrmann.de&gt;.</p>
<p>This manual page was written by David Paleino &lt;dapal@debian.org&gt;, for the Debian project (and may be used by others), and is licensed under the GNU General Public License, version 2 or later.</p>
