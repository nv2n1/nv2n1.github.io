---
title: "explain_select_or_die(3)"
name: "explain_select_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_select_or_die/"
description: "explain_select_or_die – blah blah and report errors"
---

<p>explain_select_or_die – blah blah and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/select.h&gt;
void explain_select_or_die(int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_select_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_select</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_select_or_die(nfds, readfds, writefds, exceptfds, timeout);</pre> <dl> 
<dt><i>nfds</i></dt> 
<dd>The nfds, exactly as to be passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>readfds</i></dt> 
<dd>The readfds, exactly as to be passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>writefds</i></dt> 
<dd>The writefds, exactly as to be passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>exceptfds</i></dt> 
<dd>The exceptfds, exactly as to be passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt><i>timeout</i></dt> 
<dd>The timeout, exactly as to be passed to the <i><a href="/docs/linux/man/2-select/">select</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-select/">select</a></i>(2)</dt> 
<dd>blah blah</dd> 
<dt><i>explain_select</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-select/">select</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
