---
title: "explain_fcntl_or_die(3)"
name: "explain_fcntl_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_fcntl_or_die/"
description: "explain_fcntl_or_die – manipulate a file descriptor and report errors"
---

<p>explain_fcntl_or_die – manipulate a file descriptor and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/fcntl.h&gt;
int explain_fcntl_or_die(int fildes, int command, long arg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_fcntl_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-fcntl/">fcntl</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_fcntl</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>int result = explain_fcntl_or_die(fildes, command, arg);</pre> <dl> 
<dt><i>fildes</i></dt> 
<dd>The fildes, exactly as to be passed to the <i><a href="/docs/linux/man/2-fcntl/">fcntl</a></i>(2) system call.</dd> 
<dt><i>command</i></dt> 
<dd>The command, exactly as to be passed to the <i><a href="/docs/linux/man/2-fcntl/">fcntl</a></i>(2) system call.</dd> 
<dt><i>arg</i></dt> 
<dd>The arg, exactly as to be passed to the <i><a href="/docs/linux/man/2-fcntl/">fcntl</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success, and it returns whatever was returned by the <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) call; depending on the command, this may have no use. On failure, prints an explanation and exits, it does not return.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-fcntl/">fcntl</a></i>(2)</dt> 
<dd>manipulate a file descriptor</dd> 
<dt><i>explain_fcntl</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-fcntl/">fcntl</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
