---
title: "grepc_c(1)"
name: "grepc_c"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grepc_c/"
description: "grepc_c – print PCRE patterns for searching C code"
---

<p>grepc_c – print PCRE patterns for searching C code</p> <h2>SYNOPSIS</h2>
<pre><code>grepc_c [option ...] pattern</code></pre><h2>DESCRIPTION</h2>
<p><b>grepc_c</b>(1) is a driver for <b>grepc</b>(1). It prints PCRE patterns that <b>grepc</b>(1) will use to search for declarations, definitions, and/or uses of <i>pattern</i> in C source code.</p>
<p><i>pattern</i> is a PCRE pattern. It normally represents a C identifier, and word boundaries are implicitly added to it in most cases.</p> <h3>Types of code</h3>
<p>This program can produce PCRE pattern for several types of code. The following arguments can be passed to the <b>-t</b> option to select the types of code that will be searched.</p>
<dl> 
<dt><b>e</b></dt> 
<dd>enum constant definitions.</dd> 
<dt><b>f</b></dt> 
<dd>Function prototypes and definitions. This can be further subdivided into:</dd>
</dl> <dl> 
<dt><b>fp</b></dt> 
<dd>Function prototypes.</dd> 
<dt><b>fd</b></dt> 
<dd>Function definitions.</dd> 
<dt><b>fl</b></dt> 
<dd>Linux kernel system calls. This can be further subdivided into:</dd>
</dl> <dl> 
<dt><b>flp</b></dt> 
<dd>Linux kernel system call prototypes.</dd> 
<dt><b>fld</b></dt> 
<dd>Linux kernel system call definitions.</dd>
</dl> <dl> 
<dt><b>fg</b></dt> 
<dd>glibc internal names of libc functions. This can be further subdivided into:</dd>
</dl> <dl> 
<dt><b>fgp</b></dt> 
<dd>glibc prototypes.</dd> 
<dt><b>fgd</b></dt> 
<dd>glibc definitions.</dd>
</dl> <dl> 
<dt><b>m</b></dt> 
<dd>Macro definitions.</dd>
</dl> <dl> 
<dt><b>mf</b></dt> 
<dd>Function-like macro definitions.</dd> 
<dt><b>mo</b></dt> 
<dd>Other macro definitions.</dd>
</dl> <dl> 
<dt><b>t</b></dt> 
<dd>Type definitions.</dd> 
<dt><b>u</b></dt> 
<dd>Uses. Searches occurences of <i>pattern</i> within enums, function bodies, macro replacements, and type definitions, and prints the whole enum, function, macro, and/or type definitions. In this case there are no word boundaries set by default, so if <i>pattern</i> is <b>open</b>, <b>fopen</b> will also be found; that's to allow searching for patterns containing any sequence of characters.</dd>
<dd>This can be further subdivided into:</dd></dl> <dl> 
<dt><b>ue</b></dt> 
<dd>Uses within enum definitions (except as an enum constant).</dd> 
<dt><b>uf</b></dt> 
<dd>Uses within function definition bodies.</dd> 
<dt><b>um</b></dt> 
<dd>Uses within macro replacements.</dd> 
<dt><b>ut</b></dt> 
<dd>Uses within type definitions (except enum; that is: typedef, struct, or union).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b><i> type</i></dt> 
<dd>Restrict the search to a specific <i>type</i> of code (see Types of code under DESCRIPTION). This option can be passed multiple times to search for various types of code. Default: <b>e f m t</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>alx@devuan:~$<b> grepc_c -tm alignof</b>;
(?s)^[ \t]*#\s*define\s[\s\\]*alignof\(.*?[^\\]$
(?s)^[ \t]*#\s*define\s[\s\\]*alignof\b(?!\().*?(?&lt;!\\)$
alx@devuan:~$<b> cd /usr/lib/gcc/</b>;
alx@devuan:/usr/lib/gcc$<b> pcre2grep -rnMf &lt;(grepc_c -tm alignof) .</b>;
./x86_64-linux-gnu/15/include/stdalign.h:33:#define alignof _Alignof
</pre> <h2>SEE ALSO</h2>
<p><b>grepc</b>(1), <b><a href="/docs/linux/man/1-pcre2grep/">pcre2grep</a></b>(1), <b><a href="/docs/linux/man/3-pcre2syntax/">pcre2syntax</a></b>(3), <b><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></b>(3)</p>
