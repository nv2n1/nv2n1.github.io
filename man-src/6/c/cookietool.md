---
title: "cookietool(6)"
name: "cookietool"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cookietool/"
description: "cookietool – program to operate cookie (fortune) database"
---

<p>cookietool – program to operate cookie (fortune) database</p> <h2>SYNOPSIS</h2>
<pre><code>cookietool [options] &lt;database&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cookietool</b> command.</p>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has some plaintext documentation, see below.</p>
<p><b>cookietool</b> is a program that should be used to sort, clear and maintain cookie database in standard <a href="/docs/linux/man/6-fortune/">fortune</a>(6) format, i.e. list of <b>cookies</b> delimited with line containing a single percent ('<b>%</b>') char. <b>cookietool</b> can now understand another formats and convert cookie database between them.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the documentation in <i>/usr/share/doc/cookietool</i> directory</p>
<dl> 
<dt><b>[nothing]</b></dt> 
<dd>Shows summary of options.</dd> 
<dt><b>-c</b></dt> 
<dd>case sensitive comparisons.</dd> 
<dt><b>-d[0-3]</b></dt> 
<dd>how fussy about word delimiters? (default: 2)</dd> 
<dt><b>-b</b></dt> 
<dd>delete cookies that are 'abbreviations' of another, too.</dd> 
<dt><b>-p</b></dt> 
<dd>passive, don't delete anything.</dd> 
<dt><b>-s[l|w|&lt;sep&gt;|s]</b></dt> 
<dd>sort cookies; looking after last line only; looking after last word only; starting after the last &lt;sep&gt;, e.g. '-s--'; by size.</dd> 
<dt><b>-a</b></dt> 
<dd>treat 'abbreviations' as doubles (i.e. delete them from the database, too).</dd> 
<dt><b>-f[0-3]</b></dt> 
<dd>input file format - -f3: cookies are separated by '%%' lines; -f2: cookies are separated by '%' lines (DEFAULT); -f1: each line is a cookie; -f0: each word is a cookie.</dd> 
<dt><b>-F[0-3]</b></dt> 
<dd>force output in a different file format, see -f.</dd> 
<dt><b>-o</b></dt> 
<dd>overwrite directly without temporary file. CAUTION NEEDED.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cdbdiff(6)</b>, <b>cdbsplit(6)</b></p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Upstream author and Aminet cookietool.lha package with AmigaOS binaries uploader is Wilhelm Noeker, &lt;wnoeker@t-online.de&gt;. Unix manpages (including this one) and makefile are maintained by Miros/law L. Baran &lt;baran@debian.org&gt;. This manual page uses many excerpts from the original README file.</p>
