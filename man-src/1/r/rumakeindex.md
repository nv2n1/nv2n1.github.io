---

title: "rumakeindex(1)"
name: "rumakeindex"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rumakeindex/"
description: "rumakeindex – process a LaTeX index using Russian Cyrillic characters"
---

<p>rumakeindex – process a LaTeX index using Russian Cyrillic characters</p> <h2>SYNOPSIS</h2>
<pre><code>rumakeindex basename</code></pre><h2>DESCRIPTION</h2>
<p><b>rumakeindex</b> is used to run <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1) on idx files that use Russian characters. It is part of the T2 package.</p>
<p><b>rumakeindex</b> runs <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) on the idx file to convert Cyrillic character commands to 8-bit ASCII characters; pipes the results through <b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1); and then through <b><a href="/docs/linux/man/1-tr/">tr</a></b>(1) to do some final conversions. The results are placed in a KOI8-R encoded ind file.</p> <h2>FILES</h2>
<dl> 
<dt><i>basename.idx</i></dt> 
<dd>LaTeX index entry file</dd> 
<dt><i>basename.ilg</i></dt> 
<dd>LaTeX index log file</dd> 
<dt><i>basename.ind</i></dt> 
<dd>LaTeX processed index file</dd>
</dl> <h2>BUGS</h2>
<p>Email bug reports to &lt;https://lists.tug.org/tex-k&gt; (public mailing list).</p> <h2>COPYRIGHT</h2>
<p>The T2 package is Copyright 1997-1999 Werner Lemberg, Vladimir Volovich and any individual authors listed elsewhere in package files.</p>
<p>It may be distributed under the conditions of the LaTeX Project Public License, either version 1.1 of this license or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-makeindex/">makeindex</a></b>(1), <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1), <b><a href="/docs/linux/man/1-tr/">tr</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Werner Lemberg, Vladimir Volovich</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. It is now maintained as part of TeX Live.</p>
