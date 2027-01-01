---
title: "explain_pwrite_or_die(3)"
name: "explain_pwrite_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_pwrite_or_die/"
description: "explain_pwrite_or_die – seek and write to a file descriptor and report errors"
---

<p>explain_pwrite_or_die – seek and write to a file descriptor and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/pwrite.h&gt;
ssize_t explain_pwrite_or_die(int fildes, const void *data, size_t data_size, off_t offset);
ssize_t explain_pwrite_on_error(int fildes, const void *data, size_t data_size, off_t offset))</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_pwrite_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_pwrite</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_pwrite_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_pwrite</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>fildes</i></dt> 
<dd>The fildes, exactly as to be passed to the <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) system call.</dd> 
<dt><i>data</i></dt> 
<dd>The data, exactly as to be passed to the <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The data_size, exactly as to be passed to the <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) system call.</dd> 
<dt><i>offset</i></dt> 
<dd>The offset, exactly as to be passed to the <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_pwrite_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_pwrite_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_pwrite_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>ssize_t result = explain_pwrite_or_die(fildes, data, data_size, offset);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2)</dt> 
<dd>read from or write to a file descriptor at a given offset</dd> 
<dt><i>explain_pwrite</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-pwrite/">pwrite</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
