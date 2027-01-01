---
title: "ThreadIbsta(3)"
name: "threadibsta"
section: "3"
letter: "t"
url: "/docs/linux/man/3-threadibsta/"
description: "ThreadIbsta – thread-specific ibsta value"
---

<p>ThreadIbsta – thread-specific ibsta value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ThreadIbsta(void);</code></pre><h2>DESCRIPTION</h2>
<p>ThreadIbsta() returns a thread-local version of the global variable ibsta.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta corresponding to the last 'traditional' or 'multidevice' function called by the current thread is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
