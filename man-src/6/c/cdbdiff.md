---
title: "cdbdiff(6)"
name: "cdbdiff"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cdbdiff/"
description: "cdbdiff – program to operate cookie (fortune) database"
---

<p>cdbdiff – program to operate cookie (fortune) database</p> <h2>SYNOPSIS</h2>
<pre><code>cdbdiff [options] &lt;database1&gt; &lt;database2&gt; &lt;resultfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cdbdiff</b> command.</p>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has some plaintext documentation, see below.</p>
<p><b>cdbdiff</b> is a program that compares two cookie databases and builds a list of those cookies that are only present in second, but not in the first of them. The input files are not modified in any way.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the documentation in <i>/usr/share/doc/cookietool</i> directory</p>
<dl> 
<dt><b>[nothing]</b></dt> 
<dd>Shows summary of options.</dd> 
<dt><b>-c</b></dt> 
<dd>case sensitive comparisons.</dd> 
<dt><b>-d[0-3]</b></dt> 
<dd>how fussy about word delimiters? (default: 2)</dd> 
<dt><b>-f[0-3]</b></dt> 
<dd>input file format - -f3: cookies are separated by '%%' lines; -f2: cookies are separated by '%' lines (DEFAULT); -f1: each line is a cookie; -f0: each word is a cookie.</dd> 
<dt><b>-a</b></dt> 
<dd>append if &lt;resultfile&gt; exists (instead of failing).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cookietool(6)</b>, <b>cdbsplit(6)</b></p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Upstream author and Aminet cookietool.lha package with AmigaOS binaries uploader is Wilhelm Noeker, &lt;wnoeker@t-online.de&gt;. Unix manpages (including this one) and makefile are maintained by Miros/law L. Baran &lt;baran@debian.org&gt;. This manual page uses many excerpts from the original README file.</p>
