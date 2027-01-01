---
title: "explain_getsockopt_or_die(3)"
name: "explain_getsockopt_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_getsockopt_or_die/"
description: "explain_getsockopt_or_die – get and set options on sockets and report errors"
---

<p>explain_getsockopt_or_die – get and set options on sockets and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/getsockopt.h&gt;
void explain_getsockopt_or_die(int fildes, int level, int name, void *data, socklen_t *data_size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_getsockopt_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_getsockopt</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_getsockopt_or_die(fildes, level, name, data, data_size);</pre> <dl> 
<dt><i>fildes</i></dt> 
<dd>The fildes, exactly as to be passed to the <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) system call.</dd> 
<dt><i>level</i></dt> 
<dd>The level, exactly as to be passed to the <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) system call.</dd> 
<dt><i>name</i></dt> 
<dd>The name, exactly as to be passed to the <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The data, exactly as to be passed to the <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The data_size, exactly as to be passed to the <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2)</dt> 
<dd>get and set options on sockets</dd> 
<dt><i>explain_getsockopt</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
