---
title: "AsyncIbsta(3)"
name: "asyncibsta"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asyncibsta/"
description: "AsyncIbsta – ibsta value for last asynchronous I/O operation"
---

<p>AsyncIbsta – ibsta value for last asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int AsyncIbsta(void);</code></pre><h2>DESCRIPTION</h2>
<p>AsyncIbsta() returns a thread-local status value related to the global variable ibsta. Its value corresponds to the result of the last asynchronous I/O operation resynchronized to the current thread by an ibwait or ibstop call. This function only reflects the result of the asynchronous I/O operation itself and not, for example, the ibwait which resynchronized the asynchronous result to the current thread. Thus the result from AsyncIbsta() is easier to interpret than ThreadIbsta(), since it is unambiguous whether the value is associated with the asynchronous I/O result, or with the function call used to resynchronize (ibwait or ibstop).</p>
<p>Only the status bits END | ERR | TIMO | CMPL are valid in the returned status byte. The rest of the bits should be ignored and will be set to zero.</p>
<p>This function is a Linux-GPIB extension.</p> <h2>RETURN VALUE</h2>
<p>A value related to ibsta corresponding to the last asynchronous I/O operation resynchronized to the current thread.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
