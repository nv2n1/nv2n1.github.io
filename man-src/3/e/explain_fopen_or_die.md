---
title: "explain_fopen_or_die(3)"
name: "explain_fopen_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fopen_or_die/"
description: "explain_fopen_or_die – open file and report errors"
---

<p>explain_fopen_or_die – open file and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fopen.h&gt;
FILE *explain_fopen_or_die(const char *pathname, const char *flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_fopen_or_die</b>() function opens the file whose name is the string pointed to by pathname and associates a stream with it. See <i><a href="/docs/linux/man/3-fopen/">fopen</a></i>(3) for more information.</p>
<p>This is a quick and simple way for programs to constitently report file open errors in a consistent and detailed fahion.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>explain_fopen_or_die</b> returns a <i>FILE</i> pointer.</p>
<p>If an error occurs, <b>explain_fopen</b> will be called to explain the error, which will be printed onto <i>stderr</i>, and then the process will terminate by calling exit(EXIT_FAILURE).</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fopen/">fopen</a></i>(3)</dt> 
<dd>stream open functions</dd> 
<dt><i>explain_fopen</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-fopen/">fopen</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
