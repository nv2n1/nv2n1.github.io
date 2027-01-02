---
title: "cdbsplit(6)"
name: "cdbsplit"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cdbsplit/"
description: "cdbsplit – program to operate cookie (fortune) database"
---

<p>cdbsplit – program to operate cookie (fortune) database</p> <h2>SYNOPSIS</h2>
<pre><code>cdbsplit [options] &lt;cookie-database&gt; &lt;hitfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cdbsplit</b> command.</p>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has some plain text documentation, see below.</p>
<p><b>cdbsplit</b> is a program that can be used to operate cookie database in various formats, the default is standard <a href="/docs/linux/man/6-fortune/">fortune</a>(6) format, i.e. list of 'cookies' delimited with line containing a single percent ('<b>%</b>') char . With 'cdbsplit' you can split cookie database, or extract parts of it depending on various criteria.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the documentation in <i>/usr/share/doc/cookietool</i> directory. <b>NOTE</b>, that default behaviour is to overwrite existing database with its reduced version, so the cookies are MOVED to hitfile. The hitfile is never overwritten, but may be appended to.</p>
<dl> 
<dt><b>[nothing]</b></dt> 
<dd>Shows summary of options.</dd> 
<dt><b>-c</b></dt> 
<dd>case-sensitive comparisons (for both keywords and groups)</dd> 
<dt><b>-d[0-3]</b></dt> 
<dd>how fussy about word delimiters? (default: 2)</dd> 
<dt><b>-k&lt;keyword&gt;</b></dt> 
<dd>optional keyword</dd> 
<dt><b>-K&lt;keyword&gt;</b></dt> 
<dd>mandatory keyword (use both of them to form boolean expressions)</dd> 
<dt><b>-l&lt;min_lines&gt;</b></dt> 
<dd>minimal cookie length (in lines)</dd> 
<dt><b>-L&lt;max_lines&gt;</b></dt> 
<dd>maximal cookie length (in lines)</dd> 
<dt><b>-w&lt;chars&gt;</b></dt> 
<dd>minimal line width (in chars)</dd> 
<dt><b>-W&lt;chars&gt;</b></dt> 
<dd>maximal line width (in chars)</dd> 
<dt><b>-n&lt;min_number&gt;</b></dt> 
<dd>start at cookie &lt;min_number&gt;</dd> 
<dt><b>-N&lt;max_number&gt;</b></dt> 
<dd>stop after &lt;max_number&gt; cookie</dd> 
<dt><b>-m&lt;chars&gt;</b></dt> 
<dd>find groups of cookies starting with &lt;n&gt; matching characters (database must be sorted for this to make sense!)</dd> 
<dt><b>-x</b></dt> 
<dd>extract only, don't modify &lt;cookie-database&gt;</dd> 
<dt><b>-a</b></dt> 
<dd>append, don't overwrite &lt;hitfile&gt; if such a filename exists</dd> 
<dt><b>-f[0-3]</b></dt> 
<dd>input file format - -f3: cookies are separated by '%%' lines; -f2: cookies are separated by '%' lines (DEFAULT); -f1: each line is a cookie; -f0: each word is a cookie.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cookietool(6)</b>, <b>cdbdiff(6)</b></p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Upstream author and Aminet cookietool.lha package with AmigaOS binaries uploader is Wilhelm Noeker, &lt;wnoeker@t-online.de&gt;. Unix manpages (including this one) and makefile are maintained by Miros/law L. Baran &lt;baran@debian.org&gt;. This manual page uses many excerpts from the original README file.</p>
