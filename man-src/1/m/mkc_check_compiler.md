---
title: "mkc_check_compiler(1)"
name: "mkc_check_compiler"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_check_compiler/"
description: "mkc_check_compiler – checks for C and C++ compiler type."
---

<p>mkc_check_compiler – checks for C and C++ compiler type.</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_check_compiler [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>mkc_check_compiler</b> recognizes the compiler type and version, and prints them to stdout. By default, temporary and cache files <i>_mkc_compiler_type.{err,res}</i> (for C compiler) and <i>_mkc_cxx_type.{err,res}</i> (for C++ compiler) are created under <b>MKC_CACHEDIR</b> directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-x</b></dt> 
<dd>Check C++ compiler type. By default C compiler type and version are checked.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CC</b></dt> 
<dd>C compiler. The default is <i>cc</i>.</dd> 
<dt><b>CXX</b></dt> 
<dd>C++ compiler. The default is <i>c++</i>.</dd> 
<dt><b>MKC_VERBOSE</b></dt> 
<dd>If set to 1, verbose messages are output to stderr.</dd> 
<dt><b>MKC_SHOW_CACHED</b></dt> 
<dd>If set to 1 and <b>MKC_VERBOSE</b> is set to 1, cached results are output to stderr.</dd> 
<dt><b>MKC_CACHEDIR</b></dt> 
<dd>Directory where temporary and cache files are created. If unset they are created in a current directory.</dd> 
<dt><b>MKC_NOCACHE</b></dt> 
<dd>All results are cached unless <b>MKC_NOCACHE</b> variable is set to 1.</dd> 
<dt><b>MKC_DELETE_TMPFILES</b></dt> 
<dd>If set to 1, temporary files are removed.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>   export CC=icc; mkc_check_compiler
   export CXX=clang++; mkc_check_compiler -x
</pre> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
