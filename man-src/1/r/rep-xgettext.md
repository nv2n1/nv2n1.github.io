---
title: "rep-xgettext(1)"
name: "rep-xgettext"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rep-xgettext/"
description: "rep-xgettext – extract i18n strings from lisp scripts."
---

<p>rep-xgettext – extract i18n strings from lisp scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>rep-xgettext [ --include DEFINER ] [ --c ] [ --pot ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rep-xgettext</b> The usual method of constructing message catalogue templates (.pot files) is to run xgettext on the C source files of the program (that have been annotated for i18n). librep provides the rep-xgettext program to perform the same task for files of Lisp code.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--include</b></dt> 
<dd>include DEFINER. This is not documented by upstream.</dd> 
<dt><b>--c</b></dt> 
<dd>This makes it output pseudo C code containing the string constants found.</dd> 
<dt><b>--pot</b></dt> 
<dd>This makes it output in standart .pot file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <i>John</i> <i>Harper</i> available via the <b>Info</b> system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat &lt;marillat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
