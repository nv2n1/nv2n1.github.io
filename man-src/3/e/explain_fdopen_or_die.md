---
title: "explain_fdopen_or_die(3)"
name: "explain_fdopen_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fdopen_or_die/"
description: "explain_fdopen_or_die – stream open functions and report errors"
---

<p>explain_fdopen_or_die – stream open functions and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fdopen.h&gt;
void explain_fdopen_or_die(int fd, const char *mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_fdopen_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_fdopen</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>FILE *fp = explain_fdopen_or_die(fd, mode);</pre> <dl> 
<dt><i>fd</i></dt> 
<dd>The fd, exactly as to be passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt><i>mode</i></dt> 
<dd>The mode, exactly as to be passed to the <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3)</dt> 
<dd>stream open functions</dd> 
<dt><i>explain_fdopen</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-fdopen/">fdopen</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
