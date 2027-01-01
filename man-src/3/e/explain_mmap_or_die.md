---
title: "explain_mmap_or_die(3)"
name: "explain_mmap_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_mmap_or_die/"
description: "explain_mmap_or_die – map file or device into memory and report errors"
---

<p>explain_mmap_or_die – map file or device into memory and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/mmap.h&gt;
void *explain_mmap_or_die(void *data, size_t data_size, int prot, int flags, int fildes, off_t offset);
void *explain_mmap_on_error(void *data, size_t data_size, int prot, int flags, int fildes, off_t offset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_mmap_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_mmap</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_mmap_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_mmap</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>data</i></dt> 
<dd>The data, exactly as to be passed to the <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call.</dd> 
<dt><i>data_size</i></dt> 
<dd>The data_size, exactly as to be passed to the <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call.</dd> 
<dt><i>prot</i></dt> 
<dd>The prot, exactly as to be passed to the <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The flags, exactly as to be passed to the <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call.</dd> 
<dt><i>fildes</i></dt> 
<dd>The fildes, exactly as to be passed to the <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call.</dd> 
<dt><i>offset</i></dt> 
<dd>The offset, exactly as to be passed to the <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_mmap_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_mmap_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_mmap_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>explain_mmap_or_die(data, data_size, prot, flags, fildes, offset);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2)</dt> 
<dd>map file or device into memory</dd> 
<dt><i>explain_mmap</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-mmap/">mmap</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2010 Peter Miller</p>
