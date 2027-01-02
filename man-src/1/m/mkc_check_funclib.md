---
title: "mkc_check_funclib(1)"
name: "mkc_check_funclib"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_check_funclib/"
description: "mkc_check_funclib – detects presense of function in a library."
---

<p>mkc_check_funclib – detects presense of function in a library.</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_check_funclib &lt;functionname&gt; [libraries...]
mkc_check_funclib -h</code></pre><h2>DESCRIPTION</h2>
<p><b>mkc_check_funclib</b> detects presense of function in a library by compiling and linking a test program. As a result it prints either 1 (true) or 0 (false) to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>display help message</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CC</b></dt> 
<dd>Compiler. By default <i>cc</i> is used.</dd> 
<dt><b>CPPFLAGS, CFLAGS</b></dt> 
<dd>Options passed to the compiler, for example -I for additional directories that contain header files.</dd> 
<dt><b>LDFLAGS</b></dt> 
<dd>Options passed to the linker (compiler, set by CC variable), for example, -L/usr/local/lib</dd> 
<dt><b>LDADD</b></dt> 
<dd>Extra libraries, for example, -lm.</dd> 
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
<pre>   mkc_check_funclib dlopen dl
   mkc_check_funclib dlopen
   mkc_check_funclib strlcpy
   mkc_check_funclib select socket
</pre> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
