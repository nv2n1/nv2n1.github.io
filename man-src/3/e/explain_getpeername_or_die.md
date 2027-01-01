---
title: "explain_getpeername_or_die(3)"
name: "explain_getpeername_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_getpeername_or_die/"
description: "explain_getpeername_or_die – get name of peer socket and report errors"
---

<p>explain_getpeername_or_die – get name of peer socket and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/getpeername.h&gt;
void explain_getpeername_or_die(int fildes, struct sockaddr *sock_addr, socklen_t *sock_addr_size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_getpeername_or_die</b> function is used to call the <i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) system call. On failure an explanation will be printed to <i>stderr</i>, obtained from <i>explain_getpeername</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>struct sockadd sock_addr;
socklen_t sock_addr_size = sizeof(sock_addr);
explain_getpeername_or_die(fildes, &amp;sock_addr, &amp;sock_addr_size);</pre> <dl> 
<dt><i>fildes</i></dt> 
<dd>The fildes, exactly as to be passed to the <i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) system call.</dd> 
<dt><i>sock_addr</i></dt> 
<dd>The sock_addr, exactly as to be passed to the <i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) system call.</dd> 
<dt><i>sock_addr_size</i></dt> 
<dd>The sock_addr_size, exactly as to be passed to the <i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success, see <i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) for more information. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2)</dt> 
<dd>get name of connected peer socket</dd> 
<dt><i>explain_getpeername</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/2-getpeername/">getpeername</a></i>(2) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2009 Peter Miller</p>
