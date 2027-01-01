---
title: "ibwait(3)"
name: "ibwait"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibwait/"
description: "ibwait – wait for event (board or device)"
---

<p>ibwait – wait for event (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibwait(int ud, int status_mask);</code></pre><h2>DESCRIPTION</h2>
<p>ibwait() will sleep until one of the conditions specified in <i>status_mask</i> is true. The meaning of the bits in <i>status_mask</i> are the same as the bits of the ibsta status variable.</p>
<p>If <i>status_mask</i> is zero, then ibwait() will return immediately. This is useful if you simply wish to get an updated ibsta.</p>
<p>When calling ibwait() on a device, only the following condition bits in the <i>status_mask</i> are valid: TIMO, END, CMPL, and RQS. For the RQS bit to be set in the returned ibsta automatic serial polling must be enabled for the board controlling the device, see ibconfig(). The RQS condition is cleared by serial polling the device, see ibrsp().</p>
<p>If you wish to resynchronize and obtain the results from an asynchronous I/O operation, you must wait on CMPL by setting its bit in the <i>status_mask</i> parameter. Then if ibwait returns with CMPL set, it will have updated iberr, ibcnt, and the ERR bit of ibsta with the most recent asynchronous I/O results.</p>
<p>If TIMO is set in the <i>status_mask</i> parameter, then ibwait will timeout after the time period set by ibtmo and set TIMO in ibsta.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
