---
title: "mkc_check_custom(1)"
name: "mkc_check_custom"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_check_custom/"
description: "mkc_check_custom – run user's custom checks."
---

<p>mkc_check_custom – run user's custom checks.</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_check_custom [-r] sourcefile
mkc_check_custom cmd [args...]
mkc_check_custom -h</code></pre><h2>DESCRIPTION</h2>
<p>If <i>cmd</i> is executable <b>mkc_check_custom</b> runs <i>cmd args</i>. Otherwise it tries to compile <i>sourcefile</i> and output 1 if compilation succeeded and 0 otherwise. If -r option was applied it runs a compiled program. What type of compiler to use depends on <i>sourcefile</i> extension. '.c' corresponds to <i>${CC}</i> (C language), '.cc', '.cxx', '.C' and '.cpp' correspond to <i>${CXX}</i> (C++ language).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-r</b></dt> 
<dd>Run executable compiled from <i>sourcefile</i>.</dd> 
<dt><b>-p </b><i>text</i></dt> 
<dd>Prefix of the generated cache file. The default is &quot;custom&quot;.</dd> 
<dt><b>-n </b><i>text</i></dt> 
<dd>Name part of the generated cache file. <br/> The default is `basename &lt;sourcefile&gt;`.</dd> 
<dt><b>-m </b><i>text</i></dt> 
<dd>Message <b>mkc_check_custom</b> outputs. <br/> The default is &quot;custom test sourcefile_or_cmd&quot;.</dd> 
<dt><b>-s</b></dt> 
<dd><b>mkc_check_custom</b> outputs an exit status of <i>cmd args</i>.</dd> 
<dt><b>-d</b></dt> 
<dd>Delete cache files.</dd> 
<dt><b>-e</b></dt> 
<dd>Print 0 if compiler/cmd print something to stderr.</dd> 
<dt><b>-b</b></dt> 
<dd>Print yes/no instead of 1/0.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CC</b></dt> 
<dd>C compiler</dd> 
<dt><b>CXX</b></dt> 
<dd>C++ compiler</dd> 
<dt><b>CPPFLAGS</b></dt> 
<dd>Preprocessor flags for C and C++</dd> 
<dt><b>CFLAGS</b></dt> 
<dd>Compilation flags for C</dd> 
<dt><b>CXXFLAGS</b></dt> 
<dd>Compilation flags for C++</dd> 
<dt><b>LDFLAGS</b></dt> 
<dd>Additional linker flags</dd> 
<dt><b>LDADD</b></dt> 
<dd>Additional objects</dd> 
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
<pre>   mkc_check_custom alloca_in_stdlib.c
   mkc_check_custom custom_checks/cxx_foo_test.cc
   mkc_check_custom /full/path/to/yacc_need_liby
</pre> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
