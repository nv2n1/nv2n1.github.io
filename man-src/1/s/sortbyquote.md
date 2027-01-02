---
title: "sortbyquote(1)"
name: "sortbyquote"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sortbyquote/"
description: "sortbyquote – sort C/C++ code by quoted regions"
---

<p>sortbyquote – sort C/C++ code by quoted regions</p> <h2>SYNOPSIS</h2>
<pre><code>sortbyquote [-] [-i filename] [-o filename] [-r]</code></pre><h2>DESCRIPTION</h2>
<p><b>sortbyquote</b> is a simple utility to sort a C or C++ code snippet so that the lines (typically elements of a static array for use in binary search) end up in case-insensitive order of the string literals they contain.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Input File Name (default = stdin)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Output File Name (default = stdout)</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse order</dd>
</dl> <h2>BUGS</h2>
<p>Escape sequences are not supported.</p> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p>
