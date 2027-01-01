---
title: "ibcmda(3)"
name: "ibcmda"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibcmda/"
description: "ibcmda – write command bytes asynchronously (board)"
---

<p>ibcmda – write command bytes asynchronously (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibcmda(int ud, const void *commands, long num_bytes);</code></pre><h2>DESCRIPTION</h2>
<p>ibcmda() is similar to ibcmd() except it operates asynchronously. ibcmda() does not wait for the sending of the command bytes to complete, but rather returns immediately.</p>
<p>While an asynchronous operation is in progress, most library functions will fail with an EOIP error. In order to successfully complete an asynchronous operation, you must call ibwait() with CMPL set in the wait mask, until the CMPL bit is set ibsta. Asynchronous operations may also be aborted with an ibstop() or ibonl() call.</p>
<p>After the asynchronous I/O has completed and the results resynchronized with the current thread, the Linux-GPIB extensions AsyncIbsta, AsyncIberr, AsyncIbcnt, AsyncIbcntl may be useful to more cleanly separate the results of the asynchronous I/O from the results of the ibwait or similar call used to resynchronize.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
