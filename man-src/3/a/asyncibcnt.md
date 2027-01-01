---
title: "AsyncIbcnt(3)"
name: "asyncibcnt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asyncibcnt/"
description: "AsyncIbcnt – ibcnt, ibcntl values for last asynchronous I/O operation"
---

<p>AsyncIbcnt – ibcnt, ibcntl values for last asynchronous I/O operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int AsyncIbcnt(void);
long AsyncIbcntl(void);</code></pre><h2>DESCRIPTION</h2>
<p>AsyncIbcnt() and AsyncIbcntl() return thread-local counts related to the global variables ibcnt, ibcntl. Their values correspond to the result of the last asynchronous I/O operation resynchronized to the current thread by an ibwait or ibstop call. These functions only reflect the result of the asynchronous I/O operation itself and not, for example, the ibwait which resynchronized the asynchronous result to the current thread. Thus the result from AsyncIbcnt() is easier to interpret than ThreadIbcnt(), since it is unambiguous whether the value is associated with the asynchronous I/O result, or with the function call used to resynchronize (ibwait or ibstop).</p>
<p>These functions are Linux-GPIB extensions.</p> <h2>RETURN VALUE</h2>
<p>A value related to ibcnt or ibcntl corresponding to the last asynchronous I/O operation resynchronized to the current thread is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
