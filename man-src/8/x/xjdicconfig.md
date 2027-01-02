---
title: "xjdicconfig(8)"
name: "xjdicconfig"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xjdicconfig/"
description: "xjdicconfig – program to create index files for xjdic program."
---

<p>xjdicconfig – program to create index files for xjdic program.</p> <h2>SYNOPSIS</h2>
<pre><code>xjdicconfig
xjdicconfig dict ...</code></pre><h2>DESCRIPTION</h2>
<p><b>xjdicconfig</b> make index files for xjdic programs. If arguments are given, <b>xjdicconfig</b> make index files of dictionaries specified by arguments. Without arguments, <b>xjdicconfig</b> make index files all available dictionaries.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/edict</i></dt> 
<dd>Directory for dictionaries in <i>edict</i> format.</dd> 
<dt><i>/var/lib/xjdic</i></dt> 
<dd>Directory for index files. Symbolic links to dictionries must exists in this directory.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Hayao Nakahara &lt;nakahara@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
