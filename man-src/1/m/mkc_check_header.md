---
title: "mkc_check_header(1)"
name: "mkc_check_header"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_check_header/"
description: "mkc_check_header – detects presense of header file."
---

<p>mkc_check_header – detects presense of header file.</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_check_header [OPTIONS] &lt;headers&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mkc_check_header</b> detects presense of header file. As a result it prints either 1 (true) or 0 (false) to stdout. <i>headers</i> may be either a single header file or a list of headers separated by comma. In this case all mentioned headers are put into a single .c file and <i>${CC}</i> is run. By default <i>$CC -c</i> is used for checking. By default, temporary and cache files _mkc_header_<i>lheader_h</i>.{c,err,res} are created under <b>MKC_CACHEDIR</b> directory. Here, <i>lheader_h</i> is the last header from comma-separated list <i>headers</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-e</b></dt> 
<dd>Use <i>$CC -E</i> for checking instead of <i>$CC -c</i>.</dd> 
<dt><b>-d</b></dt> 
<dd>Delete cache file.</dd>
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
<pre>   mkc_check_header stdint.h
   mkc_check_header getopt.h
   mkc_check_header sys/types.h,sys/stat.h,fts.h
</pre> <h2>C FILE CONTENT</h2>
<pre>#include &lt;header1.h&gt;
 ...
#include &lt;headerN.h&gt;
int __fake_variable;
</pre> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
