---
title: "explain_accept4_or_die(3)"
name: "explain_accept4_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_accept4_or_die/"
description: "explain_accept4_or_die – accept a connection on a socket and report errors"
---

<p>explain_accept4_or_die – accept a connection on a socket and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/accept4.h&gt;
int explain_accept4_or_die(int fildes, struct sockaddr *sock_addr, socklen_t *sock_addr_size, int flags);
int explain_accept4_on_error(int fildes, struct sockaddr *sock_addr, socklen_t *sock_addr_size, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_accept4_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_accept4</i>(3) function, and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>The <b>explain_accept4_on_error</b> function is used to call the <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from the <i>explain_accept4</i>(3) function, but still returns to the caller.</p>
<dl> 
<dt><i>fildes</i></dt> 
<dd>The fildes, exactly as to be passed to the <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) system call.</dd> 
<dt><i>sock_addr</i></dt> 
<dd>The sock_addr, exactly as to be passed to the <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) system call.</dd> 
<dt><i>sock_addr_size</i></dt> 
<dd>The sock_addr_size, exactly as to be passed to the <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) system call.</dd> 
<dt><i>flags</i></dt> 
<dd>The flags, exactly as to be passed to the <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) system call.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>explain_accept4_or_die</b> function only returns on success, see <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) for more information. On failure, prints an explanation and exits, it does not return.</p>
<p>The <b>explain_accept4_on_error</b> function always returns the value return by the wrapped <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) system call.</p> <h2>EXAMPLE</h2>
<p>The <b>explain_accept4_or_die</b> function is intended to be used in a fashion similar to the following example:</p> <pre>int result = explain_accept4_or_die(fildes, sock_addr, sock_addr_size, flags);</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2)</dt> 
<dd>accept a connection on a socket</dd> 
<dt><i>explain_accept4</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-accept4/">accept4</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
