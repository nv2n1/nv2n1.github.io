---
title: "mkc_check_sizeof(1)"
name: "mkc_check_sizeof"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_check_sizeof/"
description: "mkc_check_sizeof – detects a sizeof(type)."
---

<p>mkc_check_sizeof – detects a sizeof(type).</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_check_sizeof [OPTIONS] type [headers...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkc_check_sizeof</b> detects sizeof( <i>type</i> ) by compiling a test program. Compiled program is not executed, therefore this check is ready for cross-compiling. <i>headers</i> is either a single header file or a list of headers, separated by comma.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>display help message</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CC</b></dt> 
<dd>Compiler. By default <i>cc</i> is used.</dd> 
<dt><b>CPPFLAGS, CFLAGS</b></dt> 
<dd>Options passed to the compiler.</dd> 
<dt><b>MKC_VERBOSE</b></dt> 
<dd>If set to 1, verbose messages are output to stderr.</dd> 
<dt><b>MKC_SHOW_CACHED</b></dt> 
<dd>If set to 1 and MKC_VERBOSE is set to 1, cached results are output to stderr.</dd> 
<dt><b>MKC_CACHEDIR</b></dt> 
<dd>Directory where temporary and cache files are created. If unset they are created in a current directory.</dd> 
<dt><b>MKC_NOCACHE</b></dt> 
<dd>All results are cached unless MKC_NOCACHE variable is set to 1.</dd> 
<dt><b>MKC_DELETE_TMPFILES</b></dt> 
<dd>If set to 1, temporary files are removed.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>   mkc_check_sizeof 'void*'
   mkc_check_sizeof long-long
   mkc_check_sizeof size_t stdlib.h
</pre> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
