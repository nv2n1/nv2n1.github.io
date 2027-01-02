---
title: "lookupconfig(8)"
name: "lookupconfig"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lookupconfig/"
description: "lookupconfig – program to create index files for lookup program."
---

<p>lookupconfig – program to create index files for lookup program.</p> <h2>SYNOPSIS</h2>
<pre><code>lookupconfig
lookupconfig dict ...</code></pre><h2>DESCRIPTION</h2>
<p><b>lookupconfig</b> make index files for lookup programs. If arguments are given, <b>lookupconfig</b> make index files of dictionaries specified by arguments. Without arguments, <b>lookupconfig</b> make index files all available dictionaries.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/edict</i></dt> 
<dd>Directory for dictionaries in <i>edict</i> format.</dd> 
<dt><i>/var/lib/lookup</i></dt> 
<dd>Directory for index files. Symbolic links to dictionries must exists in this directory.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Hayao Nakahara &lt;nakahara@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
