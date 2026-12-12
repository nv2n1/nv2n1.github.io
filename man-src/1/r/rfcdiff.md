---
title: "rfcdiff(1)"
name: "rfcdiff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rfcdiff/"
description: "rfcdiff [options] file1 file2"
---

<p>rfcdiff [options] file1 file2 </p>
<p> rfcdiff takes two RFCs or Internet-Drafts in text form as input, and produces output which indicates the differences found in one of various forms, controlled by the options listed below. In all cases, page headers and page footers are stripped before looking for changes.</p>
<dl>
<dt><code>--html</code></dt>
<dd> Produce side-by-side .html diff (default)</dd>
<dt><code>--chbars</code></dt>
<dd> Produce changebar marked .txt output</dd>
<dt><code>--diff</code></dt>
<dd> Produce a regular diff output</dd>
<dt><code>--wdiff</code></dt>
<dd> Produce paged wdiff output</dd>
<dt><code>--hwdiff</code></dt>
<dd> Produce html-wrapped coloured wdiff output</dd>
<dt><code>--oldcolour</code> COLOURNAME</dt>
<dd> Colour for new file in hwdiff (default is &quot;green&quot;)</dd>
<dt><code>--oldcolor</code> COLORNAME</dt>
<dd> Color for old file in hwdiff (default is &quot;red&quot;)</dd>
<dt><code>--newcolour</code> COLOURNAME</dt>
<dd> Colour for new file in hwdiff (default is &quot;green&quot;)</dd>
<dt><code>--newcolor</code> COLORNAME</dt>
<dd> Color for new file in hwdiff (default is &quot;green&quot;)</dd>
<dt><code>--larger</code></dt>
<dd> Make difference text in hwdiff slightly larger</dd>
<dt><code>--browse</code></dt>
<dd> Show html output in browser</dd>
<dt><code>--keep</code></dt>
<dd> Don&#8217;t delete temporary workfiles</dd>
<dt><code>--version</code></dt>
<dd> Show version</dd>
<dt><code>--help</code></dt>
<dd> Show this help</dd></dl>
<p> <code>--info</code> &quot;Synopsis|Usage|Copyright|Description|Log&quot; Show various info</p>
<dl>
<dt><code>--width</code> N</dt>
<dd> Set a maximum width of N characters for the display of each half of the old/new html diff</dd>
<dt><code>--linenum</code></dt>
<dd> Show linenumbers for each line, not only at the start of each change section</dd>
<dt><code>--body</code></dt>
<dd> Strip document preamble (title, boilerplate and table of contents) and postamble (Intellectual Property Statement, Disclaimer etc)</dd>
<dt><code>--nostrip</code></dt>
<dd> Don&#8217;t strip headers and footers (or body)</dd>
<dt><code>--ab-diff</code></dt>
<dd> Before/After diff, suitable for rfc-editor <code>--abdiff</code></dd>
<dt><code>--stdout</code></dt>
<dd> Send output to stdout instead to a file </dd>
</dl>
</dl>
