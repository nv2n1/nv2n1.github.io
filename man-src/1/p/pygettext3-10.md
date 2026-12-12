---
title: "pygettext3-10(1)"
name: "pygettext3-10"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pygettext3-10/"
description: "pygettext – Python equivalent of"
---

<p>pygettext &#8211; Python equivalent of </p>
<p> <a href="/docs/linux/man/1-xgettext/">xgettext</a>(1)</p>
<h2>Synopsis</h2>
<p><code>pygettext</code> [<i>OPTIONS</i>] <i>INPUTFILE </i>&#8230;</p>
<h2>Description</h2>
<p>pygettext is deprecated. The current version of xgettext supports many languages, including Python. </p>
<p> pygettext uses Python&#8217;s standard tokenize module to scan Python source code, generating .pot files identical to what GNU xgettext generates for C and C++ code. From there, the standard GNU tools can be used. </p>
<p> pygettext searches only for _() by default, even though GNU xgettext recognizes the following keywords: gettext, dgettext, dcgettext, and gettext_noop. See the <code>-k</code>/<code>--keyword</code> flag below for how to augment this. </p>
<h2>Options</h2>
<dl COMPACT>
<dt><code>-a</code>, <code>--extract-all</code></dt>
<dd>Extract all strings.</dd>
<dt><code>-d</code>, <code>--default-domain</code>=<i>NAME</i></dt>
<dd>Rename the default output file from messages.pot to name.pot.</dd>
<dt><code>-E</code>, <code>--escape</code></dt>
<dd>Replace non-ASCII characters with octal escape sequences.</dd>
<dt><code>-D</code>, <code>--docstrings</code></dt>
<dd>Extract module, class, method, and function docstrings. These do not need to be wrapped in _() markers, and in fact cannot be for Python to consider them docstrings. (See also the <code>-X</code> option).</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd>Print this help message and exit.</dd>
<dt><code>-k</code>, <code>--keyword</code>=<i>WORD</i></dt>
<dd>Keywords to look for in addition to the default set, which are: _</dd>
<dd>You can have multiple <code>-k</code> flags on the command line.</dd>
<dt><code>-K</code>, <code>--no-default-keywords</code></dt>
<dd>Disable the default set of keywords (see above). Any keywords explicitly added with the <code>-k</code>/<code>--keyword</code> option are still recognized.</dd>
<dt><code>--no-location</code></dt>
<dd>Do not write filename/lineno location comments.</dd>
<dt><code>-n</code>, <code>--add-location</code></dt>
<dd>Write filename/lineno location comments indicating where each extracted string is found in the source. These lines appear before each msgid. The style of comments is controlled by the <code>-S</code>/<code>--style</code> option. This is the default.</dd>
<dt><code>-o</code>, <code>--output</code>=<i>FILENAME</i></dt>
<dd>Rename the default output file from messages.pot to FILENAME. If FILENAME is `-&#8216; then the output is sent to standard out.</dd>
<dt><code>-p</code>, <code>--output-dir</code>=<i>DIR</i></dt>
<dd>Output files will be placed in directory DIR.</dd>
<dt><code>-S</code>, <code>--style</code>=<i>STYLENAME</i></dt>
<dd>Specify which style to use for location comments. Two styles are supported:</dd>
<dl COMPACT>
<dl COMPACT>
<dt>&bull;</dt>
<dd>Solaris<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt># File: filename, line: line-number</dd>
<dt>&bull;</dt>
<dd>GNU<tt>&nbsp;&nbsp;&nbsp;&nbsp;</tt><tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>#: filename:line
</dd></dl>
</dl>
<dd>The style name is case insensitive. GNU style is the default.</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd>Print the names of the files being processed.</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd>Print the version of pygettext and exit.</dd>
<dt><code>-w</code>, <code>--width</code>=<i>COLUMNS</i></dt>
<dd>Set width of output to columns.</dd>
<dt><code>-x</code>, <code>--exclude-file</code>=<i>FILENAME</i></dt>
<dd>Specify a file that contains a list of strings that are not be extracted from the input files. Each string to be excluded must appear on a line by itself in the file.</dd>
<dt><code>-X</code>, <code>--no-docstrings</code>=<i>FILENAME</i></dt>
<dd>Specify a file that contains a list of files (one per line) that should not have their docstrings extracted. This is only useful in conjunction with the <code>-D</code> option above.</dd></dl>
<p> If `INPUTFILE&#8217; is -, standard input is read.</p>
<h2>Bugs</h2>
<p>pygettext attempts to be option and feature compatible with GNU xgettext where ever possible. However some options are still missing or are not fully implemented. Also, xgettext&#8217;s use of command line switches with option arguments is broken, and in these cases, pygettext just defines additional switches.</p>
<h2>Author</h2>
<p>pygettext is written by Barry Warsaw &lt;barry [at] zope.com&gt;. </p>
<p> Joonas Paalasmaa &lt;joonas.paalasmaa [at] iki.fi&gt; put this manual page together based on &quot;pygettext &#8211;help&quot;.</p>
