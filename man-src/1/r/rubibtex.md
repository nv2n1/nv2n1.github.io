---

title: "rubibtex(1)"
name: "rubibtex"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rubibtex/"
description: "rubibtex – make a bibliography for (La)TeX using Russian letters as item names"
---

<p>rubibtex – make a bibliography for (La)TeX using Russian letters as item names</p> <h2>SYNOPSIS</h2>
<pre><code>rubibtex BASENAME</code></pre><h2>DESCRIPTION</h2>
<p><b>rubibtex</b> is used to run <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1) on auxiliary files with Russian characters in item names (citation keys). It is part of the T2 package.</p>
<p><b>rubibtex</b> copies the auxiliary file to <i>/tmp</i>, uses <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) to convert Cyrillic character commands to their 8-bit ASCII equivalents; runs <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1) on the modified file; and finally moves the original auxiliary file back (overwriting the modified file).</p>
<p><b>rubibtex</b> assumes that the <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1) database (bib) files are encoded with the KOI8-R encoding.</p> <h2>FILES</h2>
<dl> 
<dt><i>basename.aux</i></dt> 
<dd>LaTeX auxiliary file</dd>
</dl> <h2>BUGS</h2>
<p>Email bug reports to &lt;https://lists.tug.org/tex-k&gt; (public mailing list).</p> <h2>COPYRIGHT</h2>
<p>The T2 package is Copyright 1997-1999 Werner Lemberg, Vladimir Volovich and any individual authors listed elsewhere in package files.</p>
<p>It may be distributed under the conditions of the LaTeX Project Public License, either version 1.1 of this license or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1), <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Werner Lemberg, Vladimir Volovich.</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. It is now maintained as part of TeX Live.</p>
