---
title: "ThreadIberr(3)"
name: "threadiberr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-threadiberr/"
description: "ThreadIberr – thread-specific iberr value"
---

<p>ThreadIberr – thread-specific iberr value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ThreadIberr(void);</code></pre><h2>DESCRIPTION</h2>
<p>ThreadIberr() returns a thread-local version of the global variable iberr.</p> <h2>RETURN VALUE</h2>
<p>The value of iberr corresponding to the last 'traditional' or 'multidevice' function called by the current thread is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
