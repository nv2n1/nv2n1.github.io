---
title: "AsyncIberr(3)"
name: "asynciberr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asynciberr/"
description: "AsyncIberr – iberr value for last asynchronous I/O operation"
---

<p>AsyncIberr – iberr value for last asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int AsyncIberr(void);</code></pre><h2>DESCRIPTION</h2>
<p>AsyncIberr() returns a thread-local error number related to the global variable iberr. Its value corresponds to the result of the last asynchronous I/O operation resynchronized to the current thread by an ibwait or ibstop call. This function only reflects the result of the asynchronous I/O operation itself and not, for example, the ibwait which resynchronized the asynchronous result to the current thread. Thus the result from AsyncIberr() is easier to interpret than ThreadIberr(), since it is unambiguous whether the value is associated with the asynchronous I/O result, or with the function call used to resynchronize (ibwait or ibstop).</p>
<p>This function is a Linux-GPIB extension.</p> <h2>RETURN VALUE</h2>
<p>A value related to iberr corresponding to the last asynchronous I/O operation resynchronized to the current thread is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
