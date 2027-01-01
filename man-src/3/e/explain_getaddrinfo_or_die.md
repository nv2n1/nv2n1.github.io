---
title: "explain_getaddrinfo_or_die(3)"
name: "explain_getaddrinfo_or_die"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_getaddrinfo_or_die/"
description: "explain_getaddrinfo_or_die – network address translation and report errors"
---

<p>explain_getaddrinfo_or_die – network address translation and report errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/getaddrinfo.h&gt;
void explain_getaddrinfo_or_die(const char *node, const char *service, const struct addrinfo *hints, struct addrinfo **res);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>explain_getaddrinfo_or_die</b> function is used to call the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call. On failure, an explanation will be printed to <i>stderr</i>, obtained from <i>explain_getaddrinfo</i>(3), and then the process terminates by calling exit(EXIT_FAILURE).</p>
<p>This function is intended to be used in a fashion similar to the following example:</p> <pre>explain_getaddrinfo_or_die(node, service, hints, res);</pre> <dl> 
<dt><i>node</i></dt> 
<dd>The node, exactly as to be passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>service</i></dt> 
<dd>The service, exactly as to be passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>hints</i></dt> 
<dd>The hints, exactly as to be passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt><i>res</i></dt> 
<dd>The res, exactly as to be passed to the <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) system call.</dd> 
<dt>Returns:</dt> 
<dd>This function only returns on success. On failure, prints an explanation and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3)</dt> 
<dd>network address and service translation</dd> 
<dt><i>explain_getaddrinfo</i>(3)</dt> 
<dd>explain <i><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></i>(3) errors</dd> 
<dt><i><a href="/docs/linux/man/2-exit/">exit</a></i>(2)</dt> 
<dd>terminate the calling process</dd>
</dl> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2008 Peter Miller</p>
