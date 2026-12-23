---
title: "lto-dump-15(1)"
name: "lto-dump-15"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lto-dump-15/"
description: "lto-dump – Tool for dumping LTO object files"
---

<p>lto-dump – Tool for dumping LTO object files</p> <h2>SYNOPSIS</h2>
<pre><code>lto-dump [-list]
  
   [-demangle]
  
   [-defined-only]
  
   [-print-value]
  
   [-name-sort]
  
   [-size-sort]
  
   [-reverse-sort]
  
   [-no-sort]
  
   [-symbol=]
  
   [-objects]
  
   [-type-stats]
  
   [-tree-stats]
  
   [-gimple-stats]
  
   [-dump-level=]
  
   [-dump-body=]
  
   [-help] lto-dump</code></pre><h2>DESCRIPTION</h2>
<p><b>lto-dump</b> is a tool you can use in conjunction with GCC to dump link time optimization object files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-list</b></dt> 
<dd>Dumps list of details of functions and variables.</dd> 
<dt><b>-demangle</b></dt> 
<dd>Dump the demangled output.</dd> 
<dt><b>-defined-only</b></dt> 
<dd>Dump only the defined symbols.</dd> 
<dt><b>-print-value</b></dt> 
<dd>Dump initial values of the variables.</dd> 
<dt><b>-name-sort</b></dt> 
<dd>Sort the symbols alphabetically.</dd> 
<dt><b>-size-sort</b></dt> 
<dd>Sort the symbols according to size.</dd> 
<dt><b>-reverse-sort</b></dt> 
<dd>Dump the symbols in reverse order.</dd> 
<dt><b>-no-sort</b></dt> 
<dd>Dump the symbols in order of occurrence.</dd> 
<dt><b>-symbol=</b></dt> 
<dd>Dump the details of specific symbol.</dd> 
<dt><b>-objects</b></dt> 
<dd>Dump the details of LTO objects.</dd> 
<dt><b>-type-stats</b></dt> 
<dd>Dump the statistics of tree types.</dd> 
<dt><b>-tree-stats</b></dt> 
<dd>Dump the statistics of trees.</dd> 
<dt><b>-gimple-stats</b></dt> 
<dd>Dump the statistics of gimple statements.</dd> 
<dt><b>-dump-level=</b></dt> 
<dd>For deciding the optimization level of body.</dd> 
<dt><b>-dump-body=</b></dt> 
<dd>Dump the specific gimple body.</dd> 
<dt><b>-help</b></dt> 
<dd>Display the dump tool help.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2017-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;GNU General Public License&quot; and &quot;Funding Free Software&quot;, the Front-Cover texts being (a) (see below), and with the Back-Cover Texts being (b) (see below). A copy of the license is included in the <b>gfdl</b>(7) man page.</p>
<p>(a) The FSF's Front-Cover Text is:</p>

<pre>     A GNU Manual
</pre>
<p>(b) The FSF's Back-Cover Text is:</p>

<pre>     You have freedom to copy and modify this GNU Manual, like GNU
     software.  Copies published by the Free Software Foundation raise
     funds for GNU development.
</pre>
