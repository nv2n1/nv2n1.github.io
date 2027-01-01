---
title: "ibcnt(3)"
name: "ibcnt"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibcnt/"
description: "ibcnt – hold number of bytes transferred, or errno"
---

<p>ibcnt – hold number of bytes transferred, or errno</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
volatile int ibcnt;
volatile long ibcntl;</code></pre><h2>DESCRIPTION</h2>
<p>ibcnt and ibcntl are set after IO operations to the the the number of bytes sent or received. They are also set to the value of errno after EDVR or EFSO errors.</p>
<p>If you wish to avoid using a global variable, you may instead use ThreadIbcnt() or ThreadIbcntl() which return thread-specific values.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
