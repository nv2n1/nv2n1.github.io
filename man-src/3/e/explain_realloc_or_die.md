---
title: "explain_realloc_or_die(3)"
name: "explain_realloc_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_realloc_or_die/"
description: "explain_realloc_or_die – Allocate and free dynamic memory and report errors"
---

<p>explain_realloc_or_die – Allocate and free dynamic memory and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/realloc.h&gt;
void explain_realloc_or_die(void *ptr, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_realloc_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_realloc</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>void *new_ptr = explain_realloc_or_die(ptr, size);</pre> <dl> 
<dt><i>ptr</i></dt> 
<dd>The ptr, exactly as to be passed to the <i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3) system call.</dd> 
<dt><i>size</i></dt> 
<dd>The size, exactly as to be passed to the <i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3)</dt> 
<dd>Allocate and free dynamic memory</dd> 
<dt><i>explain_realloc</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-realloc/">realloc</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
