---
title: "docformatter(1)"
name: "docformatter"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docformatter/"
description: "docformatter – Formats docstrings to follow Python PEP 257 (Documentation)"
---

<p>docformatter – Formats docstrings to follow Python PEP 257 (Documentation)</p> <h2>DESCRIPTION</h2>
<p>usage: docformatter [-h] [-i | <b>-c]</b> [-d] [-r] [-e [EXCLUDE ...]]</p>
<dl> 
<dt>[-n [NON-CAP ...]] [-s [style]] [--rest-section-adorns REGEX]</dt> 
<dd>[--black] [--wrap-summaries length] [--wrap-descriptions length] [--force-wrap] [--tab-width width] [--blank] [--pre-summary-newline] [--pre-summary-space] [--make-summary-multi-line] [--close-quotes-on-newline] [--range line line] [--docstring-length length length] [--non-strict] [--config CONFIG] [--version] files [files ...]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>files</dt> 
<dd>files to format or '-' for standard in</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--in-place</b></dt> 
<dd>make changes to files instead of printing diffs</dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>only check and report incorrectly formatted files</dd> 
<dt><b>-d</b>, <b>--diff</b></dt> 
<dd>when used with `--check` or `--in-place`, also what changes would be made</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>drill down directories recursively</dd> 
<dt><b>-e</b> [EXCLUDE ...], <b>--exclude</b> [EXCLUDE ...]</dt> 
<dd>in recursive mode, exclude directories and files by names</dd> 
<dt><b>-n</b> [NON-CAP ...], <b>--non-cap</b> [NON-CAP ...]</dt> 
<dd>list of words not to capitalize when they appear as the first word in the summary</dd> 
<dt><b>-s</b> style, <b>--style</b> style</dt> 
<dd>the docstring style to use when formatting parameter lists. One of epytext, sphinx. (default: sphinx)</dd> 
<dt><b>--rest-section-adorns</b> REGEX</dt> 
<dd>regular expression for identifying reST section adornments (default: [!&quot;#$%&amp;'()*+,-./\:;&lt;=&gt;?@[]^_`{|}~]{4,})</dd> 
<dt><b>--black</b></dt> 
<dd>make formatting compatible with standard black options (default: False)</dd> 
<dt><b>--wrap-summaries</b> length</dt> 
<dd>wrap long summary lines at this length; set to 0 to disable wrapping (default: 79, 88 with <b>--black</b> option)</dd> 
<dt><b>--wrap-descriptions</b> length</dt> 
<dd>wrap descriptions at this length; set to 0 to disable wrapping (default: 72, 88 with <b>--black</b> option)</dd> 
<dt><b>--force-wrap</b></dt> 
<dd>force descriptions to be wrapped even if it may result in a mess (default: False)</dd> 
<dt><b>--tab-width</b> width</dt> 
<dd>tabs in indentation are this many characters when wrapping lines (default: 1)</dd> 
<dt><b>--blank</b></dt> 
<dd>add blank line after description (default: False)</dd> 
<dt><b>--pre-summary-newline</b></dt> 
<dd>add a newline before the summary of a multi-line docstring (default: False)</dd> 
<dt><b>--pre-summary-space</b></dt> 
<dd>add a space after the opening triple quotes (default: False)</dd> 
<dt><b>--make-summary-multi-line</b></dt> 
<dd>add a newline before and after the summary of a one-line docstring (default: False)</dd> 
<dt><b>--close-quotes-on-newline</b></dt> 
<dd>place closing triple quotes on a new-line when a one-line docstring wraps to two or more lines (default: False)</dd> 
<dt><b>--range</b> line line</dt> 
<dd>apply docformatter to docstrings between these lines; line numbers are indexed at 1 (default: None)</dd> 
<dt><b>--docstring-length</b> length length</dt> 
<dd>apply docformatter to docstrings of given length range (default: None)</dd> 
<dt><b>--non-strict</b></dt> 
<dd>don't strictly follow reST syntax to identify lists (see issue #67) (default: False)</dd> 
<dt><b>--config</b> CONFIG</dt> 
<dd>path to file containing docformatter options</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
