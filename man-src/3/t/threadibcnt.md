---
title: "ThreadIbcnt(3)"
name: "threadibcnt"
section: "3"
letter: "t"
url: "/docs/linux/man/3-threadibcnt/"
description: "ThreadIbcnt – thread-specific ibcnt, ibcntl values"
---

<p>ThreadIbcnt – thread-specific ibcnt, ibcntl values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ThreadIbcnt(void);
long ThreadIbcntl(void);</code></pre><h2>DESCRIPTION</h2>
<p>ThreadIbcnt() and ThreadIbcntl() return thread-local versions of the global variables ibcnt, ibcntl.</p> <h2>RETURN VALUE</h2>
<p>The value of ibcnt or ibcntl corresponding to the last 'traditional' or 'multidevice' function called in the current thread is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
